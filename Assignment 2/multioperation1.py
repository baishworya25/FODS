def calculate_all(a,b):
    print(f"Sum: {a + b}")
    print(f"Difference: {a - b}")
    print(f"Product: {a * b}")
    print(f"Quotient: {a / b if b != 0 else 'Undefined'}")
calculate_all(10,5)