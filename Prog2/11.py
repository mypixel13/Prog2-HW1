balance = 1000
amount = int(input("Withdraw: "))

if amount <= balance:
    balance -= amount
    print("New balance:", balance)
else:
    print("Not enough money")