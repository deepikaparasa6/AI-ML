''' without numpy'''
import math
def l1_norm(vector):
    if len(vector) == 0:
        raise ValueError("values must be positive")
    total = 0
    for v in vector:
        total += abs(v)
    return total

def l2_norm(vector):
    if len(vector) == 0:
        raise ValueError("values must be positive")
    total = 0
    for v in vector:
        total += v ** 2
    return math.sqrt(total)

def l3_norm(vector):
    if len(vector) == 0:
         raise ValueError("values must be positive")
    large = 0 
    for v in vector:
        large = max(large,abs(v))
    return large
vector = [3,-4]
print(l1_norm(vector))
print(l2_norm(vector))
print(l3_norm(vector))