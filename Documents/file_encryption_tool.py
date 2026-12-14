from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path


KEY_FILE = Path("secret.key")


def generate_key():
    """Generate and save a Fernet key."""
    if not KEY_FILE.exists():
        key = Fernet.generate_key()
        KEY_FILE.write_bytes(key)
        print("Encryption key generated and saved.")
    else:
        print("Existing encryption key found.")


def encrypt_file():
    """Encrypt a file and delete the original after saving."""
    filename = input("Enter the file name to encrypt: ")
    file_path = Path(filename)

    if not file_path.is_file():
        print("File not found.")
        return

    if file_path.suffix == ".enc":
        print("This file is already encrypted.")
        return

    encrypted_path = Path(str(file_path) + ".enc")

    if encrypted_path.exists():
        print("Encrypted file already exists. Nothing was changed.")
        return

    try:
        key = KEY_FILE.read_bytes()
        fernet = Fernet(key)

        data = file_path.read_bytes()
        encrypted_data = fernet.encrypt(data)

        encrypted_path.write_bytes(encrypted_data)

        # Delete original only after encrypted file is saved
        file_path.unlink()

        print("File encrypted successfully!")
        print(f"Saved as: {encrypted_path}")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


def decrypt_file():
    """Decrypt an encrypted file and restore the original."""
    filename = input("Enter the .enc file name: ")
    encrypted_path = Path(filename)

    if not encrypted_path.is_file():
        print("Encrypted file not found.")
        return

    if encrypted_path.suffix != ".enc":
        print("Please select a .enc file.")
        return

    original_path = encrypted_path.with_suffix("")

    if original_path.exists():
         print("Original file already exists. Nothing was changed.")
         return

    try:
        key = KEY_FILE.read_bytes()
        fernet = Fernet(key)

        encrypted_data = encrypted_path.read_bytes()
        decrypted_data = fernet.decrypt(encrypted_data)

        original_path.write_bytes(decrypted_data)

        encrypted_path.unlink()

        print("File decrypted successfully!")
        print(f"Restored as: {original_path}")

    except InvalidToken:
        print("Wrong key or damaged encrypted file.")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


def main():
    generate_key()

    while True:
        print("\n--- FILE ENCRYPTION TOOL ---")
        print("1. Lock (Encrypt)")
        print("2. Unlock (Decrypt)")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            encrypt_file()

        elif choice == "2":
            decrypt_file()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()