'''  Create A = [[10,20,30],[40,50,60],[70,80,90]] using NumPy. Print the matrix, shape,
number of dimensions, element at row 2/column 3 and element at row 3/column 1.'''

import numpy as np
matrix = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
print(matrix)
print(matrix.shape)
print(matrix.ndim)
print(matrix[1][2])
print(matrix[2][0])