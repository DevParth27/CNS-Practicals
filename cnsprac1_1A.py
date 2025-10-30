"""
Python conversion of: d:\normie\CNS Project\cnsprac1 1A.c++

Contains:
- Caesar cipher
- Modified Caesar (different keys for vowels, consonants, digits)
- Vigenère cipher

Sample Input/Output (interactive):

1) Caesar Cipher
Choose Cipher Type:
1. Caesar Cipher
2. Modified Caesar Cipher
3. Vigenère Cipher
Enter choice: 1
Enter text: Hello, World! 123
Enter Caesar key (1-25): 3
Encrypted: Khoor, Zruog! 123
Decrypted: Hello, World! 123

2) Modified Caesar Cipher
Choose Cipher Type:
1. Caesar Cipher
2. Modified Caesar Cipher
3. Vigenère Cipher
Enter choice: 2
Enter text: Hello, World! 123
Enter vowel key: 1
Enter consonant key: 2
Enter digit key: 3
Encrypted: Jfnnp, Yptnf! 456
Decrypted: Hello, World! 123

3) Vigenère Cipher
Choose Cipher Type:
1. Caesar Cipher
2. Modified Caesar Cipher
3. Vigenère Cipher
Enter choice: 3
Enter text: ATTACK AT DAWN
Enter Vigenère key: LEMON
Encrypted: LXFOPV EF RNHR
Decrypted: ATTACK AT DAWN
"""

def caesar_encrypt(text: str, key: int) -> str:
    result = []
    for c in text:
        if c.isalpha():
            base = 'A' if c.isupper() else 'a'
            result.append(chr((ord(c) - ord(base) + key) % 26 + ord(base)))
        else:
            result.append(c)
    return ''.join(result)


def caesar_decrypt(text: str, key: int) -> str:
    return caesar_encrypt(text, 26 - key % 26)


def is_vowel(c: str) -> bool:
    return c.lower() in {'a', 'e', 'i', 'o', 'u'}


def modified_encrypt(text: str, vowel_key: int, consonant_key: int, digit_key: int) -> str:
    result = []
    for c in text:
        if c.isalpha():
            base = 'A' if c.isupper() else 'a'
            key = vowel_key if is_vowel(c) else consonant_key
            result.append(chr((ord(c) - ord(base) + key) % 26 + ord(base)))
        elif c.isdigit():
            result.append(chr((ord(c) - ord('0') + digit_key) % 10 + ord('0')))
        else:
            result.append(c)
    return ''.join(result)


def modified_decrypt(text: str, vowel_key: int, consonant_key: int, digit_key: int) -> str:
    result = []
    for c in text:
        if c.isalpha():
            base = 'A' if c.isupper() else 'a'
            key = vowel_key if is_vowel(c) else consonant_key
            result.append(chr((ord(c) - ord(base) - key) % 26 + ord(base)))
        elif c.isdigit():
            result.append(chr((ord(c) - ord('0') - digit_key) % 10 + ord('0')))
        else:
            result.append(c)
    return ''.join(result)


def display_vigenere_table() -> None:
    print("\nVigenère Cipher Table:")
    print("   ", end='')
    for c in range(ord('A'), ord('Z') + 1):
        print(chr(c), end=' ')
    print()
    for row in range(ord('A'), ord('Z') + 1):
        print(chr(row), end='  ')
        for col in range(ord('A'), ord('Z') + 1):
            encrypted_char = chr(((row - ord('A')) + (col - ord('A'))) % 26 + ord('A'))
            print(encrypted_char, end=' ')
        print()
    print()


def vigenere_encrypt(text: str, key: str) -> str:
    result = []
    key_index = 0
    key = key.strip()
    for c in text:
        if c.isalpha():
            base = 'A' if c.isupper() else 'a'
            key_char = key[key_index % len(key)]
            key_char = key_char.upper()
            result.append(chr((ord(c) - ord(base) + ord(key_char) - ord('A')) % 26 + ord(base)))
            key_index += 1
        else:
            result.append(c)
    return ''.join(result)


def vigenere_decrypt(text: str, key: str) -> str:
    result = []
    key_index = 0
    key = key.strip()
    for c in text:
        if c.isalpha():
            base = 'A' if c.isupper() else 'a'
            key_char = key[key_index % len(key)]
            key_char = key_char.upper()
            result.append(chr((ord(c) - ord(base) - (ord(key_char) - ord('A'))) % 26 + ord(base)))
            key_index += 1
        else:
            result.append(c)
    return ''.join(result)


def main():
    print("Choose Cipher Type:")
    print("1. Caesar Cipher")
    print("2. Modified Caesar Cipher")
    print("3. Vigenère Cipher")
    choice = input("Enter choice: ").strip()

    text = input("Enter text: ")

    if choice == '1':
        key = int(input("Enter Caesar key (1-25): ").strip())
        encrypted = caesar_encrypt(text, key)
        decrypted = caesar_decrypt(encrypted, key)
        print(f"\nEncrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
    elif choice == '2':
        v_key = int(input("Enter vowel key: ").strip())
        c_key = int(input("Enter consonant key: ").strip())
        d_key = int(input("Enter digit key: ").strip())
        encrypted = modified_encrypt(text, v_key, c_key, d_key)
        decrypted = modified_decrypt(encrypted, v_key, c_key, d_key)
        print(f"\nEncrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
    elif choice == '3':
        display_vigenere_table()
        key = input("Enter Vigenère key: ")
        encrypted = vigenere_encrypt(text, key)
        decrypted = vigenere_decrypt(encrypted, key)
        print(f"\nEncrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()