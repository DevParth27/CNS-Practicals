#include <iostream>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;

// Playfair Cipher Functions
vector<vector<char>> createPlayfairMatrix(string key) {
    vector<vector<char>> matrix(5, vector<char>(5));
    string alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"; // J is omitted
    string processedKey = "";
    
    // Remove duplicates from key and convert to uppercase
    for (char c : key) {
        c = toupper(c);
        if (c == 'J') c = 'I'; // Replace J with I
        if (isalpha(c) && processedKey.find(c) == string::npos) {
            processedKey += c;
        }
    }
    
    // Add remaining alphabet letters
    for (char c : alphabet) {
        if (processedKey.find(c) == string::npos) {
            processedKey += c;
        }
    }
    
    // Fill the 5x5 matrix
    int index = 0;
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            matrix[i][j] = processedKey[index++];
        }
    }
    
    return matrix;
}

void displayPlayfairMatrix(const vector<vector<char>>& matrix) {
    cout << "\nPlayfair Cipher Matrix:\n";
    cout << "  ";
    for (int j = 0; j < 5; j++) {
        cout << j << " ";
    }
    cout << "\n";
    
    for (int i = 0; i < 5; i++) {
        cout << i << " ";
        for (int j = 0; j < 5; j++) {
            cout << matrix[i][j] << " ";
        }
        cout << "\n";
    }
    cout << "\n";
}

pair<int, int> findPosition(const vector<vector<char>>& matrix, char c) {
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            if (matrix[i][j] == c) {
                return {i, j};
            }
        }
    }
    return {-1, -1};
}

string preparePlayfairText(string text) {
    string result = "";
    for (char c : text) {
        if (isalpha(c)) {
            c = toupper(c);
            if (c == 'J') c = 'I';
            result += c;
        }
    }
    
    // Add X between duplicate letters and make length even
    string processed = "";
    for (int i = 0; i < result.length(); i++) {
        processed += result[i];
        if (i + 1 < result.length() && result[i] == result[i + 1]) {
            processed += 'X';
        }
    }
    
    if (processed.length() % 2 != 0) {
        processed += 'X';
    }
    
    return processed;
}

string playfairEncrypt(string text, string key) {
    vector<vector<char>> matrix = createPlayfairMatrix(key);
    string preparedText = preparePlayfairText(text);
    string result = "";
    
    cout << "\nEncryption Process:\n";
    for (int i = 0; i < preparedText.length(); i += 2) {
        char first = preparedText[i];
        char second = preparedText[i + 1];
        
        pair<int, int> pos1 = findPosition(matrix, first);
        pair<int, int> pos2 = findPosition(matrix, second);
        
        cout << "Pair: " << first << second << " -> ";
        
        if (pos1.first == pos2.first) { // Same row
            char enc1 = matrix[pos1.first][(pos1.second + 1) % 5];
            char enc2 = matrix[pos2.first][(pos2.second + 1) % 5];
            result += enc1;
            result += enc2;
            cout << enc1 << enc2 << " (Same row)\n";
        } else if (pos1.second == pos2.second) { // Same column
            char enc1 = matrix[(pos1.first + 1) % 5][pos1.second];
            char enc2 = matrix[(pos2.first + 1) % 5][pos2.second];
            result += enc1;
            result += enc2;
            cout << enc1 << enc2 << " (Same column)\n";
        } else { // Rectangle
            char enc1 = matrix[pos1.first][pos2.second];
            char enc2 = matrix[pos2.first][pos1.second];
            result += enc1;
            result += enc2;
            cout << enc1 << enc2 << " (Rectangle)\n";
        }
    }
    
    return result;
}

