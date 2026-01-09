import json
import hashlib

FILE = "users.json"

# ---------- Data Layer ----------

def load_users():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ---------- Logic Layer ----------

def signup_user(username, password, confirm):
    if not username or not password:
        return False, "All fields required"

    users = load_users()

    if username in users:
        return False, "Username already exists"

    if password != confirm:
        return False, "Passwords do not match"

    users[username] = hash_password(password)
    save_users(users)
    return True, "Signup successful"

def login_user(username, password):
    users = load_users()

    if username not in users:
        return False, "User not found"

    if users[username] != hash_password(password):
        return False, "Incorrect password"

    return True, "Login successful"

def change_password(username, old_password, new_password, confirm):
    users = load_users()

    if username not in users:
        return False, "User not found"

    if users[username] != hash_password(old_password):
        return False, "Old password incorrect"

    if new_password != confirm:
        return False, "Passwords do not match"

    users[username] = hash_password(new_password)
    save_users(users)
    return True, "Password updated"

def delete_user(username, password):
    """Delete user after verifying password."""
    users = load_users()

    if username not in users:
        return False, "User not found"

    if users[username] != hash_password(password):
        return False, "Incorrect password"

    del users[username]
    save_users(users)
    return True, f"User '{username}' deleted successfully."
