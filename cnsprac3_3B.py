"""
Python conversion of: d:\normie\CNS Project\cnsprac3 3B.C++

Extended Euclidean Algorithm: finds gcd(a, b) and x, y such that ax + by = gcd(a, b).

Sample Input/Output (interactive):

Enter two integers a and b: 30 50
GCD of 30 and 50 is 10
Coefficients x and y are: 2 and -1
30 * 2 + 50 * -1 = 10
Verification: 10

(Note: Coefficients depend on implementation path; the final ax + by equals gcd.)
"""

from typing import Tuple


def extended_euclidean(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    gcd, x1, y1 = extended_euclidean(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd, x, y


def main():
    try:
        parts = input("Enter two integers a and b: ").strip().split()
        if len(parts) != 2:
            print("Please enter exactly two integers.")
            return
        a, b = map(int, parts)
    except ValueError:
        print("Invalid input; please enter integers.")
        return
    gcd, x, y = extended_euclidean(a, b)
    print(f"GCD of {a} and {b} is {gcd}")
    print(f"Coefficients x and y are: {x} and {y}")
    print(f"{a} * {x} + {b} * {y} = {a * x + b * y}")
    print(f"Verification: {a * x + b * y}")


if __name__ == "__main__":
    main()