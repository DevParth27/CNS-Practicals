import math


def _validate_word(word: int, n: int) -> None:
    if n <= 0:
        raise ValueError("n must be a positive integer")
    max_val = (1 << n) - 1
    if word < 0 or word > max_val:
        raise ValueError(f"word must be in range [0, 2^{n})")


def _validate_even_n(n: int) -> None:
    if n % 2 != 0:
        raise ValueError("n must be even for splitting into two halves")


def int_to_bin(x: int, n: int) -> str:
    return format(x, f"0{n}b")


def split_word(word: int, n: int) -> tuple[int, int]:
    _validate_word(word, n)
    _validate_even_n(n)
    half = n // 2
    left = word >> half
    right = word & ((1 << half) - 1)
    return left, right


def combine_halves(left: int, right: int, n: int) -> int:
    _validate_even_n(n)
    half = n // 2
    if left < 0 or left >= (1 << half):
        raise ValueError("left half does not fit in n/2 bits")
    if right < 0 or right >= (1 << half):
        raise ValueError("right half does not fit in n/2 bits")
    return (left << half) | right


def swap_halves(word: int, n: int) -> int:
    left, right = split_word(word, n)
    return combine_halves(right, left, n)


def rotate(word: int, n: int, k: int, direction: str = "left") -> int:
    _validate_word(word, n)
    if n == 0:
        return 0
    k = k % n
    mask = (1 << n) - 1
    if direction.lower() in ("l", "left"):
        return ((word << k) | (word >> (n - k))) & mask
    elif direction.lower() in ("r", "right"):
        return ((word >> k) | (word << (n - k))) & mask
    else:
        raise ValueError("direction must be 'left' or 'right'")


def pbox_mapping(n: int, m: int) -> list[int]:
    if n <= 0 or m <= 0:
        raise ValueError("n and m must be positive integers")
    # Straight mapping: identity if m == n; otherwise wrap modulo n
    return [((j - 1) % n) + 1 for j in range(1, m + 1)]


def apply_pbox(word: int, n: int, mapping: list[int]) -> tuple[int, int]:
    _validate_word(word, n)
    m = len(mapping)
    out = 0
    # Position index: 1 is MSB, n is LSB
    for j, src_pos in enumerate(mapping, start=1):
        if not (1 <= src_pos <= n):
            raise ValueError("mapping contains position out of range")
        src_bit = (word >> (n - src_pos)) & 1
        out = (out << 1) | src_bit
    return out, m


def group_order_transposition(m: int) -> int:
    if m <= 0:
        raise ValueError("m must be positive")
    return math.factorial(m)


def group_order_substitution(n: int) -> int:
    if n <= 0:
        raise ValueError("n must be positive")
    return math.factorial(n)


def key_size_bits(count: int) -> int:
    if count <= 0:
        raise ValueError("count must be positive")
    return int(math.log2(count))


def demo_split(n: int, word: int) -> str:
    left, right = split_word(word, n)
    half = n // 2
    return (
        f"word={int_to_bin(word, n)} (n={n})\n"
        f"left={int_to_bin(left, half)} right={int_to_bin(right, half)}"
    )


def demo_combine(n: int, left: int, right: int) -> str:
    word = combine_halves(left, right, n)
    half = n // 2
    return (
        f"left={int_to_bin(left, half)} right={int_to_bin(right, half)} (n={n})\n"
        f"combined={int_to_bin(word, n)}"
    )


def demo_swap(n: int, word: int) -> str:
    swapped = swap_halves(word, n)
    return (
        f"word={int_to_bin(word, n)} (n={n})\n"
        f"swapped={int_to_bin(swapped, n)}"
    )


def demo_rotate(n: int, word: int, k: int, direction: str) -> str:
    rotated = rotate(word, n, k, direction)
    return (
        f"word={int_to_bin(word, n)} (n={n}) k={k} dir={direction}\n"
        f"rotated={int_to_bin(rotated, n)}"
    )


def demo_pbox(n: int, m: int, word: int | None = None) -> str:
    mapping = pbox_mapping(n, m)
    lines = [f"Straight P-box mapping (n={n}, m={m}):"]
    lines.append("Output pos -> Input pos")
    lines.extend([f"{j:>3} -> {src:>3}" for j, src in enumerate(mapping, start=1)])
    if word is not None:
        out, out_bits = apply_pbox(word, n, mapping)
        lines.append(
            f"\napply: in={int_to_bin(word, n)} out={int_to_bin(out, out_bits)}"
        )
    return "\n".join(lines)


def demo_group(n: int, m: int) -> str:
    trans_count = group_order_transposition(m)
    subs_count = group_order_substitution(n)
    trans_bits = key_size_bits(trans_count)
    subs_bits = key_size_bits(subs_count)
    combined_count = trans_count * subs_count
    combined_bits = key_size_bits(combined_count)
    return (
        f"Transposition over m={m} positions: |S_m| = {trans_count} (~{trans_bits} bits)\n"
        f"Substitution over n={n} symbols: |S_n| = {subs_count} (~{subs_bits} bits)\n"
        f"Combined (independent): {combined_count} keys (~{combined_bits} bits)"
    )


def _parse_int(s: str) -> int:
    s = s.strip().lower()
    if s.startswith("0b"):
        return int(s, 2)
    if s.startswith("0x"):
        return int(s, 16)
    return int(s)


def _menu() -> None:
    print("Select option:")
    print(" 1) Split n-bit word into two n/2-bit halves")
    print(" 2) Combine two n/2-bit halves into n-bit word")
    print(" 3) Swap halves of an n-bit word")
    print(" 4) Circular-shift an n-bit word (left/right)")
    print(" 5) Show mapping for straight n x m P-box (and apply)")
    print(" 6) Order of permutation group and key size for n x m transposition/substitution")
    choice = input("Enter choice (1-6): ").strip()
    if choice == "1":
        n = int(input("Enter n (even): "))
        word = _parse_int(input("Enter word (int, 0x.. or 0b..): "))
        print(demo_split(n, word))
    elif choice == "2":
        n = int(input("Enter n (even): "))
        half = n // 2
        left = _parse_int(input(f"Enter left ({half} bits, 0x../0b../int): "))
        right = _parse_int(input(f"Enter right ({half} bits, 0x../0b../int): "))
        print(demo_combine(n, left, right))
    elif choice == "3":
        n = int(input("Enter n (even): "))
        word = _parse_int(input("Enter word (int, 0x.. or 0b..): "))
        print(demo_swap(n, word))
    elif choice == "4":
        n = int(input("Enter n: "))
        word = _parse_int(input("Enter word (int, 0x.. or 0b..): "))
        k = int(input("Enter k (shift amount): "))
        direction = input("Enter direction (left/right): ").strip()
        print(demo_rotate(n, word, k, direction))
    elif choice == "5":
        n = int(input("Enter n (input bits): "))
        m = int(input("Enter m (output bits): "))
        use_apply = input("Apply mapping to a word? (y/n): ").strip().lower() == "y"
        word = None
        if use_apply:
            word = _parse_int(input("Enter word (int, 0x.. or 0b..): "))
        print(demo_pbox(n, m, word))
    elif choice == "6":
        n = int(input("Enter n (alphabet size / symbol count): "))
        m = int(input("Enter m (positions to permute): "))
        print(demo_group(n, m))
    else:
        print("Invalid choice")


if __name__ == "__main__":
    try:
        _menu()
    except Exception as e:
        print(f"Error: {e}")