string playfairDecrypt(string text, string key) {
    vector<vector<char>> matrix = createPlayfairMatrix(key);
    string result = "";
    
    cout << "\nDecryption Process:\n";
    for (int i = 0; i < text.length(); i += 2) {
        char first = text[i];
        char second = text[i + 1];
        
        pair<int, int> pos1 = findPosition(matrix, first);
        pair<int, int> pos2 = findPosition(matrix, second);
        
        cout << "Pair: " << first << second << " -> ";
        
        if (pos1.first == pos2.first) { // Same row
            char dec1 = matrix[pos1.first][(pos1.second - 1 + 5) % 5];
            char dec2 = matrix[pos2.first][(pos2.second - 1 + 5) % 5];
            result += dec1;
            result += dec2;
            cout << dec1 << dec2 << " (Same row)\n";
        } else if (pos1.second == pos2.second) { // Same column
            char dec1 = matrix[(pos1.first - 1 + 5) % 5][pos1.second];
            char dec2 = matrix[(pos2.first - 1 + 5) % 5][pos2.second];
            result += dec1;
            result += dec2;
            cout << dec1 << dec2 << " (Same column)\n";
        } else { // Rectangle
            char dec1 = matrix[pos1.first][pos2.second];
            char dec2 = matrix[pos2.first][pos1.second];
            result += dec1;
            result += dec2;
            cout << dec1 << dec2 << " (Rectangle)\n";
        }
    }
    
    return result;
}

void displayPlayfairRules() {
    cout << "\n=== PLAYFAIR CIPHER RULES ===\n";
    cout << "1. Create a 5x5 matrix using the keyword\n";
    cout << "2. Remove duplicate letters from keyword\n";
    cout << "3. Fill remaining spaces with alphabet (I/J treated as same)\n";
    cout << "4. Prepare plaintext: remove spaces, replace J with I\n";
    cout << "5. Insert X between duplicate letters in pairs\n";
    cout << "6. Add X at end if odd length\n";
    cout << "\nEncryption Rules:\n";
    cout << "- Same row: move right (wrap around)\n";
    cout << "- Same column: move down (wrap around)\n";
    cout << "- Rectangle: swap columns\n";
    cout << "\nDecryption: Reverse the process\n";
    cout << "==============================\n\n";
}

int main() {
    string text, key;
    int choice;
    
    cout << "=== PLAYFAIR CIPHER PROGRAM ===\n";
    cout << "1. Encrypt\n";
    cout << "2. Decrypt\n";
    cout << "3. Show Rules\n";
    cout << "Enter choice: ";
    cin >> choice;
    cin.ignore();
    
    switch (choice) {
        case 1: {
            cout << "\nEnter text to encrypt: ";
            getline(cin, text);
            cout << "Enter keyword: ";
            getline(cin, key);
            
            vector<vector<char>> matrix = createPlayfairMatrix(key);
            displayPlayfairMatrix(matrix);
            
            string preparedText = preparePlayfairText(text);
            string encrypted = playfairEncrypt(text, key);
            
            cout << "\n=== RESULTS ===\n";
            cout << "Original text: " << text << endl;
            cout << "Prepared text: " << preparedText << endl;
            cout << "Keyword: " << key << endl;
            cout << "Encrypted: " << encrypted << endl;
            break;
        }
        
        case 2: {
            cout << "\nEnter text to decrypt: ";
            getline(cin, text);
            cout << "Enter keyword: ";
            getline(cin, key);
            
            vector<vector<char>> matrix = createPlayfairMatrix(key);
            displayPlayfairMatrix(matrix);
            
            string decrypted = playfairDecrypt(text, key);
            
            cout << "\n=== RESULTS ===\n";
            cout << "Encrypted text: " << text << endl;
            cout << "Keyword: " << key << endl;
            cout << "Decrypted: " << decrypted << endl;
            break;
        }
        
        case 3: {
            displayPlayfairRules();
            
            // Example demonstration
            cout << "Example with keyword 'MONARCHY' and text 'INSTRUMENTS':\n";
            string exampleKey = "MONARCHY";
            string exampleText = "INSTRUMENTS";
            
            vector<vector<char>> matrix = createPlayfairMatrix(exampleKey);
            displayPlayfairMatrix(matrix);
            
            string preparedText = preparePlayfairText(exampleText);
            string encrypted = playfairEncrypt(exampleText, exampleKey);
            string decrypted = playfairDecrypt(encrypted, exampleKey);
            
            cout << "\n=== EXAMPLE RESULTS ===\n";
            cout << "Original: " << exampleText << endl;
            cout << "Prepared: " << preparedText << endl;
            cout << "Encrypted: " << encrypted << endl;
            cout << "Decrypted: " << decrypted << endl;
            break;
        }
        
        default:
            cout << "Invalid choice!" << endl;
    }
    
    return 0;
}