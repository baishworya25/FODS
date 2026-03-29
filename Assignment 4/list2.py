try:
    user_input = input("Enter at least 12 numbers separated by spaces: ")
    numbers = [int(x) for x in user_input.split()]

    if len(numbers) < 12:
        print("Error: Please enter at least 12 elements.")
    else:
        numbers.sort()
        print(f"Sorted list: {numbers}")
       
        print(f"Index 3-6: {numbers[3:6]}")
        print(f"Index 6-9: {numbers[6:9]}")
        print(f"Index 4-10: {numbers[4:10]}")
except ValueError:
    print("Error: Please enter valid integers only.")