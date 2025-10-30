import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sklearn.ensemble import IsolationForest
from sklearn.metrics import precision_recall_fscore_support

rng = np.random.default_rng(42)
N_NORMAL = 5000
N_ATTACK_SCAN = 300
N_ATTACK_BRUTE = 200
N_ATTACK_DDOS = 300
TOTAL = N_NORMAL + N_ATTACK_SCAN + N_ATTACK_BRUTE + N_ATTACK_DDOS
start = datetime(2025, 10, 30, 9, 0, 0)

def rand_ip(prefix="10.0"):
    return f"{prefix}.{rng.integers(0,256)}.{rng.integers(1,255)}"

def sample_ports(k, common=True):
    if common:
        base = rng.choice([80, 443, 53, 25, 110, 143, 993, 995, 3306, 5432, 6379, 8080], size=k, replace=True)
        jitter = rng.integers(0, 4, size=k)
        return (base + jitter).astype(int)
    else:
        return rng.integers(1, 65535, size=k)

def gen_flows(n, label=0, mode="normal", start_ts=start):
    rows = []
    ts = start_ts
    for i in range(n):
        if mode == "normal":
            src = rand_ip("10.0")
            dst = rand_ip("10.1")
            port = int(sample_ports(1, common=True)[0])
            proto = rng.choice(["TCP", "UDP"], p=[0.8, 0.2])
            dur = max(1, int(rng.lognormal(mean=5.5, sigma=1.0)))
            bout = int(rng.lognormal(mean=7.0, sigma=1.2))
            bin_ = int(max(1, bout * rng.uniform(0.2, 1.2)))
            pkto = max(1, int(bout / rng.uniform(200, 1200)))
            pkti = max(1, int(bin_ / rng.uniform(200, 1200)))
            syn = 1 if proto == "TCP" and rng.random() < 0.6 else 0
            ack = 1 if proto == "TCP" and rng.random() < 0.6 else 0
            login_fail = 1 if port in [22, 25, 110, 143] and rng.random() < 0.01 else 0
        elif mode == "scan":
            src = rand_ip("10.99")
            dst = rand_ip("10.1")
            port = int(sample_ports(1, common=False)[0])
            proto = "TCP"
            dur = rng.integers(1, 10)
            bout = rng.integers(40, 400)
            bin_ = rng.integers(20, 200)
            pkto = rng.integers(2, 10)
            pkti = rng.integers(1, 6)
            syn = 1
            ack = 0
            login_fail = 0
        elif mode == "brute":
            src = rand_ip("10.88")
            dst = rand_ip("10.2")
            port = int(rng.choice([22, 25, 110, 143, 993, 995]))
            proto = "TCP"
            dur = rng.integers(20, 200)
            bout = rng.integers(200, 2000)
            bin_ = rng.integers(100, 1200)
            pkto = rng.integers(5, 30)
            pkti = rng.integers(2, 20)
            syn = 1
            ack = 1
            login_fail = 1
        elif mode == "ddos":
            src = rand_ip("10.77")
            dst = rng.choice([f"10.3.{i}.{j}" for i in range(2) for j in range(1, 5)])
            port = int(rng.choice([80, 443, 8080, 53]))
            proto = rng.choice(["TCP", "UDP"], p=[0.6, 0.4])
            dur = rng.integers(1, 20)
            bout = rng.integers(100, 1200)
            bin_ = rng.integers(30, 400)
            pkto = rng.integers(10, 80)
            pkti = rng.integers(3, 30)
            syn = 1 if proto == "TCP" else 0
            ack = 0
            login_fail = 0
        else:
            raise ValueError("Unknown mode")

        rows.append({
            "timestamp": ts,
            "src_ip": src, "dst_ip": dst, "dst_port": port, "protocol": proto,
            "duration_ms": dur, "bytes_out": bout, "bytes_in": bin_, "pkts_out": pkto, "pkts_in": pkti,
            "syn": syn, "ack": ack, "login_fail": login_fail, "label": label
        })
        ts += timedelta(milliseconds=int(rng.integers(1, 8)))
    return pd.DataFrame(rows)

