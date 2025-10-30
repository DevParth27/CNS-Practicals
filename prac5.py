import sys


def _parse_hex_bytes(h: str, length: int | None = None) -> bytes:
    h = h.strip().lower().replace(" ", "")
    b = bytes.fromhex(h)
    if length is not None and len(b) != length:
        raise ValueError(f"Expected {length} bytes, got {len(b)}")
    return b


def triple_des_ede_encrypt_block_manual(pt: bytes, k1: bytes, k2: bytes, k3: bytes) -> bytes:
    try:
        from Crypto.Cipher import DES
    except Exception as e:
        raise RuntimeError("PyCryptodome is required for manual DES operations") from e
    c1 = DES.new(k1, DES.MODE_ECB).encrypt(pt)
    c2 = DES.new(k2, DES.MODE_ECB).decrypt(c1)
    c3 = DES.new(k3, DES.MODE_ECB).encrypt(c2)
    return c3


def triple_des_ede_decrypt_block_manual(ct: bytes, k1: bytes, k2: bytes, k3: bytes) -> bytes:
    try:
        from Crypto.Cipher import DES
    except Exception as e:
        raise RuntimeError("PyCryptodome is required for manual DES operations") from e
    p1 = DES.new(k3, DES.MODE_ECB).decrypt(ct)
    p2 = DES.new(k2, DES.MODE_ECB).encrypt(p1)
    p3 = DES.new(k1, DES.MODE_ECB).decrypt(p2)
    return p3


def des3_library_encrypt_block(pt: bytes, k1: bytes, k2: bytes, k3: bytes) -> bytes:
    try:
        from Crypto.Cipher import DES3
    except Exception as e:
        raise RuntimeError("PyCryptodome is required for DES3 operations") from e
    # Combine keys for 3-key 3DES (24 bytes). For 2-key, k3 could equal k1.
    key = k1 + k2 + k3
    cipher = DES3.new(key, DES3.MODE_ECB)
    return cipher.encrypt(pt)


def main(argv: list[str]) -> int:
    if len(argv) >= 5:
        pt_hex, k1_hex, k2_hex, k3_hex = argv[1:5]
    else:
        print("Enter 8-byte plaintext and three 8-byte keys (hex, 16 chars each)")
        pt_hex = input("Plaintext (16 hex chars): ").strip()
        k1_hex = input("K1 (16 hex chars): ").strip()
        k2_hex = input("K2 (16 hex chars): ").strip()
        k3_hex = input("K3 (16 hex chars): ").strip()

    try:
        pt = _parse_hex_bytes(pt_hex, 8)
        k1 = _parse_hex_bytes(k1_hex, 8)
        k2 = _parse_hex_bytes(k2_hex, 8)
        k3 = _parse_hex_bytes(k3_hex, 8)
    except Exception as e:
        print(f"Input error: {e}")
        return 2

    # Ensure odd parity per DES byte for all keys (LSB parity)
    def adjust_parity_8(k: bytes) -> bytes:
        if len(k) != 8:
            raise ValueError("DES key must be 8 bytes")
        out = bytearray(8)
        for i, b in enumerate(k):
            core = b & 0xFE
            ones = bin(core).count("1")
            # Set LSB to make total ones odd
            parity_bit = 0x01 if (ones % 2 == 0) else 0x00
            out[i] = core | parity_bit
        return bytes(out)

    k1p = adjust_parity_8(k1)
    k2p = adjust_parity_8(k2)
    k3p = adjust_parity_8(k3)

    # Manual EDE: E(K1) ∘ D(K2) ∘ E(K3)
    ct_manual = triple_des_ede_encrypt_block_manual(pt, k1p, k2p, k3p)
    dec_manual = triple_des_ede_decrypt_block_manual(ct_manual, k1p, k2p, k3p)

    # Library DES3 comparison (EDE by default)
    try:
        ct_lib = des3_library_encrypt_block(pt, k1p, k2p, k3p)
        lib_status = "ok"
    except Exception as e:
        ct_lib = None
        lib_status = f"unavailable ({e})"

    print("\n--- Triple DES (EDE) Demo ---")
    print(f"PT: {pt.hex()}")
    print(f"K1: {k1.hex()}  K2: {k2.hex()}  K3: {k3.hex()}")
    print(f"CT (manual EDE): {ct_manual.hex()}")
    print(f"DEC(manual): {dec_manual.hex()}")

    if ct_lib is not None:
        print(f"CT (library DES3): {ct_lib.hex()}")
        print("Match (manual vs library):", "yes" if ct_lib == ct_manual else "no")
    else:
        print(f"Library DES3: {lib_status}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))