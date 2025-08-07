#include <iostream>
using namespace std;

// Extended Euclidean Algorithm
// Returns gcd(a, b) and calculates coefficients x and y such that ax + by = gcd(a, b)
int extendedEuclidean(int a, int b, int &x, int &y) {
    // Base case
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    
    // Recursive case
    int x1, y1; // To store results of recursive call
    int gcd = extendedEuclidean(b, a % b, x1, y1);
    
    // Update x and y using results of recursive call
    x = y1;
    y = x1 - (a / b) * y1;
    
    return gcd;
}

int main() {
    int a, b, x, y;
    
    cout << "Enter two integers a and b: ";
    cin >> a >> b;
    
    int gcd = extendedEuclidean(a, b, x, y);
    
    cout << "GCD of " << a << " and " << b << " is " << gcd << endl;
    cout << "Coefficients x and y are: " << x << " and " << y << endl;
    cout << a << " * " << x << " + " << b << " * " << y << " = " << gcd << endl;
    
    // Verification
    cout << "Verification: " << a * x + b * y << endl;
    
    return 0;
}