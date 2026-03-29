def check_armstrong(val_str):
    power = len(val_str)
    total = sum(int(digit) ** power for digit in val_str)

    if total == int(val_str):
        print(f"{val_str} is an Armstrong number.")
    else:
        print(f"{val_str} is NOT an Armstrong number.")

check_armstrong(input("Enter a number to check: "))