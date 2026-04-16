'''
This program demostrates the use of arthmetic operators in Python.
It takes two integers as input and calculates their sum, product,
quotient, remainder, and exponentiation.
'''
# Input Stage: Taking two integers from the user
num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

# Output Stage: Displaying the results using f-strings
print(f"\nResults:")

# Addition: Summing the two numbers
print(f"Addition:{num1 + num2}")

# Multiplication: Calculating the product
print(f"multiplication:{num1 * num2}")

# Division: Using a conditional check to handle the potential division by zero error
print(f"Division: {num1 / num2 if num2 != 0 else 'undefined (Div by 0)'}")

# Modulus: Finding the remainder of the division
print(f"Modulus: {num1 % num2 if num2 != 0 else 'undefined'}")

# Exponentiation: Raising the first number to the power of the second
print(f"Exponentiation:{num1 ** num2}")