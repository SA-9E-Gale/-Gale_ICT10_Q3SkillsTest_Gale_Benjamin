from pyscript import display, document


def username_verification(e):
    username = document.getElementById('username').value
    username_length = len(username)
    
    if username_length >= 3:
        return(True)
    else:
        return(False)


def password_verification(e):
    password = document.getElementById('password').value
    password_length = len(password)
    password_has_number = any(char.isdigit() for char in password)
    password_has_letter = any(char.isalpha() for char in password)
    password_has_special = any(char in '!@#$%^&*()_+-=[]{}|;:,.<>?' for char in password)

    all_valid = True
    
    if password_length < 8:
        all_valid = False
    if not password_has_letter:
        all_valid = False
    if not password_has_number:
        all_valid = False
    if not password_has_special:
        all_valid = False
    
    return(all_valid)


def account_creation(e):
    document.getElementById('output').innerHTML = ' '

    username = document.getElementById('username').value
    username_length = len(username)
    password = document.getElementById('password').value
    password_length = len(password)
    password_has_number = any(char.isdigit() for char in password)
    password_has_letter = any(char.isalpha() for char in password)
    password_has_special = any(char in '!@#$%^&*()_+-=[]{}|;:,.<>?' for char in password)
    
    checklist = ""
    
    # Username checklist
    if username_length >= 3:
        checklist += "✓ Username length (Minimum 3 characters)<br>"
    else:
        checklist += "✗ Username length (Minimum 3 characters)<br>"
    
    # Password checklist
    if password_length >= 8:
        checklist += "✓ Password length (Minimum 8 characters)<br>"
    else:
        checklist += "✗ Password length (Minimum 8 characters)<br>"
    
    if password_has_letter:
        checklist += "✓ Password contains at least ONE LETTER<br>"
    else:
        checklist += "✗ Password contains at least ONE LETTER<br>"
    
    if password_has_number:
        checklist += "✓ Password contains at least ONE NUMBER<br>"
    else:
        checklist += "✗ Password contains at least ONE NUMBER<br>"
    
    if password_has_special:
        checklist += "✓ Password contains at least ONE SPECIAL CHARACTER<br>"
    else:
        checklist += "✗ Password contains at least ONE SPECIAL CHARACTER<br>"
    
    document.getElementById('output').innerHTML = checklist
    
    username_valid = username_verification(e) == True
    password_valid = password_verification(e) == True
    
    if username_valid and password_valid:
        document.getElementById('output').innerHTML = ' '
        display(f'Account created, welcome aboard {username}!', target='output')