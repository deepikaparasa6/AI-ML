''' Create a vector containing 10, 20, 30, 40 and 50. Print the entire vector, first element,
last element, number of elements and number of dimensions'''

import numpy as np

# Create a vector
a = np.array([10, 20, 30, 40, 50])

# Print the vector
print("Entire vector:", a)

# First element
print("First element:", a[0])

# Last element
print("Last element:", a[-1])

# Number of elements
print("Number of elements:", a.size)

# Number of dimensions
print("Number of dimensions:", a.ndim)