"""
Python conversion of: d:\normie\CNS Project\cnsprac1 1B.c++

Playfair Cipher: Encrypt/Decrypt, matrix display, rules.

Sample Input/Output (interactive):

=== PLAYFAIR CIPHER PROGRAM ===
1. Encrypt
2. Decrypt
3. Show Rules
Enter choice: 1

Enter text to encrypt: INSTRUMENTS
Enter keyword: MONARCHY

Playfair Cipher Matrix:
  0 1 2 3 4
0 M O N A R
1 C H Y B D
2 E F G I K
3 L P Q S T
4 U V W X Z

Encryption Process:
Pair: IN -> ...
...

=== RESULTS ===
Original text: INSTRUMENTS
Prepared text: IN ST RI UM EN TS
Keyword: MONARCHY
Encrypted: ...

Decryption works similarly with choice 2.
"""

from typing import List, Tuple


def create_playfair_matrix(key: str) -> List[List[str]]:
    matrix = [[None] * 5 for _ in range(5)]
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # J is omitted
    processed_key = []

    for c in key:
        c = c.upper()
        if c == 'J':
            c = 'I'
        if c.isalpha() and c not in processed_key:
            processed_key.append(c)

    for c in alphabet:
        if c not in processed_key:
            processed_key.append(c)

    index = 0
    for i in range(5):
        for j in range(5):
            matrix[i][j] = processed_key[index]
            index += 1
    return matrix


def display_playfair_matrix(matrix: List[List[str]]) -> None:
    print("\nPlayfair Cipher Matrix:")
    print("  ", end='')
    for j in range(5):
        print(j, end=' ')
    print()
    for i in range(5):
        print(i, end=' ')
        for j in range(5):
            print(matrix[i][j], end=' ')
        print()
    print()


def find_position(matrix: List[List[str]], c: str) -> Tuple[int, int]:
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == c:
                return i, j
    return -1, -1


def prepare_playfair_text(text: str) -> str:
    result = []
    for c in text:
        if c.isalpha():
            c = c.upper()
            if c == 'J':
                c = 'I'
            result.append(c)
    # Insert X between duplicate letters in pairs and ensure even length
    processed = []
    i = 0
    while i < len(result):
        processed.append(result[i])
        if i + 1 < len(result) and result[i] == result[i + 1]:
            processed.append('X')
            i += 1
        else:
            if i + 1 < len(result):
                processed.append(result[i + 1])
                i += 2
            else:
                i += 1
    if len(processed) % 2 != 0:
        processed.append('X')
    return ''.join(processed)


def playfair_encrypt(text: str, key: str) -> str:
    matrix = create_playfair_matrix(key)
    prepared = prepare_playfair_text(text)
    result = []
    print("\nEncryption Process:")
    for i in range(0, len(prepared), 2):
        first = prepared[i]
        second = prepared[i + 1]
        r1, c1 = find_position(matrix, first)
        r2, c2 = find_position(matrix, second)
        print(f"Pair: {first}{second} -> ", end='')
        if r1 == r2:
            enc1 = matrix[r1][(c1 + 1) % 5]
            enc2 = matrix[r2][(c2 + 1) % 5]
            result.extend([enc1, enc2])
            print(f"{enc1}{enc2} (Same row)")
        elif c1 == c2:
            enc1 = matrix[(r1 + 1) % 5][c1]
            enc2 = matrix[(r2 + 1) % 5][c2]
            result.extend([enc1, enc2])
            print(f"{enc1}{enc2} (Same column)")
        else:
            enc1 = matrix[r1][c2]
            enc2 = matrix[r2][c1]
            result.extend([enc1, enc2])
            print(f"{enc1}{enc2} (Rectangle)")
    return ''.join(result)


def playfair_decrypt(text: str, key: str) -> str:
    matrix = create_playfair_matrix(key)
    result = []
    print("\nDecryption Process:")
    for i in range(0, len(text), 2):
        first = text[i]
        second = text[i + 1]
        r1, c1 = find_position(matrix, first)
        r2, c2 = find_position(matrix, second)
        print(f"Pair: {first}{second} -> ", end='')
        if r1 == r2:
            dec1 = matrix[r1][(c1 - 1) % 5]
            dec2 = matrix[r2][(c2 - 1) % 5]
            result.extend([dec1, dec2])
            print(f"{dec1}{dec2} (Same row)")
        elif c1 == c2:
            dec1 = matrix[(r1 - 1) % 5][c1]
            dec2 = matrix[(r2 - 1) % 5][c2]
            result.extend([dec1, dec2])
            print(f"{dec1}{dec2} (Same column)")
        else:
            dec1 = matrix[r1][c2]
            dec2 = matrix[r2][c1]
            result.extend([dec1, dec2])
            print(f"{dec1}{dec2} (Rectangle)")
    return ''.join(result)


def display_playfair_rules() -> None:
    print("\n=== PLAYFAIR CIPHER RULES ===")
    print("1. Create a 5x5 matrix using the keyword")
    print("2. Remove duplicate letters from keyword")
    print("3. Fill remaining spaces with alphabet (I/J treated as same)")
    print("4. Prepare plaintext: remove spaces, replace J with I")
    print("5. Insert X between duplicate letters in pairs")
    print("6. Add X at end if odd length")
    print("\nEncryption Rules:")
    print("- Same row: move right (wrap around)")
    print("- Same column: move down (wrap around)")
    print("- Rectangle: swap columns")
    print("\nDecryption: Reverse the process")
    print("==============================\n")


def main():
    print("=== PLAYFAIR CIPHER PROGRAM ===")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Show Rules")
    choice = input("Enter choice: ").strip()
    if choice == '1':
        text = input("\nEnter text to encrypt: ")
        key = input("Enter keyword: ")
        matrix = create_playfair_matrix(key)
        display_playfair_matrix(matrix)
        prepared = prepare_playfair_text(text)
        encrypted = playfair_encrypt(text, key)
        print("\n=== RESULTS ===")
        print(f"Original text: {text}")
        print(f"Prepared text: {prepared}")
        print(f"Keyword: {key}")
        print(f"Encrypted: {encrypted}")
    elif choice == '2':
        text = input("\nEnter text to decrypt: ")
        key = input("Enter keyword: ")
        matrix = create_playfair_matrix(key)
        display_playfair_matrix(matrix)
        decrypted = playfair_decrypt(text, key)
        print("\n=== RESULTS ===")
        print(f"Encrypted text: {text}")
        print(f"Keyword: {key}")
        print(f"Decrypted: {decrypted}")
    elif choice == '3':
        display_playfair_rules()
        example_key = "MONARCHY"
        example_text = "INSTRUMENTS"
        print("Example with keyword 'MONARCHY' and text 'INSTRUMENTS':")
        matrix = create_playfair_matrix(example_key)
        display_playfair_matrix(matrix)
        prepared_text = prepare_playfair_text(example_text)
        encrypted = playfair_encrypt(example_text, example_key)
        decrypted = playfair_decrypt(encrypted, example_key)
        print("\n=== EXAMPLE RESULTS ===")
        print(f"Original: {example_text}")
        print(f"Prepared: {prepared_text}")
        print(f"Encrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()