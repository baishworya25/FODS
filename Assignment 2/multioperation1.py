'''
This function takes two numbers and performs basic arithmetic.
It outputs the sum, difference, product, and quotient,
with a built-in safety check for division by zero.
'''
def calculate_all(a,b):
    # perform and print addition
    print(f"Sum: {a + b}")

    # perform and print subtraction
    print(f"Difference: {a - b}")

    # perform and print multiplication
    print(f"Product: {a * b}")

    # perform division wit a ternary operator to handle zero-division errors
    # if b is 0, it prints 'undefined' instead of crashing the program
    print(f"Quotient: {a / b if b != 0 else 'Undefined'}")

# execute the function with sample arguments 10 and 5
calculate_all(10,5)