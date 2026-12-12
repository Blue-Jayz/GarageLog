#takes care of user registration, login, and the password hashing

import random
import string
import hashlib
import csv_storage
import validators

def generate_salt():
    letters = string.ascii_letters + string.digits
    salt = ''
    for i in range(16):
        salt += random.choice(letters)
    return salt

def hash_password(password, salt):
    #makes a secure hash from a plaintext password and salt
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return hashed.hex()

def register_user(username, password, confirm_password):
    #first checks the username and password rules
    valid_user, error = validators.validate_username(username)
    if not valid_user:
        return None, error

    valid_pass, error = validators.validate_password(password, confirm_password)
    if not valid_pass:
        return None, error

    #makes sure no one already has the username
    users = csv_storage.get_all_users()
    for user in users:
        if user.username.lower() == username.strip().lower():
            return None, "That username has unfortunately been taken."

    #hashes the password and saves teh new user
    salt = generate_salt()
    password_hash = hash_password(password, salt)
    new_user = csv_storage.add_user(username, password_hash, salt)
    return new_user, ""


def login_user(username, password):
    #Tries to log the user in by checking the users.csv file
    username = username.strip()
    users = csv_storage.get_all_users()

    #goes through all users to find a match
    for user in users:
        if user.username.lower() == username.lower():
            check = hash_password(password, user.salt)
            if check == user.password_hash:
                return user, ""
    return None, "Invalid username or password"