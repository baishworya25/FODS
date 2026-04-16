'''
This program demonstrates advanced mathematical operations using the 
math modeule and power operators. It calculates the cube, cube root,
logarithms, and high-power exponentiation of a user-provided number.
'''
import math

# Input Stage: Taking a floating-point number from the user
num = float(input("Enter a number: "))

# Output Stage: Performing and displaying mathematical calculations
print(f"Results for{num}:")
# Output stage: Performing and displaying mathematical calculations
print(f"Cube: {num**3}")
# Calculating the cube (power of 3)
print(f"Cube Root: {num**(1/3)}")
# Natural Logarithm: Checks if num > 0 to avoid a math domain error
print(f"natural log (In): {math.log(num) if num > 0 else 'Invalid input'}")
# Base-2 logarithm: Commonly used in computer science/binary calculations
print(f"Base-2 log: {math.log2(num) if num > 0 else 'Invalid input'}")
# Exponentation: Raising the number to the power of 6
print(f"Raised to power of 6: {num**6}")