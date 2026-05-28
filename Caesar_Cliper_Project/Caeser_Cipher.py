def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    
    # Adjust shift for decryption
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        # Check if character is an uppercase letter
        if char.isupper():
            # Shift within uppercase ASCII range (65-90)
            result += chr((ord(char) + shift - 65) % 26 + 65)
        # Check if character is a lowercase letter
        elif char.islower():
            # Shift within lowercase ASCII range (97-122)
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            # Leave punctuation, numbers, and spaces as they are
            result += char
            
    return result

def main():
    print("--- Caesar Cipher Program ---")
    
    # Get user input for encryption or decryption
    while True:
        mode = input("Do you want to (E)ncrypt or (D)ecrypt? ").strip().upper()
        if mode in ['E', 'ENCRYPT']:
            mode_choice = 'encrypt'
            break
        elif mode in ['D', 'DECRYPT']:
            mode_choice = 'decrypt'
            break
        else:
            print("Invalid choice. Please enter 'E' or 'D'.")

    message = input("Enter your message: ")
    
    # Get and validate the shift value
    while True:
        try:
            shift = int(input("Enter the shift value (integer): "))
            break
        except ValueError:
            print("Please enter a valid whole number.")
            
    # Perform the operation
    output = caesar_cipher(message, shift, mode_choice)
    
    print(f"\nResulting Text ({mode_choice}): {output}")

if __name__ == "__main__":
    main()