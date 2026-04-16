'''
This program generates 12 random integers, sort them,
and reshapes the 1D array into a 3*4 2D matrix.
'''
import numpy as np 

def reshape_demo():
    #Genarating 12 random integers between 1 and 100
    
    random_arr = np.random.randint(1, 101, size=12)
    
    #Sorting the array before reshaping
    random_arr.sort()

    # Reshaping the 1D array into a 3*4 matrix (3 rows, 4 columns)
    matrix = random_arr.reshape(3,4)

    print("Original Sorted Array:", random_arr)
    print("Reshaped Matrix (3*4):\n", matrix)

if __name__ == "__main__":
    reshape_demo()