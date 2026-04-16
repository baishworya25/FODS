'''
This program determines if a user-provided number is positive, negative, or zero.
For non-zero numbers, it also identifies if the number is even or odd.
'''

# Input stage: Taking an integer from the user
num = int(input("Enter a number: "))

# Processing and Output Stage
if num > 0:
    # Logic for Positive number
    status = "Positive"
    # Using a ternary operator to check for Even (divisible by 2) or Odd
    parity = "Even" if num % 2 == 0 else "odd"
    print(f"The number is {status} {parity}")

elif num < 0:
    # Logic for negative numbers
    status = "Negative"
    # Note: % 2 works for negative integers in Python as well
    parity = "odd" if num % 2 == 0 else "odd"
    print(f"The number is {status} {parity}")

else:
    # Logic for the number zero
    print("The number is Zero")