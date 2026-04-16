'''
A functional calculator that demostrates addition, multiplication,
standard division, floor division and exponentitaion.
Includes safety checks for division by zero.
'''
# Returns the sum of two numbers
def add(a,b): return a + b
# Returns the product of two numbers
def multiply(a,b): return a * b
# Returns the quotient as a float inclues a check to prevent ZeroDivisionError
def divide(a,b): return a / b if b != 0 else "Error"
# Returns 'a' raised to the power of 'b'
def floor_divide(a, b): return a // b if b != 0 else "Error"
# Returns 'a' raised to the power of 'b'
def exponent(a, b): return a ** b

# Collect user input and convert to integers
x = int(input("Enter first number: "))
y= int(input("Enter second number: "))

# Display results using formattef strings (f-strings)
print(f"Addition: {add(x, y)}")
print(f"Multiplication: {multiply(x, y)}")
print(f"Divission: {divide(x, y)}")
print(f"Floor Division: {floor_divide(x, y)}")
print(f"Exponentation: {exponent(x, y)}")