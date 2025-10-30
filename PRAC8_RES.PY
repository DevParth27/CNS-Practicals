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
