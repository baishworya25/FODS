import random

target = random.randint(1, 50)
attempts = 7

print("Guess the number between 1 and 50!")

for i in range(attempts):
    guess = int(input(f"Attempt {i+1}: Enter your guess: "))
    
    if guess < target:
        print("Too low!")
    elif guess > target:
        print("Too high!")
    else:
        print("Correct! You won!")
        break
else:
    print(f"Better luck next time! The number was {target}.")