# 10. Take a password string and check basic rules (length >= 8 and contains at least one digit).

password = input(
    '''  
        Minimum length: 8–12 characters
        Uppercase letter: At least one (A–Z)
        Lowercase letter: At least one (a–z)
        Digit: At least one (0–9)
        Special character: At least one (e.g., !@#$%^&*)
        No whitespace: Ensure no leading, trailing, or internal spaces

        Enter password: 
    '''
)


if not (8 <= len(password) <= 12):
    print("Please enter password in the 8–12 character range!")
else:
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    has_space = False

    special_chars = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"


    for ch in password:
        if 'A' <= ch <= 'Z':
            has_upper = True
        elif 'a' <= ch <= 'z':
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch.isspace():
            has_space = True
        elif ch in special_chars:
            has_special = True


    if has_space:
        print("Invalid: Password must not contain any whitespace!")
    elif not has_upper:
        print("Invalid: Enter at least one uppercase letter (A-Z)!")
    elif not has_lower:
        print("Invalid: Enter at least one lowercase letter (a-z)!")
    elif not has_digit:
        print("Invalid: Enter at least one digit (0-9)!")
    elif not has_special:
        print("Invalid: Enter at least one special character (e.g., !@#$%^&*)!")
    else:
        print("Valid Password!")