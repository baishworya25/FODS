num = int(input("Enter a number: "))

if num > 0:
    status = "Positive"
    parity = "Even" if num % 2 == 0 else "odd"
    print(f"The number is {status} {parity}")
elif num < 0:
    status = "Negative"
    parity = "odd" if num % 2 == 0 else "odd"
    print(f"The number is {status} {parity}")
else:
    print("The number is Zero")