'''without numpy
-> calc the sum of sq and sqrt
-> divide the ans with all 
-> sum and sq'''


import math

def calc_mag(vector):
    total = 0

    for v in vector:
        total += v**2

    return math.sqrt(total)


def unit_vector(vector):
    mag = calc_mag(vector)

    if mag == 0:
        raise ValueError("Zero vector has no unit vector")

    res = [x / mag for x in vector]

    length = math.sqrt(sum(x**2 for x in res))

    return res, length


vector = [3, 4]

print("Magnitude:", calc_mag(vector))

unit, length = unit_vector(vector)

print("Unit Vector:", unit)
print("Length of Unit Vector:", length)


'''with numpy'''
import numpy as np
z = np.array([3,4],dtype = float)
magnitude = np.linalg.norm(z,ord=2)
unit = z / magnitude
print(unit)
print(np.linalg.norm(unit))