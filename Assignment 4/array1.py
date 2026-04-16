'''
This program demostrates basic NumPy array operations including
calculating the sum, mean, and finding the maximum and minimum 
values.
'''
import numpy as np
# Creating a Numpy array with the values specified in the assignment.
def calculate_array_stats():
    data = np.array([10, 20, 30, 40, 50])
    
    # Using NumPy built-in functions to perform statistical calculations
    total_sum = np.sum(data) # Calculates the sum of all elements
    mean_val = np.mean(data) # Calculates the average
    max_val = np.max(data) # Finds the largest number
    min_val = np.min(data) # Finds the smallest number

    # Printing the results clearly for the report screenshot
    
    print(f"Array: {data}")
    print(f"Total Sum: {total_sum}")
    print(f"Mean Value: {mean_val}")
    print(f"Largest Value: {max_val}")
    print(f"Smallest Value: {min_val}")

if __name__ == "__main__":
    calculate_array_stats()