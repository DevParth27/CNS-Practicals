"""
Python conversion of: d:\normie\CNS Project\cnsprac3 3C.c++

Hill Cipher supporting 2x2 or 3x3 key matrices over mod 26.

Sample Input/Output (interactive):

Enter the size of the key matrix (2 or 3): 3
Enter the key matrix (3x3) values (0-25):
6 24 1
13 16 10
20 17 15
Enter the message to encrypt (letters only): ACT
Encrypted message: POH
Decrypted message: ACT

(Matrix corresponds to the classic key "GYBNQKURP").
"""

import math
from typing import List


def determinant(key_matrix: List[List[int]], n: int) -> int:
    if n == 2:
        return key_matrix[0][0] * key_matrix[1][1] - key_matrix[0][1] * key_matrix[1][0]
    det = 0
    for i in range(n):
        # Build submatrix excluding row 0 and column i
        sub = [[0] * (n - 1) for _ in range(n - 1)]
        for j in range(1, n):
            col = 0
            for k in range(n):
                if k != i:
                    sub[j - 1][col] = key_matrix[j][k]
                    col += 1
        det += ((-1) ** i) * key_matrix[0][i] * determinant(sub, n - 1)
    return det


def mod_inverse(a: int, m: int) -> int:
    a %= m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return 1


def adjoint(key_matrix: List[List[int]], n: int) -> List[List[int]]:
    adj = [[0] * n for _ in range(n)]
    if n == 2:
        adj[0][0] = key_matrix[1][1]
        adj[0][1] = -key_matrix[0][1]
        adj[1][0] = -key_matrix[1][0]
        adj[1][1] = key_matrix[0][0]
        return adj
    for i in range(n):
        for j in range(n):
            # Submatrix for cofactor of element (i, j)
            sub = [[0] * (n - 1) for _ in range(n - 1)]
            sub_i = 0
            for k in range(n):
                if k == i:
                    continue
                sub_j = 0
                for l in range(n):
                    if l == j:
                        continue
                    sub[sub_i][sub_j] = key_matrix[k][l]
                    sub_j += 1
                sub_i += 1
            sign = 1 if (i + j) % 2 == 0 else -1
            adj[j][i] = sign * determinant(sub, n - 1)
    return adj


def inverse_matrix(key_matrix: List[List[int]], n: int, mod: int) -> List[List[int]]:
    det = determinant(key_matrix, n)
    det = (det % mod + mod) % mod
    det_inv = mod_inverse(det, mod)
    adj = adjoint(key_matrix, n)
    inv = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            val = (adj[i][j] * det_inv) % mod
            if val < 0:
                val += mod
            inv[i][j] = val
    return inv


def encrypt(message: str, key_matrix: List[List[int]], n: int) -> str:
    mod = 26
    padded = ''.join([c for c in message if c.isalpha()]).lower()
    while len(padded) % n != 0:
        padded += 'x'
    encrypted = []
    for i in range(0, len(padded), n):
        vec = [ord(padded[i + j]) - ord('a') for j in range(n)]
        res = [0] * n
        for j in range(n):
            for k in range(n):
                res[j] = (res[j] + key_matrix[j][k] * vec[k]) % mod
        for j in range(n):
            encrypted.append(chr(res[j] + ord('a')))
    return ''.join(encrypted)


def decrypt(encrypted: str, key_matrix: List[List[int]], n: int) -> str:
    inv_key = inverse_matrix(key_matrix, n, 26)
    return encrypt(encrypted, inv_key, n)


def main():
    try:
        n = int(input("Enter the size of the key matrix (2 or 3): ").strip())
    except ValueError:
        print("Invalid size.")
        return
    if n not in (2, 3):
        print("Only 2x2 or 3x3 matrices are supported.")
        return
    print(f"Enter the key matrix ({n}x{n}) values (0-25):")
    key_matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        row_vals = input().strip().split()
        if len(row_vals) != n:
            print("Invalid row length.")
            return
        key_matrix[i] = [int(v) for v in row_vals]

    det = determinant(key_matrix, n)
    det = (det % 26 + 26) % 26
    if det == 0 or math.gcd(det, 26) != 1:
        print("The key matrix is not invertible modulo 26. Please choose another matrix.")
        return

    message = input("Enter the message to encrypt (letters only): ")
    message = ''.join([c for c in message if c.isalpha()])
    if not message:
        print("Message contains no letters.")
        return
    encrypted = encrypt(message, key_matrix, n)
    print(f"Encrypted message: {encrypted}")
    decrypted = decrypt(encrypted, key_matrix, n)
    print(f"Decrypted message: {decrypted}")


if __name__ == "__main__":
    main()