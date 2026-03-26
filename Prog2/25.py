print("1 - Add")
print("2 - Subtract")
print("3 - Multiply")
print("4 - Exit")

choice = input("Choose: ")

if choice == "1":
    a = int(input())
    b = int(input())
    print(a + b)

elif choice == "2":
    a = int(input())
    b = int(input())
    print(a - b)

elif choice == "3":
    a = int(input())
    b = int(input())
    print(a * b)

elif choice == "4":
    print("Exit")

else:
    print("Invalid choice")