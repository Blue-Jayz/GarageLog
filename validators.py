#has all the input validation for different forms and teh data entry.
import string
import constants


def validate_username(username):
    #makes sure the length is within bounds
    username = username.strip()
    if len(username) < constants.MIN_USERNAME_LENGTH:
        return False, f'Username has to be at least {constants.MIN_USERNAME_LENGTH} characters long.'
    if len(username) > constants.MAX_USERNAME_LENGTH:
        return False, f'Username cannot be more than {constants.MAX_USERNAME_LENGTH} characters long.'

    #goes through each character to make sure it's only a letter or a number
    for char in username:
        if not char.isalnum():
            return False, 'Username can only have letters and numbers.'
    return True, ""
def validate_mileage(mileage_text):
    mileage_text = mileage_text.strip()
    if mileage_text == "":
        return False, "Mileage can't be blank."

    # loops through each character to make sure it is only digits so no negatives or letters
    for char in mileage_text:
        if not char.isdigit():
            return False, 'Mileage can only be a whole positive number.'

    #checks if the mileage is within bounds
    mileage = int(mileage_text)
    if mileage < 0:
        return False, 'Mileage cannot be negative.'
    if mileage > constants.MAX_MILEAGE:
        return False, f'Mileage cannot be greater than {constants.MAX_MILEAGE:,}.'
    return True, ""

def validate_password(password, confirm_password):
    if len(password) < constants.MIN_PASSWORD_LENGTH:
        return False, f'Password has to be at least {constants.MIN_PASSWORD_LENGTH} characters long.'

    #the password requirement flags
    upper = False
    lower = False
    num = False
    sym= False

    #goes through each of the characters looking at what it is
    for char in password:
        if char.isupper():
            upper = True
        elif char.islower():
            lower = True
        elif char.isdigit():
            num = True
        elif char in string.punctuation:
            sym = True

    if not upper:
        return False, 'Password needs a capital letter.'
    if not lower:
        return False, 'Password needs a lowercase letter.'
    if not num:
        return False, 'Password needs a number.'
    if not sym:
        return False, 'Password needs a symbol.'

    if password != confirm_password:
        return False, 'Passwords need to match.'

    return True, ""