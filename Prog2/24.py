login = "admin"
password = "1234"


user_login = input("Login: ")
user_pass = input("Password: ")

if user_login == login and user_pass == password:
    print("Access granted")
else:
    print("Try again")


    user_login = input("Login: ")
    user_pass = input("Password: ")

    if user_login == login and user_pass == password:
        print("Access granted")
    else:
        print("Blocked")