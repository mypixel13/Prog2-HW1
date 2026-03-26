a = float(input())
b = float(input())
op = input()
if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    print("Error" if b == 0 else a / b)
elif op == '**':
    print(a ** b)
elif op == '%':
    print(a % b)
else:
    print("Invalid operation")