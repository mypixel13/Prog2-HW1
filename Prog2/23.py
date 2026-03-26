salary = int(input("Salary: "))
history = input("Credit history (good/bad): ")

if salary > 200000 and history == "good":
    print("Approved")
else:
    print("Rejected")