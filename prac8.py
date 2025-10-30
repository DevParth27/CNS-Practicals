import secrets
import hashlib
import sys


def group_small() -> tuple[int, int]:
    # Insecure toy group for understanding only
    p = 23
    g = 5
    return p, g


def group_rfc3526_2048() -> tuple[int, int]:
    # RFC 3526 Group 14 (2048-bit MODP) prime, generator g=2
    p_hex = (
        "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1"
        "29024E088A67CC74020BBEA63B139B22514A08798E3404DD"
        "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245"
        "E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED"
        "EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3D"
        "C2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F"
        "83655D23DCA3AD961C62F356208552BB9ED529077096966D"
        "670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B"
        "E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9"
        "DE2BCBF6955817183995497CEA956AE515D2261898FA0510"
        "15728E5A8AACAA68FFFFFFFFFFFFFFFF"
    )
    p = int(p_hex, 16)
    g = 2
    return p, g


def dh_key_exchange(p: int, g: int) -> dict:
    # Private keys: random in [2, p-2]
    a = secrets.randbelow(p - 3) + 2
    b = secrets.randbelow(p - 3) + 2
    # Public values: A = g^a mod p, B = g^b mod p
    A = pow(g, a, p)
    B = pow(g, b, p)
    # Shared secrets
    s1 = pow(B, a, p)
    s2 = pow(A, b, p)
    assert s1 == s2
    shared = s1
    # Derive session key (KDF = SHA-256 of big-endian shared)
    shared_bytes = shared.to_bytes((p.bit_length() + 7) // 8, byteorder="big")
    session_key = hashlib.sha256(shared_bytes).digest()  # 256-bit key material
    return {
        "p": p,
        "g": g,
        "a": a,
        "b": b,
        "A": A,
        "B": B,
        "shared": shared,
        "session_key": session_key,
    }


def to_hex_int(x: int) -> str:
    return hex(x)[2:]


def main(argv: list[str]) -> int:
    group = "rfc" if len(argv) < 2 else argv[1].strip().lower()
    if group in ("small", "toy"):
        p, g = group_small()
        print("Using small toy group (p=23, g=5) — insecure, for understanding only")
    elif group in ("rfc", "modp2048", "14"):
        p, g = group_rfc3526_2048()
        print("Using RFC 3526 MODP 2048-bit group (Group 14)")
    else:
        print("Unknown group. Use 'small' or 'rfc'.")
        return 2

    result = dh_key_exchange(p, g)
    print("\n--- Diffie–Hellman Key Exchange ---")
    print(f"p (bits): {p.bit_length()}  g: {result['g']}")
    print(f"Private a: {to_hex_int(result['a'])}")
    print(f"Private b: {to_hex_int(result['b'])}")
    print(f"Public  A=g^a mod p: {to_hex_int(result['A'])}")
    print(f"Public  B=g^b mod p: {to_hex_int(result['B'])}")
    print(f"Shared  s: {to_hex_int(result['shared'])}")

    sk = result["session_key"]
    print("\n--- Session Key Derivation (SHA-256(shared)) ---")
    print(f"Session key (256-bit): {sk.hex()}")
    print(f"AES-128 key (first 16 bytes): {sk[:16].hex()}")
    print(f"HMAC key (last 16 bytes): {sk[16:].hex()}")

    print("\nNote: In real systems, use standardized groups, ephemeral keys, and a proper HKDF with salt and context.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))