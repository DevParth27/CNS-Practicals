#include <iostream>
using namespace std;

// Function to compute GCD using Euclidean algorithm
int gcd(int a, int b) {
    // Base case
    if (b == 0)
        return a;
    
    // Recursive case - the Euclidean algorithm formula
    return gcd(b, a % b);
}

// Iterative implementation of Euclidean algorithm
int gcdIterative(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

int main() {
    int num1, num2;
    
    cout << "Enter two integers: ";
    cin >> num1 >> num2;
    
    // Using recursive method
    cout << "GCD of " << num1 << " and " << num2 << " using recursive method: " << gcd(num1, num2) << endl;
    
    // Using iterative method
    cout << "GCD of " << num1 << " and " << num2 << " using iterative method: " << gcdIterative(num1, num2) << endl;
    
    return 0;
}