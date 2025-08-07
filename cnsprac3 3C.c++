#include <iostream>
#include <vector>
#include <string>
#include <cmath>
#include <algorithm>
using namespace std;

// Function to calculate determinant of a 2x2 matrix
int determinant(const vector<vector<int>>& keyMatrix, int n) {
    if (n == 2) {
        return keyMatrix[0][0] * keyMatrix[1][1] - keyMatrix[0][1] * keyMatrix[1][0];
    }
    
    int det = 0;
    for (int i = 0; i < n; i++) {
        // Create submatrix
        vector<vector<int>> subMatrix(n-1, vector<int>(n-1));
        for (int j = 1; j < n; j++) {
            int col = 0;
            for (int k = 0; k < n; k++) {
                if (k != i) {
                    subMatrix[j-1][col++] = keyMatrix[j][k];
                }
            }
        }
        
        // Recursive call and add to determinant
        det += pow(-1, i) * keyMatrix[0][i] * determinant(subMatrix, n-1);
    }
    
    return det;
}

// Function to calculate modular multiplicative inverse
int modInverse(int a, int m) {
    a = a % m;
    for (int x = 1; x < m; x++) {
        if ((a * x) % m == 1) {
            return x;
        }
    }
    return 1;
}

// Function to calculate adjoint of a matrix
vector<vector<int>> adjoint(const vector<vector<int>>& keyMatrix, int n) {
    vector<vector<int>> adj(n, vector<int>(n));
    
    if (n == 2) {
        adj[0][0] = keyMatrix[1][1];
        adj[0][1] = -keyMatrix[0][1];
        adj[1][0] = -keyMatrix[1][0];
        adj[1][1] = keyMatrix[0][0];
        return adj;
    }
    
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            // Create submatrix for cofactor
            vector<vector<int>> subMatrix(n-1, vector<int>(n-1));
            int sub_i = 0;
            for (int k = 0; k < n; k++) {
                if (k == i) continue;
                int sub_j = 0;
                for (int l = 0; l < n; l++) {
                    if (l == j) continue;
                    subMatrix[sub_i][sub_j] = keyMatrix[k][l];
                    sub_j++;
                }
                sub_i++;
            }
            
            // Calculate cofactor and assign to adjoint
            int sign = ((i+j) % 2 == 0) ? 1 : -1;
            adj[j][i] = sign * determinant(subMatrix, n-1); // Note the transpose: [j][i] instead of [i][j]
        }
    }
    
    return adj;
}

// Function to calculate inverse of a matrix
vector<vector<int>> inverseMatrix(const vector<vector<int>>& keyMatrix, int n, int mod) {
    int det = determinant(keyMatrix, n);
    det = (det % mod + mod) % mod; // Ensure positive modulo
    
    int detInv = modInverse(det, mod);
    
    vector<vector<int>> adj = adjoint(keyMatrix, n);
    vector<vector<int>> inverse(n, vector<int>(n));
    
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            inverse[i][j] = (adj[i][j] * detInv) % mod;
            if (inverse[i][j] < 0) {
                inverse[i][j] += mod;
            }
        }
    }
    
    return inverse;
}

// Function to encrypt a message using Hill cipher
string encrypt(const string& message, const vector<vector<int>>& keyMatrix, int n) {
    string encrypted = "";
    int mod = 26; // For English alphabet
    
    // Pad the message if needed
    string paddedMessage = message;
    while (paddedMessage.length() % n != 0) {
        paddedMessage += 'x';
    }
    
    for (int i = 0; i < paddedMessage.length(); i += n) {
        vector<int> messageVector(n);
        
        // Convert characters to numbers (A=0, B=1, ...)
        for (int j = 0; j < n; j++) {
            messageVector[j] = tolower(paddedMessage[i + j]) - 'a';
        }
        
        // Matrix multiplication
        vector<int> resultVector(n, 0);
        for (int j = 0; j < n; j++) {
            for (int k = 0; k < n; k++) {
                resultVector[j] = (resultVector[j] + keyMatrix[j][k] * messageVector[k]) % mod;
            }
        }
        
        // Convert numbers back to characters
        for (int j = 0; j < n; j++) {
            encrypted += (resultVector[j] + 'a');
        }
    }
    
    return encrypted;
}

// Function to decrypt a message using Hill cipher
string decrypt(const string& encrypted, const vector<vector<int>>& keyMatrix, int n) {
    // Calculate inverse of key matrix
    vector<vector<int>> inverseKey = inverseMatrix(keyMatrix, n, 26);
    
    // Use the inverse key to decrypt
    return encrypt(encrypted, inverseKey, n);
}

int main() {
    int n;
    cout << "Enter the size of the key matrix (2 or 3): ";
    cin >> n;
    
    if (n != 2 && n != 3) {
        cout << "Only 2x2 or 3x3 matrices are supported." << endl;
        return 1;
    }
    
    vector<vector<int>> keyMatrix(n, vector<int>(n));
    
    cout << "Enter the key matrix (" << n << "x" << n << ") values (0-25):" << endl;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            cin >> keyMatrix[i][j];
        }
    }
    
    // Check if the matrix is invertible
    int det = determinant(keyMatrix, n);
    det = (det % 26 + 26) % 26;
    
    if (det == 0 || __gcd(det, 26) != 1) {
        cout << "The key matrix is not invertible modulo 26. Please choose another matrix." << endl;
        return 1;
    }
    
    cin.ignore(); // Clear input buffer
    
    string message;
    cout << "Enter the message to encrypt (letters only): ";
    getline(cin, message);
    
    // Remove non-alphabetic characters
    message.erase(remove_if(message.begin(), message.end(), [](char c) { return !isalpha(c); }), message.end());
    
    if (message.empty()) {
        cout << "Message contains no letters." << endl;
        return 1;
    }
    
    string encrypted = encrypt(message, keyMatrix, n);
    cout << "Encrypted message: " << encrypted << endl;
    
    string decrypted = decrypt(encrypted, keyMatrix, n);
    cout << "Decrypted message: " << decrypted << endl;
    
    return 0;
}