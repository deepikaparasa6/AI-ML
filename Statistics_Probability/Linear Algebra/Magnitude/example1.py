'''  For z = (-5, 0, 2), calculate all three norms.'''
import numpy as np
z = np.array([-5,0,2],dtype = int)
l1 = np.linalg.norm(z,ord = 1)
print(l1)
l2 = np.linalg.norm(z,ord = 2)
print(l2)
l3 = np.linalg.norm(z,ord = np.inf)
print(l3)
