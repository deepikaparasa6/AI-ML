''' A dataset contains 10,000 customers and 15 features per customer.
Determine matrix shape, total numerical values, storage complexity and the meaning of rows and columns'''

import numpy as np

# Create a dataset
customers = np.zeros((10000, 15))

# Matrix shape
print("Matrix shape:", customers.shape)

# Total numerical values
print("Total values:", customers.size)

# Number of rows
print("Number of customers:", customers.shape[0])

# Number of columns
print("Number of features:", customers.shape[1])

# Storage complexity
print("Storage complexity: O(n * m)")