user_name = input()
N = len(user_name)
if N < 5:
    print("username is invalid, it must contain at least 5 characters.")
elif user_name.strip() == "":
    print("username is invalid, it must not contain only spaces.")
elif user_name.lower() == "admin":
    print("username is invalid, it must not be equal to 'admin'.")
else:
    print("username is valid")