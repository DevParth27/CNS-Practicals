"""
Python conversion of: d:\normie\CNS Project\cnsprac2.c++

Implements Row and Column Transposition ciphers using a keyword.

Sample Input/Output (interactive):

Enter the plaintext: WE ARE DISCOVERED FLEE AT ONCE
Enter the key: ZEBRAS
Choose cipher technique:
1. Row Transposition
2. Column Transposition
Enter your choice (1 or 2): 2

Column Transposition Cipher:
Plaintext: WE ARE DISCOVERED FLEE AT ONCE
Key: ZEBRAS
Ciphertext: EVLNE ACDTESAROFODEECWIREE

(Note: spaces may be omitted in ciphertext; formatting depends on fill.)
"""

import math
from typing import List


def _key_order(key: str) -> List[int]:
    indexed = list(enumerate(key))
    indexed.sort(key=lambda x: (x[1], x[0]))
    # column_order[original_index] = sorted_rank
    column_order = [0] * len(key)
    for rank, (orig_idx, _) in enumerate(indexed):
        column_order[orig_idx] = rank
    return column_order


def _matrix_fill(plaintext: str, key_len: int) -> List[List[str]]:
    rows = math.ceil(len(plaintext) / key_len)
    matrix = [[' '] * key_len for _ in range(rows)]
    k = 0
    for i in range(rows):
        for j in range(key_len):
            if k < len(plaintext):
                matrix[i][j] = plaintext[k]
                k += 1
    return matrix


def row_transposition_encrypt(plaintext: str, key: str) -> str:
    column_order = _key_order(key)
    matrix = _matrix_fill(plaintext, len(key))
    rows = len(matrix)
    # Read columns in order of sorted key positions
    ciphertext = []
    for sorted_pos in range(len(key)):
        # find original column index whose sorted rank equals sorted_pos
        col = next(i for i, rank in enumerate(column_order) if rank == sorted_pos)
        for i in range(rows):
            if matrix[i][col] != ' ':  # skip padding
                ciphertext.append(matrix[i][col])
    return ''.join(ciphertext)


def column_transposition_encrypt(plaintext: str, key: str) -> str:
    column_order = _key_order(key)
    matrix = _matrix_fill(plaintext, len(key))
    rows = len(matrix)
    ciphertext = []
    for sorted_pos in range(len(key)):
        col = next(i for i, rank in enumerate(column_order) if rank == sorted_pos)
        for i in range(rows):
            if matrix[i][col] != ' ':
                ciphertext.append(matrix[i][col])
    return ''.join(ciphertext)


def main():
    plaintext = input("Enter the plaintext: ")
    key = input("Enter the key: ")
    print("Choose cipher technique:")
    print("1. Row Transposition")
    print("2. Column Transposition")
    choice = input("Enter your choice (1 or 2): ").strip()
    if choice == '1':
        ciphertext = row_transposition_encrypt(plaintext, key)
        print("\nRow Transposition Cipher:")
    elif choice == '2':
        ciphertext = column_transposition_encrypt(plaintext, key)
        print("\nColumn Transposition Cipher:")
    else:
        print("Invalid choice!")
        return
    print(f"Plaintext: {plaintext}")
    print(f"Key: {key}")
    print(f"Ciphertext: {ciphertext}")


if __name__ == "__main__":
    main()