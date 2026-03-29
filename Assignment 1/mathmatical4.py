import math

num = float(input("Enter a number: "))

print(f"Cube: {num**3}")
print(f"Cube Root: {num**(1/3)}")
print(f"natural log (In): {math.log(num) if num > 0 else 'Invalid input'}")
print(f"Base-2 log: {math.log2(num) if num > 0 else 'Invalid input'}")
print(f"Raised to power of 6: {num**6}")