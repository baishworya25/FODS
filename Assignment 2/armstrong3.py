'''
This script determines if a given number is an Armstrong number.
An Armstrong number of 'n' digits is equal to the sum of its 
digits each raised to the power of 'n'.
'''
def check_armstrong(val_str):
    # Determine the number of digits (this becomes the exponent/power)
    power = len(val_str)

    # Use list comprehension to raise each digit to the power and sum them up
    total = sum(int(digit) ** power for digit in val_str)

    # Compare the calculated sum to the original integer value
    if total == int(val_str):
        print(f"{val_str} is an Armstrong number.")
    else:
        print(f"{val_str} is NOT an Armstrong number.")

# Execute the function with user input
# Note: Input is kept as a string initially to easily calculate its length
check_armstrong(input("Enter a number to check: "))