n = int(input())

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

print("Even" if n % 2 == 0 else "Odd")

if 1 <= n <= 100:
    print("In range")
else:
    print("Out of range")