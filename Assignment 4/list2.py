'''
This program accepts user input to create a list, sort it, 
and extracts specific sub-lists using python slicing.
'''

def list_operations():
    try:
        # Promoting user for input numbers must be seprated by spaces
        user_input = input("Enter at least 12 numbers separated by spaces: ")
        # Converting the string input into a list of integers
        numbers = [int(x) for x in user_input.split()]

        # Validating the length requirement (minimum 12 elements)
        if len(numbers) < 12:
         print("Error: Please enter at least 12 elements.")
         return 
        
        #Sorting the list
        numbers.sort()
        print(f"\nSorted list: {numbers}")
       
         # Slicing the sorted list at specific index ranges
        print(f"Index 3-6: {numbers[3:6]}")
        print(f"Index 6-9: {numbers[6:9]}")
        print(f"Index 4-10: {numbers[4:10]}")
    except ValueError:
        print("Error: Please enter valid integers only.")

if __name__ == "__main__":
   list_operations()