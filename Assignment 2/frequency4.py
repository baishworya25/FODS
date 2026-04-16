'''
This script processes multiple lists to count how many times
each unique number appears. It uses a dictionary to store
the number as a 'key' and its frequency as the 'value'.
'''
def count_occurences(numbers):
    # Initialize an empty dictionary to store number-to-count mappings
    counts = {}

    # Interate through each number in the provided list
    for n in numbers:
        # Update the dictionary: fetch the current count of 'n' (defaulting to 0)
        # and increment it by 1
        counts[n] = counts.get(n,0) + 1

    # return the resulting frequency dictionary
    return counts

# define a collection of lists to test the function
test_lists = [[1,2,2,3], [5,5,5], [10,20,10,30,20]]

# loop through the test lists using enumerate to keep track of the list number
# 'i' starts at 1 for more human-readable output
for i, lst in enumerate(test_lists, 1):
    # Call the function for each list and display the results
    print(f"list {i}: {count_occurences(lst)}")