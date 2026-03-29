try:
    num = int(input("Enter a positive integer: "))
    if num < 0:
        print("invalid input! Please enter a positive integer.")
    else:
        fact = 1
        for i in range(1, num + 1):
            fact *= i
        print(f"Factorial of {num} is {fact}")
except ValueError:
    print("Invalid input! Please enter a positive integer. ")