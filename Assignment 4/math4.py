'''
This program performs matrix addition, subtraction, and multiplication
while validating that the dimensions are compatible for these operations.
'''

import numpy as np

def matrix_ops():
    # Defining two 2*2 matrices for demostration
    mat1 = np.array([[1,2], [3,4]])
    mat2 = np.array([[5,6], [7,8]])

    # Matrix Addition and Subtraction 
    # Matrix Multiplication 
    if mat1.shape == mat2.shape:
        print("Addition:\n", mat1 + mat2)
        print("Subtraction:\n", mat1 - mat2)
        print("Multiplication (Element-wise):\n", mat1 * mat2)
    else:
        raise Exception("Error: matrix dimensions are not compatible")
matrix_ops()