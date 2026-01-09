import json
import hashlib
import getpass

# ------------------ Helper Functions ------------------

def load_users():
    """Load users from JSON file."""
    try:
        with open("users.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_users(users):
    """Save users to JSON file."""
    with open("users.json", "w") as file:
        json.dump(users, file)

def hash_password(password):
    """Hash password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

# ------------------ Core Functions ------------------

def signup():
    users = load_users()
    username = input("Enter new username: ")
    if username in users:
        print("Username already exists!")
        return
    password = getpass.getpass("Enter new password: ")
    confirm = getpass.getpass("Confirm password: ")
    if password != confirm:
        print("Passwords do not match!")
        return
    users[username] = hash_password(password)
    save_users(users)
    print("Signup successful!")

def login():
    users = load_users()
    username = input("Enter your username: ")
    if username not in users:
        print("Username not found!")
        return

    attempts = 3
    while attempts > 0:
        password = getpass.getpass("Enter your password: ")
        if users[username] == hash_password(password):
            print("Login successful!")
            return
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Incorrect password! You have {attempts} attempt(s) left.")
            else:
                print("Too many failed attempts. Login locked.")

def reset_password():
    users = load_users()
    username = input("Enter your username to reset password: ")
    
    if username not in users:
        print("Username not found!")
        return

    # Ask for old password first
    old_password = getpass.getpass("Enter your old password: ")
    if users[username] != hash_password(old_password):
        print("Old password is incorrect!")
        return

    # Ask for new password and confirmation
    new_password = getpass.getpass("Enter new password: ")
    confirm = getpass.getpass("Confirm new password: ")
    if new_password != confirm:
        print("Passwords do not match!")
        return

    # Save new password
    users[username] = hash_password(new_password)
    save_users(users)
    print("Password has been reset successfully.")

#Delete user
def delete_user():
    users = load_users()
    username = input("Enter the username to delete: ")
    
    if username not in users:
        print("Username not found!")
        return

    # Ask for password before deletion
    password = getpass.getpass("Enter the password for this user: ")
    if users[username] != hash_password(password):
        print("Incorrect password! Cannot delete user.")
        return

    # Confirm deletion
    confirm = input(f"Are you sure you want to delete '{username}'? (y/n): ")
    if confirm.lower() == 'y':
        del users[username]
        save_users(users)
        print(f"User '{username}' has been deleted.")
    else:
        print("Deletion canceled.")

# ------------------ Main Menu ------------------

def main():
    while True:
        print("\n=== Mini Login System ===")
        print("1. Signup")
        print("2. Login")
        print("3. Reset Password")
        print("4. Delete User")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            signup()
        elif choice == "2":
            login()
        elif choice == "3":
            reset_password()
        elif choice == "4":
            delete_user()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

# ------------------ Run Program ------------------

if __name__ == "__main__":
    main()
