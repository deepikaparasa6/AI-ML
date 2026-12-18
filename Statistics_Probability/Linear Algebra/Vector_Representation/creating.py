import numpy as np
vector = np.array(
    [10,20,30]
)
print(vector)
print(vector.ndim)
print(vector.shape)
print(vector.size)
print(vector.dtype)
row_vector = np.array([[2, 4, 6]]) # shape: (1, 3)
column_vector = np.array([[2], [4], [6]]) # shape: (3, 1)
print(row_vector.shape)
print(column_vector.shape)
print(column_vector.T)
res = row_vector + column_vector
print(res)