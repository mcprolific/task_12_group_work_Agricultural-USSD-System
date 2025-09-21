import csv
import os
import hashlib

USER_FILE = "users.csv"
HEADERS = ["fullname", "username", "email", "phone", "role", "password"]

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def init_user_file():
    """Create users.csv with headers if not exists"""
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=HEADERS)
            writer.writeheader()

def register_user(fullname, username, email, phone, role, password):
    init_user_file()
    with open(USER_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writerow({
            "fullname": fullname,
            "username": username,
            "email": email,
            "phone": phone,
            "role": role,
            "password": hash_password(password)
        })

def user_exists(username):
    init_user_file()
    with open(USER_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["username"].lower() == username.lower():
                return True
    return False

def validate_login(username, password):
    init_user_file()
    with open(USER_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["username"].lower() == username.lower() and row["password"] == hash_password(password):
                return row
    return None
