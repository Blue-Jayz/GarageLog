#takes care of user registration, login, and the password hashing

from models import User

def hash_password(password, salt):
    """makes a secure hash from a plaintext password and salt"""
    pass

def login_user(username, password):
    """Tries to log the user in by checking the users.csv file """
    pass