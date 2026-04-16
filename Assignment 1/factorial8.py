'''
This program calculates the factorial of a positive integer.
It includes error handling for non-numeric inputs and a 
logical check to ensurethe number is not negative
'''
try:
    # Input Stage: Taking a positive integer from the user
    num = int(input("Enter a positive integer: "))

    # Logical Check: Factorials are only defined for non-negative integers
    if num < 0:
        print("invalid input! Please enter a positive integer.")
    else:
        # Processing Stage: Initializing the factorial result to 1
        fact = 1
        # Loop from 1 up to the number (inclusive)
        for i in range(1, num + 1):
            fact *= i # Multiplying the current total by the next integer

        # Output Stage: Displaying the final calculation
        print(f"Factorial of {num} is {fact}")

except ValueError:
    # Error Handling: Catches inputs that are not whole numbers (e.g., "abc" or "1.5")
    print("Invalid input! Please enter a positive integer. ")