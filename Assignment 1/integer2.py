num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))

print(f"\nResults:")
print(f"Addition:{num1 + num2}")
print(f"multiplication:{num1 * num2}")
print(f"Division: {num1 / num2 if num2 != 0 else 'undefined (Div by 0)'}")
print(f"Modulus: {num1 % num2 if num2 != 0 else 'undefined'}")
print(f"Exponentiation:{num1 ** num2}")