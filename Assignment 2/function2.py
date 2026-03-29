def add(a,b): return a + b
def multiply(a,b): return a * b
def divide(a,b): return a / b if b != 0 else "Error"
def floor_divide(a, b): return a // b if b != 0 else "Error"
def exponent(a, b): return a ** b

x = int(input("Enter first number: "))
y= int(input("Enter second number: "))

print(f"Addition: {add(x, y)}")
print(f"Multiplication: {multiply(x, y)}")
print(f"Divission: {divide(x, y)}")
print(f"Floor Division: {floor_divide(x, y)}")
print(f"Exponentation: {exponent(x, y)}")