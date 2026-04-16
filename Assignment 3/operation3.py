'''
This program performs basic arthmetic operations (additiom and subtraction) on 
a list of integers provided by the user. It logs each calculation with a 
timestamp into a file named 'math_history.txt' and displays the entire 
calculation history upon exiting.
'''
from datetime import datetime

def perform_math():
    # Infinite loop to keep the program running until the user chooses to 'exit'
    while True:
        try:
            # Get user input and handle the exit condition
            user_input = input("Enter integers seprated by space (or 'exit' to quit): ")
            if user_input.lower() == 'exit':
                break

            # Convert the input string into a list of integers using list comprehension
            nums = [int(x) for x in user_input.split()]

            # Validation: ensure at least two numbers are provided for operations
            if len(nums) < 2:
                print("please enter at least two numbers.")
                continue

            # Perform calculations
            res_add = sum(nums)
            # Subtracts all subsequent numbers from the first number in the list
            res_sub = nums[0] - sum(nums[1:])

            # Log results to a file using 'append' mode ('a')
            with open("math_history.txt", "a") as f:
                # Generate a readable timestamp (Year-Month-Day Hour:Minute:Second)
                timestamp = datetime.now() .strftime("%Y-%m-%d %H:%M:%S")
                # Write formatted results into the file
                f.write(f"[{timestamp}] Input: {nums} | Add: {res_add}, Sub: {res_sub}\n")

        except ValueError:
            # Handles cases where the user enters non-integer characters
            print("Invalid input. Please enter numbers only.")

    # After exiting the loop, read and display the history from the file
    print("\n--- Saved Results ---")
    with open("math_history.txt", "r") as f:
        print(f.read())

# Entry point of the script
if __name__ == "__main__":
    perform_math()