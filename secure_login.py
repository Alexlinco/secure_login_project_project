import bcrypt
import re
import json
import os

USER_DB = "users.json"

def load_users():
    if not os.path.exists(USER_DB) or os.path.getsize(USER_DB) == 0:
        return {}
    with open(USER_DB, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_users(users):
    with open(USER_DB, 'w') as f:
        json.dump(users, f)

def validate_username(username):
    return re.match(r'^[a-zA-Z0-9_]{4,16}$', username)

def register():
    users = load_users()
    username = input("Enter a new username: ")
    if not validate_username(username):
        print("Invalid username! Use 4-16 characters: letters, numbers, or underscore.")
        return

    if username in users:
        print("Username already exists.")
        return

    password = input("Enter a new password: ")
    if len(password) < 6:
        print("Password too short! Must be at least 6 characters.")
        return

    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    users[username] = hashed_pw
    save_users(users)
    print("User registered successfully!")

def login():
    users = load_users()
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username not in users:
        print("User not found.")
        return

    stored_pw = users[username].encode()
    if bcrypt.checkpw(password.encode(), stored_pw):
        print("Login successful!")
    else:
        print("Invalid password.")

def secure_login():
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    secure_login()
