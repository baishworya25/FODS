'''
A simple game where the computer suimulates a 6 sided dice roll.
The user wins if they guess correctly, and gets a "so close"
message if their guess is off by exactly one.
'''
import random

def dice_game():
    # Generate a random integer between 1 and 6 (inclusive)
    dice_value = random.randint(1, 6)

    # Prompt user for a guess and convert the input string to an integer
    guess = int(input("Guess the dice roll (1-6): "))

    # Check for an exact match
    if guess == dice_value:
        print("Correct! \U0001F600") 

    # Check if the guess was only 1 number away from the actual roll
    # abs() ensures the difference is always positive (e.g., |4-5| = 1)
    elif abs(guess - dice_value) == 1:
        print(f"So close! the dice was {dice_value}. \U0001F610")
    
    # Handle all other incorrect guesses
    else:
        print(f"Wrong. The dice was {dice_value}.")

# Call the function to start the game 
dice_game()