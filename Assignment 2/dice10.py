import random

def dice_game():
    dice_value = random.randint(1, 6)
    guess = int(input("Guess the dice roll (1-6): "))

    if guess == dice_value:
        print("Correct! \U0001F600") 
    elif abs(guess - dice_value) == 1:
        print(f"So close! the dice was {dice_value}. \U0001F610")
    else:
        print(f"Wrong. The dice was {dice_value}.")

dice_game()