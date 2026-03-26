password = input()

has_digit = any(char.isdigit() for char in password)
has_upper = any(char.isupper() for char in password)

if len(password) < 8:
    print("Weak")
elif has_digit and has_upper:
    print("Strong")
else:
    print("Medium")