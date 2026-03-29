def clean_list():
    raw_input = input("Enter numbers seprated by space: ")
    num_list = [int(x) for x in raw_input.split()]
    unique_sorted = sorted(list(set(num_list)))
    return unique_sorted

print(f"Cleaned List: {clean_list()}")