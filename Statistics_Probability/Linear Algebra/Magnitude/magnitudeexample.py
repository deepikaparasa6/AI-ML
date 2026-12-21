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


''' with numpy'''
import numpy as np
v = np.array([3, -4], dtype=float)
l1 = np.linalg.norm(v, ord=1)
l2 = np.linalg.norm(v, ord=2) # default for a 1-D vector
linf = np.linalg.norm(v, ord=np.inf)
print(l1) # 7.0
print(l2) # 5.0
print(linf) # 4.