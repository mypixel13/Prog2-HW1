secret = 7
guess = int(input())

if guess > secret:
    print("Too high")
elif guess < secret:
    print("Too low")
else:
    print("Correct")