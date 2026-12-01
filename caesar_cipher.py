
# ============================================
# PROJECT: CAESAR CIPHER ENCRYPTION & DECRYPTION
# INTERNSHIP: SKILLCRAFT TECHNOLOGY
# TASK: 01 - CYBER SECURITY
# ============================================


def encrypt(message, shift):
    """
    Encrypts a message using Caesar Cipher.
    """

    encrypted_message = ""

    # Normalize shift to the range 0-25
    shift = shift % 26

    for char in message:

        if char.isupper():

            # Encrypt uppercase letters
            new_char = chr(
                (ord(char) - ord('A') + shift) % 26 + ord('A')
            )

            encrypted_message += new_char

        elif char.islower():

            # Encrypt lowercase letters
            new_char = chr(
                (ord(char) - ord('a') + shift) % 26 + ord('a')
            )

            encrypted_message += new_char

        else:

            # Preserve spaces, numbers and symbols
            encrypted_message += char

    return encrypted_message


def decrypt(message, shift):
    """
    Decrypts a message using Caesar Cipher.
    """

    return encrypt(message, -shift)


def main():

    print("\n======================================")
    print("       CAESAR CIPHER APPLICATION")
    print("======================================")

    while True:

        print("\nChoose an operation:")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":

            message = input("\nEnter your message: ")

            try:
                shift = int(input("Enter shift value: "))

                result = encrypt(message, shift)

                print("\n---------- RESULT ----------")
                print("Original Message :", message)
                print("Shift Value      :", shift)
                print("Encrypted Message:", result)
                print("----------------------------")

            except ValueError:
                print("\nError: Shift must be an integer!")

        elif choice == "2":

            message = input("\nEnter encrypted message: ")

            try:
                shift = int(input("Enter shift value: "))

                result = decrypt(message, shift)

                print("\n---------- RESULT ----------")
                print("Encrypted Message:", message)
                print("Shift Value      :", shift)
                print("Decrypted Message:", result)
                print("----------------------------")

            except ValueError:
                print("\nError: Shift must be an integer!")

        elif choice == "3":

            print("\nThank you for using Caesar Cipher!")
            print("Exiting application...")
            break

        else:

            print("\nInvalid choice! Please select 1, 2 or 3.")


# Program execution starts here
if __name__ == "__main__":
    main()
