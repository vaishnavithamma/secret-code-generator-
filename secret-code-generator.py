# Secret Code Generator (Caesar Cipher)
# Author: Vaishnavi Thamma
# Objective: Encode and Decode messages by shifting letters in the alphabet.

# ---------------------------------------------
# Function to encode a message
# ---------------------------------------------
def encode_message(message, shift):
    encoded = ""
    for char in message:
        if char.isalpha():  # Only encode letters
            # For uppercase letters
            if char.isupper():
                encoded += chr((ord(char) - 65 + shift) % 26 + 65)
            # For lowercase letters
            else:
                encoded += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            encoded += char  # Keep spaces and punctuation unchanged
    return encoded


# ---------------------------------------------
# Function to decode a message
# ---------------------------------------------
def decode_message(message, shift):
    decoded = ""
    for char in message:
        if char.isalpha():
            if char.isupper():
                decoded += chr((ord(char) - 65 - shift) % 26 + 65)
            else:
                decoded += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            decoded += char
    return decoded


# ---------------------------------------------
# Function to display the main menu
# ---------------------------------------------
def display_menu():
    print("\n=== Secret Code Generator ===")
    print("1. Encode a Message")
    print("2. Decode a Message")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")
    return choice


# ---------------------------------------------
# Function to handle user input and process requests
# ---------------------------------------------
def handle_user_choice():
    while True:
        choice = display_menu()

        if choice == "1":
            # Encode message
            message = input("Enter the message to encode: ")
            try:
                shift = int(input("Enter the shift value (1-25): "))
                if not 1 <= shift <= 25:
                    print("Shift value must be between 1 and 25.")
                    continue
            except ValueError:
                print("Invalid input! Please enter a number.")
                continue

            encoded = encode_message(message, shift)
            print(f"\nEncoded Message: {encoded}")

        elif choice == "2":
            # Decode message
            message = input("Enter the message to decode: ")
            try:
                shift = int(input("Enter the shift value used during encoding: "))
                if not 1 <= shift <= 25:
                    print("Shift value must be between 1 and 25.")
                    continue
            except ValueError:
                print("Invalid input! Please enter a number.")
                continue

            decoded = decode_message(message, shift)
            print(f"\nDecoded Message: {decoded}")

        elif choice == "3":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


# ---------------------------------------------
# Main program execution
# ---------------------------------------------
if __name__ == "__main__":
    handle_user_choice()
