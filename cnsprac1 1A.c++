#include <iostream>
using namespace std;

// Caesar Cipher Functions
string caesarEncrypt(string text, int key) {
    string result = "";
    for (char c : text) {
        if (isalpha(c)) {
            char base = isupper(c) ? 'A' : 'a';
            result += (c - base + key) % 26 + base;
        } else {
            result += c;
        }
    }
    return result;
}

string caesarDecrypt(string text, int key) {
    return caesarEncrypt(text, 26 - key);
}

// Modified Caesar Cipher Functions
bool isVowel(char c) {
    c = tolower(c);
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

string modifiedEncrypt(string text, int vowelKey, int consonantKey, int digitKey) {
    string result = "";
    for (char c : text) {
        if (isalpha(c)) {
            int base = isupper(c) ? 'A' : 'a';
            int key = isVowel(c) ? vowelKey : consonantKey;
            result += (c - base + key) % 26 + base;
        } else if (isdigit(c)) {
            result += (c - '0' + digitKey) % 10 + '0';
        } else {
            result += c;
        }
    }
    return result;
}

string modifiedDecrypt(string text, int vowelKey, int consonantKey, int digitKey) {
    string result = "";
    for (char c : text) {
        if (isalpha(c)) {
            int base = isupper(c) ? 'A' : 'a';
            int key = isVowel(c) ? vowelKey : consonantKey;
            result += (c - base - key + 26) % 26 + base;
        } else if (isdigit(c)) {
            result += (c - '0' - digitKey + 10) % 10 + '0';
        } else {
            result += c;
        }
    }
    return result;
}

// Vigenère Cipher Functions
void displayVigenereTable() {
    cout << "\nVigenère Cipher Table:\n";
    cout << "   ";
    for (char c = 'A'; c <= 'Z'; c++) {
        cout << c << " ";
    }
    cout << "\n";
    
    for (char row = 'A'; row <= 'Z'; row++) {
        cout << row << "  ";
        for (char col = 'A'; col <= 'Z'; col++) {
            char encryptedChar = ((row - 'A') + (col - 'A')) % 26 + 'A';
            cout << encryptedChar << " ";
        }
        cout << "\n";
    }
    cout << "\n";
}

string vigenereEncrypt(string text, string key) {
    string result = "";
    int keyIndex = 0;
    
    for (char c : text) {
        if (isalpha(c)) {
            char base = isupper(c) ? 'A' : 'a';
            char keyBase = isupper(key[keyIndex % key.length()]) ? 'A' : 'a';
            char keyChar = toupper(key[keyIndex % key.length()]);
            
            result += (c - base + keyChar - 'A') % 26 + base;
            keyIndex++;
        } else {
            result += c;
        }
    }
    return result;
}

string vigenereDecrypt(string text, string key) {
    string result = "";
    int keyIndex = 0;
    
    for (char c : text) {
        if (isalpha(c)) {
            char base = isupper(c) ? 'A' : 'a';
            char keyChar = toupper(key[keyIndex % key.length()]);
            
            result += (c - base - (keyChar - 'A') + 26) % 26 + base;
            keyIndex++;
        } else {
            result += c;
        }
    }
    return result;
}

// Main Program
int main() {
    int choice;
    cout << "Choose Cipher Type:\n";
    cout << "1. Caesar Cipher\n";
    cout << "2. Modified Caesar Cipher\n";
    cout << "3. Vigenère Cipher\n";
    cout << "Enter choice: ";
    cin >> choice;

    cin.ignore(); // Clear newline after choice
    string text;
    cout << "Enter text: ";
    getline(cin, text);

    switch (choice) {
        case 1: {
            int key;
            cout << "Enter Caesar key (1-25): ";
            cin >> key;

            string encrypted = caesarEncrypt(text, key);
            string decrypted = caesarDecrypt(encrypted, key);

            cout << "\nEncrypted: " << encrypted << endl;
            cout << "Decrypted: " << decrypted << endl;
            break;
        }

        case 2: {
            int vKey, cKey, dKey;
            cout << "Enter vowel key: ";
            cin >> vKey;
            cout << "Enter consonant key: ";
            cin >> cKey;
            cout << "Enter digit key: ";
            cin >> dKey;

            string encrypted = modifiedEncrypt(text, vKey, cKey, dKey);
            string decrypted = modifiedDecrypt(encrypted, vKey, cKey, dKey);

            cout << "\nEncrypted: " << encrypted << endl;
            cout << "Decrypted: " << decrypted << endl;
            break;
        }

        case 3: {
            displayVigenereTable();
            string key;
            cout << "Enter Vigenère key: ";
            getline(cin, key);

            string encrypted = vigenereEncrypt(text, key);
            string decrypted = vigenereDecrypt(encrypted, key);

            cout << "\nEncrypted: " << encrypted << endl;
            cout << "Decrypted: " << decrypted << endl;
            break;
        }

        default:
            cout << "Invalid choice." << endl;
    }

    return 0;
}