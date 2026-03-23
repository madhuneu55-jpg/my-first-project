# my-first-project
import re
# minimum length of password
def check_password_strength(password):
    if len(password) < 8:
            return "weak : password must be atleast 8 character long"
    # it should contain atleast one uppercase letter
    if not re.search(r"[A-Z]",password):
        return "weak: it should contain atleast one uppercase letter"
    # conatins number
    if not re.search(r"[0-9]",password):
        return "weak:it should contain atleast one number"
    # contains lowercase
    if not re.search (r"[a-z]",password):
        return "weak:it should contain atleast one lowercase letter"
    # special character
    if not re.search(r"[!@#$%^&*]",password):
        return "weak: add aleast one speacial character"

        return "strong password"
    # main program
    password = input("enter a password to check:")
    result = check_password_strength(password)
    print(result)