balance = 5000

choice = input("1-Balance 2-Deposit 3-Withdraw: ")

if choice == "1":
    print(balance)
elif choice == "2":
    amount = int(input())
    balance += amount
    print(balance)
elif choice == "3":
    amount = int(input())
    if amount <= balance:
        balance -= amount
        print(balance)
    else:
        print("Not enough money")