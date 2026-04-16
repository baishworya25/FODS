'''
It selects a random integer between 1 and 50.
The user has 7 attempts to guess it, receiving "too high"
or "too low" feedback after each try.
'''
import random

# generate a random target number and set the maximum allowed attempts
target = random.randint(1, 50)
attempts = 7

print("Guess the number between 1 and 50!")

# Loop through the range of attempts (0 to 6)
for i in range(attempts):
    # Prompt user for input and convert it to an integer
    guess = int(input(f"Attempt {i+1}: Enter your guess: "))
    
    # Compare the guess to the target number
    if guess < target:
        print("Too low!")
    elif guess > target:
        print("Too high!")
    else:
        # If the guess is correct, congratulate the user and exit the loop
        print("Correct! You won!")
        break
else:
    # This block executes only if the loop finishes without hitting 'break'
    # (i.e., the user ran out of attempts)
    print(f"Better luck next time! The number was {target}.")