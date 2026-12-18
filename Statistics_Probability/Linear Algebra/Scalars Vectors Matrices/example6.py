''' Represent the dataset Employee A: experience 2, age 23, salary 25000; B: 4,
25, 40000; C: 6, 28, 60000. Identify samples, features, matrix shape and employee B's salary'''
import numpy as np

# Employee dataset: Experience, Age, Salary
employees = np.array([
    [2, 23, 25000],  # Employee A
    [4, 25, 40000],  # Employee B
    [6, 28, 60000]   # Employee C
])

# Print dataset
print("Employee Dataset:")
print(employees)

# Number of samples
print("Number of samples:", employees.shape[0])

# Number of features
print("Number of features:", employees.shape[1])

# Matrix shape
print("Matrix shape:", employees.shape)

# Employee B's salary
print("Employee B's salary:", employees[1][2])