# check the validity of email from user input

email = input("Enter email: ")

if "@" in email and "." in email and email[0] != "@" and email[-1] != ".":
    print("Valid email")
else:
    print("Invalid email")
