''' Create a matrix containing marks of four students in three subjects. Calculate the total
number of elements, number of rows and columns, first student's marks and third student's second-subject mark.'''

import numpy as np
marks = np.array([
    [50,50,50],
    [60,60,0],
    [60,20,30],
    [60,90,70]
])
print(marks.size)
print("Number of rows:", marks.shape[0])
print("Number of columns:", marks.shape[1])

# First student's marks
print("First student's marks:", marks[0])

# Third student's second-subject mark
print("Third student's second-subject mark:", marks[2][1])