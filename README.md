# SCT-CS-1
A dual-mode encryption tool that bridges ancient cryptography with modern design.
This Python-based command-line utility implements both the classic Caesar Cipher and a modernized variant, allowing users to encrypt and decrypt messages with clarity, flexibility, and educational insight.

Ancient caesar cipher tool: 
The Caesar Cipher is a substitution cipher where each letter in the plaintext is shifted a fixed number of places down the alphabet. For example, with a shift of 3:
- `A` becomes `D`
- `B` becomes `E`
- ...
- `Z` wraps around to `C`

> ⚠️ **Note:** Caesar Cipher is not secure for modern cryptographic use. It’s vulnerable to brute-force attacks and frequency analysis. This tool is intended for educational and demonstrative purposes only.

What Makes a Cipher “Modern”?
To modernize the Caesar Cipher, you need to address its weaknesses:
- Fixed shift → easily brute-forced
- No key management
- No randomness or entropy
- No resistance to frequency analysis

How Modern Caesar Cipher Works
Instead of using a static shift, the modern version derives the shift from a user-defined key:
shift = sum(ord(c) for c in key) % 26
This means:
- Every user gets a unique encryption result based on their key
- The cipher becomes resistant to simple brute-force attacks
- It mimics the behavior of stream ciphers by varying shifts per character (if extended)
