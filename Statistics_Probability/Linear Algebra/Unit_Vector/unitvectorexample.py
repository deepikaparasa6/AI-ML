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
    return [x/mag for x in vector]

vector = [3,4]
print("Magnitude:", calc_mag(vector))
print("Unit Vector:", unit_vector(vector))
