import numpy as np 
random_arr = np.random.randint(1, 100, 12)
random_arr.sort()
matrix = random_arr.reshape(3,4)
print("Original Sorted Array:", random_arr)
print("Reshaped Matrix (3*4):\n", matrix)