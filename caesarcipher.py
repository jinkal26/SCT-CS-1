# Caesar Cipher tool Implementation in Python 

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def main():
    print(" Caesar Cipher tool")
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (integer): "))
    choice = input("Type 'E' to Encrypt or 'D' to Decrypt: ").upper()

    if choice == 'E':
        print("Encrypted Message:", encrypt(message, shift))
    elif choice == 'D':
        print("Decrypted Message:", decrypt(message, shift))
    else:
        print("Invalid choice. Please type 'E' or 'D'.")
        
if __name__ == "__main__":
    main()

