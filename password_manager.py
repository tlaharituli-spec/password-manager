from cryptography.fernet import Fernet
import os

# ---------------- KEY GENERATION ----------------
def load_key():
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as key_file:
            key_file.write(key)
    else:
        with open("key.key", "rb") as key_file:
            key = key_file.read()
    return key

key = load_key()
fernet = Fernet(key)

# ---------------- ADD PASSWORD ----------------
def add_password():
    site = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    data = f"{site} | {username} | {password}"
    encrypted = fernet.encrypt(data.encode())

    with open("passwords.txt", "ab") as f:
        f.write(encrypted + b"\n")

    print("Password saved securely!")

# ---------------- VIEW PASSWORDS ----------------
def view_passwords():
    if not os.path.exists("passwords.txt"):
        print("No passwords saved yet!")
        return

    with open("passwords.txt", "rb") as f:
        for line in f:
            try:
                decrypted = fernet.decrypt(line.strip()).decode()
                print(decrypted)
            except:
                print("Error decrypting data")

# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("\n--- PASSWORD MANAGER ---")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

main()