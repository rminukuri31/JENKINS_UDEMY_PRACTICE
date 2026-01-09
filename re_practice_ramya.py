#RE module practice
import re
email="ramya.minu@gmail.com"
pattern=r"^[A-Za-z0-9._]+@cox\.com$"
if re.search(pattern,email):
    print("valid mail, continue")
else:
    print("invalid email")

