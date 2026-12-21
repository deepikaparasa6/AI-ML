''' Given a = (2, -1, 2) and b = (1, 3, -2), calculate ||a - b||'''
import numpy as np
a = np.array([2,-1,2],dtype= float)
b = np.array([1,3,-2],dtype = float)
al1 = np.linalg.norm(a,ord = 1)
bl1 = np.linalg.norm(b,ord = 1)
print(al1 - bl1)