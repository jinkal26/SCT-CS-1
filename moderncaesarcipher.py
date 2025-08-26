def derive_shift(key):
    """Derive a dynamic shift value from the key."""
    return sum(ord(c) for c in key) % 26

def caesar_cipher(text, key, mode='encrypt'):
    shift = derive_shift(key)
    if mode == 'decrypt':
        shift = -shift

    result = ''
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  # Preserve punctuation, digits, emojis
    return result

def main():
    print(" Modern Caesar Cipher Tool")
    mode = input("Choose mode (encrypt/decrypt): ").strip().lower()
    if mode not in ['encrypt', 'decrypt']:
        print(" Invalid mode. Use 'encrypt' or 'decrypt'.")
        return

    message = input("Enter your message: ")
    key = input("Enter your encryption key (any string): ").strip()

    if not key:
        print(" Key cannot be empty.")
        return

    result = caesar_cipher(message, key, mode)
    print(f"\n {mode.capitalize()}ed Message:\n{result}")

if __name__ == "__main__":
    main()