"""
Python conversion of: d:\normie\CNS Project\cnsprac3 3A.c++

Implements GCD using recursive and iterative Euclidean algorithm.

Sample Input/Output (interactive):

Enter two integers: 48 18
GCD of 48 and 18 using recursive method: 6
GCD of 48 and 18 using iterative method: 6
"""

def gcd_recursive(a: int, b: int) -> int:
    if b == 0:
        return a
    return gcd_recursive(b, a % b)


def gcd_iterative(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


def main():
    try:
        parts = input("Enter two integers: ").strip().split()
        if len(parts) != 2:
            print("Please enter exactly two integers.")
            return
        num1, num2 = map(int, parts)
    except ValueError:
        print("Invalid input; please enter integers.")
        return
    print(f"GCD of {num1} and {num2} using recursive method: {gcd_recursive(num1, num2)}")
    print(f"GCD of {num1} and {num2} using iterative method: {gcd_iterative(num1, num2)}")


if __name__ == "__main__":
    main()