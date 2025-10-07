def atbash_cipher(text):
    result = ""

    for char in text:
        if char.isalpha():
            # Making UPPERCASE letters
            if char.isupper():
                result += chr(65 + (25 - (ord(char) - 65)))
            # Making LOWERCASE letters
            else:
                result += chr(97 + (25 - (ord(char) - 97)))
        else:
            # Non-alphabet characters remain unchanged
            result += char

    return result

def main():
    print("Atbash Cipher")
    plaintext = input("Enter plaintext: ")

    # Encryption using Atbash
    encrypted = atbash_cipher(plaintext)
    print("\nEncrypted (Atbash):", encrypted)

    # Decryption using Atbash
    decrypted = atbash_cipher(encrypted)
    print("Decrypted (Original):", decrypted)
    
if __name__ == "Main":
    main()