normal_df = gen_flows(N_NORMAL, label=0, mode="normal")
scan_df   = gen_flows(N_ATTACK_SCAN, label=1, mode="scan",   start_ts=start + timedelta(minutes=5))
brute_df  = gen_flows(N_ATTACK_BRUTE, label=1, mode="brute", start_ts=start + timedelta(minutes=10))
ddos_df   = gen_flows(N_ATTACK_DDOS, label=1, mode="ddos",   start_ts=start + timedelta(minutes=15))
df = pd.concat([normal_df, scan_df, brute_df, ddos_df], ignore_index=True).sample(frac=1, random_state=42).reset_index(drop=True)

df = df.sort_values("timestamp").reset_index(drop=True)
window_size = 200
ports_scanned = (
    df.groupby("src_ip")["dst_port"]
      .rolling(window_size, min_periods=1)
      .apply(lambda x: len(pd.unique(x)), raw=False)
      .reset_index(level=0, drop=True)
)
sig_scan_alert = (ports_scanned >= 25) & (df["syn"] == 1)
pair = df["src_ip"] + "→" + df["dst_ip"]
fails = (
    df.assign(pair=pair)
      .groupby("pair")["login_fail"]
      .rolling(window_size, min_periods=1)
      .sum()
      .reset_index(level=0, drop=True)
)
sig_bruteforce_alert = (fails >= 6)
df["sig_alert"] = (sig_scan_alert | sig_bruteforce_alert).astype(int)
df["sig_reason"] = np.where(sig_scan_alert, "PORT_SCAN", np.where(sig_bruteforce_alert, "BRUTE_FORCE", ""))

def proto_id(p): return 0 if p == "TCP" else 1
def port_bucket(p):
    if p in [80, 443, 8080]: return 1
    if p in [53]: return 2
    if p in [22,25,110,143,993,995]: return 3
    if p < 1024: return 4
    if p < 49152: return 5
    return 6

features = pd.DataFrame({
    "duration_ms": df["duration_ms"].astype(float),
    "bytes_out": df["bytes_out"].astype(float),
    "bytes_in": df["bytes_in"].astype(float),
    "pkts_out": df["pkts_out"].astype(float),
    "pkts_in": df["pkts_in"].astype(float),
    "syn": df["syn"].astype(float),
    "ack": df["ack"].astype(float),
    "protocol_id": df["protocol"].map(proto_id).astype(float),
    "dst_port_bucket": df["dst_port"].map(port_bucket).astype(float),
})

X = np.log1p(features.values)
normal_idx = df["label"] == 0
X_train = X[normal_idx]

iso = IsolationForest(n_estimators=200, contamination=0.06, random_state=42, n_jobs=-1)
iso.fit(X_train)
scores = -iso.decision_function(X)
df["ml_score"] = scores
ml_threshold = np.percentile(scores, 94)
df["ml_alert"] = (df["ml_score"] >= ml_threshold).astype(int)

df["alert"] = ((df["sig_alert"] == 1) | (df["ml_alert"] == 1)).astype(int)
y_true = df["label"].values
y_pred = df["alert"].values

precision, recall, f1, _ = precision_recall_fscore_support(y_true, y_pred, average="binary", zero_division=0)

print("=== IDS SIMULATION RESULTS ===")
print(f"Total flows: {len(df)} | Normal: {normal_idx.sum()} | Attacks: {len(df) - normal_idx.sum()}")
print(f"Signature-only alerts: {df['sig_alert'].sum()}  | ML-only alerts: {df['ml_alert'].sum()}")
print(f"Fused alerts: {df['alert'].sum()}")
print(f"Precision: {precision:.3f} | Recall: {recall:.3f} | F1-score: {f1:.3f}\n")

top_alerts = df[df["alert"] == 1].copy()
top_alerts["reason"] = np.where(top_alerts["sig_alert"] == 1, top_alerts["sig_reason"], np.where(top_alerts["ml_alert"] == 1, "ANOMALY", ""))
cols = ["timestamp","src_ip","dst_ip","dst_port","protocol","duration_ms","bytes_out","bytes_in","pkts_out","pkts_in","syn","ack","login_fail","sig_alert","ml_alert","ml_score","reason","label"]
print("Sample Alerts:")
print(top_alerts[cols].head(15).to_string(index=False))
