'''
This script accepts a space separated string of numbers'
converts them to integers, removes any duplicates, 
and returns a sorted list of unique values.
'''
def clean_list():
    # Prompt user for a string of numbers 
    raw_input = input("Enter numbers seprated by space: ")

    # Use list comprehension to split the string and convert each piece to an int
    num_list = [int(x) for x in raw_input.split()]

    # removes all duplicate numbers
    # converts the set back into a list format
    # organizes the unique numbers in ascending order
    unique_sorted = sorted(list(set(num_list)))
    return unique_sorted

# Execute the function and display the final "cleaned" result
print(f"Cleaned List: {clean_list()}")