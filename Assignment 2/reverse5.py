'''
This script takes a list of strings and retuens a new list
sorted in descending alphabetical oredr (Z to A).
'''
def sort_names_reverse(names):
    # the sorted() function creates a NEW list, leaving the original unchanged.
    # reverse=True tells Python to sort from Z to A instead of A to Z.
    return sorted(names, reverse=True)

# Define a sample list of student names in no particular order
students = ["Alice", "Zack", "Charlie", "David"]

# Call the function and print the formatted result
print(f"Sorted: {sort_names_reverse(students)}")