# RSA Algorithm Implementation in Python

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(2, phi):
        if (d * e) % phi == 1:
            return d
    return None

def rsa_key_generation(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    # Choose e such that 1 < e < phi and gcd(e, phi) = 1
    e = 2
    while e < phi:
        if gcd(e, phi) == 1:
            break
        e += 1

    # Compute d (modular inverse of e)
    d = mod_inverse(e, phi)

    print("\n--- RSA Key Generation ---")
    print(f"p = {p}, q = {q}")
    print(f"n = {n}")
    print(f"φ(n) = {phi}")
    print(f"Public Key (e, n) = ({e}, {n})")
    print(f"Private Key (d, n) = ({d}, {n})")

    return (e, d, n)

def encrypt(message, e, n):
    return (message ** e) % n

def decrypt(cipher, d, n):
    return (cipher ** d) % n


# --- Example Run ---
p = 11
q = 13
e, d, n = rsa_key_generation(p, q)

message = 9
print("\nOriginal Message:", message)

cipher = encrypt(message, e, n)
print("Encrypted Message:", cipher)

decrypted = decrypt(cipher, d, n)
print("Decrypted Message:", decrypted)


# -----------------------------
# ii) Fermat's Little Theorem and Chinese Remainder Theorem
# -----------------------------

def egcd(a, b):
    """Extended GCD: returns (g, x, y) such that ax + by = g = gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def mod_inverse_ext(a, m):
    """Modular inverse using Extended Euclid. Returns a^{-1} mod m or None."""
    g, x, _ = egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def fermat_little_theorem(a, p):
    """Returns (a^(p-1) mod p, a^p mod p, a mod p). Valid for prime p and a not divisible by p."""
    a_mod_p = a % p
    ap1_mod_p = pow(a_mod_p, p - 1, p)
    ap_mod_p = pow(a_mod_p, p, p)
    return ap1_mod_p, ap_mod_p, a_mod_p


def chinese_remainder(residues, moduli):
    """Solve system x ≡ residues[i] (mod moduli[i]) with pairwise-coprime moduli.

    Returns (x, M) where 0 <= x < M and M = ∏ moduli[i].
    """
    if len(residues) != len(moduli):
        raise ValueError("residues and moduli must have same length")
    k = len(moduli)
    M = 1
    for m in moduli:
        if m <= 0:
            raise ValueError("moduli must be positive")
        M *= m
    x = 0
    for r_i, m_i in zip(residues, moduli):
        M_i = M // m_i
        inv = mod_inverse_ext(M_i, m_i)
        if inv is None:
            raise ValueError("moduli must be pairwise coprime for CRT")
        x = (x + r_i * M_i * inv) % M
    return x, M


# --- Demo for Fermat's Little Theorem ---
print("\n--- Fermat's Little Theorem Demo ---")
fa, fp = 2, 13
ap1, ap, a_mod = fermat_little_theorem(fa, fp)
print(f"a={fa}, p={fp}")
print(f"a^(p-1) mod p = {ap1}  (should be 1 if gcd(a,p)=1 and p prime)")
print(f"a^p mod p = {ap}  and a mod p = {a_mod}  (should be equal)")


# --- Demo for Chinese Remainder Theorem ---
print("\n--- Chinese Remainder Theorem Demo ---")
residues = [2, 3, 2]
moduli = [3, 5, 7]
x, M = chinese_remainder(residues, moduli)
print(f"System: x ≡ {residues[0]} (mod {moduli[0]}), x ≡ {residues[1]} (mod {moduli[1]}), x ≡ {residues[2]} (mod {moduli[2]})")
print(f"Solution: x = {x} (mod {M})")
