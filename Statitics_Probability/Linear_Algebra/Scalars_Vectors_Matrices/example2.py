''' 
Create a vector containing 10, 20, 30, 40 and 50. Print the entire vector, first element,
last element, number of elements and number of dimensions'''

import numpy as np
vector = np.array([10,20,30,40,50])
print(vector)
print(vector[0])
print(vector[-1])
print(vector.ndim)
print(vector.size)