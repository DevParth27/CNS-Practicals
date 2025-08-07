#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <cmath>

using namespace std;

// Function to perform row transposition cipher
string rowTranspositionEncrypt(const string& plaintext, const string& key) {
    // Create a map for the key order
    vector<pair<char, int>> keyOrder;
    for (int i = 0; i < key.length(); i++) {
        keyOrder.push_back(make_pair(key[i], i));
    }
    
    // Sort the key to determine the column order
    sort(keyOrder.begin(), keyOrder.end());
    
    // Create a mapping from original position to sorted position
    vector<int> columnOrder(key.length());
    for (int i = 0; i < key.length(); i++) {
        columnOrder[keyOrder[i].second] = i;
    }
    
    // Calculate the number of rows needed
    int rows = ceil(static_cast<double>(plaintext.length()) / key.length());
    
    // Create the matrix
    vector<vector<char>> matrix(rows, vector<char>(key.length(), ' '));
    
    // Fill the matrix with plaintext
    int k = 0;
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < key.length(); j++) {
            if (k < plaintext.length()) {
                matrix[i][j] = plaintext[k++];
            }
        }
    }
    
    // Read the matrix column by column according to the key order
    string ciphertext = "";
    for (int j = 0; j < key.length(); j++) {
        for (int i = 0; i < rows; i++) {
            int col = columnOrder[j];
            if (matrix[i][col] != ' ') {
                ciphertext += matrix[i][col];
            }
        }
    }
    
    return ciphertext;
}

// Function to perform column transposition cipher
string columnTranspositionEncrypt(const string& plaintext, const string& key) {
    // Create a map for the key order
    vector<pair<char, int>> keyOrder;
    for (int i = 0; i < key.length(); i++) {
        keyOrder.push_back(make_pair(key[i], i));
    }
    
    // Sort the key to determine the column order
    sort(keyOrder.begin(), keyOrder.end());
    
    // Create a mapping from original position to sorted position
    vector<int> columnOrder(key.length());
    for (int i = 0; i < key.length(); i++) {
        columnOrder[keyOrder[i].second] = i;
    }
    
    // Calculate the number of rows needed
    int rows = ceil(static_cast<double>(plaintext.length()) / key.length());
    
    // Create the matrix
    vector<vector<char>> matrix(rows, vector<char>(key.length(), ' '));
    
    // Fill the matrix with plaintext
    int k = 0;
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < key.length(); j++) {
            if (k < plaintext.length()) {
                matrix[i][j] = plaintext[k++];
            }
        }
    }
    
    // Read the matrix column by column according to the key order
    string ciphertext = "";
    for (int j = 0; j < key.length(); j++) {
        int col = -1;
        // Find the column index for the current position in sorted key
        for (int i = 0; i < key.length(); i++) {
            if (columnOrder[i] == j) {
                col = i;
                break;
            }
        }
        
        // Read the column
        for (int i = 0; i < rows; i++) {
            if (matrix[i][col] != ' ') {
                ciphertext += matrix[i][col];
            }
        }
    }
    
    return ciphertext;
}

int main() {
    string plaintext, key;
    int choice;
    
    cout << "Enter the plaintext: ";
    getline(cin, plaintext);
    
    cout << "Enter the key: ";
    getline(cin, key);
    
    cout << "Choose cipher technique:\n";
    cout << "1. Row Transposition\n";
    cout << "2. Column Transposition\n";
    cout << "Enter your choice (1 or 2): ";
    cin >> choice;
    
    string ciphertext;
    if (choice == 1) {
        ciphertext = rowTranspositionEncrypt(plaintext, key);
        cout << "\nRow Transposition Cipher:\n";
    } else if (choice == 2) {
        ciphertext = columnTranspositionEncrypt(plaintext, key);
        cout << "\nColumn Transposition Cipher:\n";
    } else {
        cout << "Invalid choice!\n";
        return 1;
    }
    
    cout << "Plaintext: " << plaintext << endl;
    cout << "Key: " << key << endl;
    cout << "Ciphertext: " << ciphertext << endl;
    
    return 0;
}