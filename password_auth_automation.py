##not in operator to password authenticaton
import sys
email= (f"Please type your emailid",{sys.argv[1]})
password=(f"please type your password",{sys.argv[2]})
import re

email = input("Enter email: ")
password = input("Enter password: ")

# Email validation: only letters, numbers, and underscore
if re.fullmatch(r"[A-Za-z0-9_]+", email):
    email_valid = True
else:
    email_valid = False

# Password validation: minimum length 8
if len(password) >= 8:
    password_valid = True
else:
    password_valid = False

# Final check
if email_valid and password_valid:
    print("Login details are valid")
else:
    print("Invalid email or password")