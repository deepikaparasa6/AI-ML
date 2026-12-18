'''  Create `a = np.array(10)`, `b = np.array([10, 20, 30])` and `c = np.array([[10, 20,
30]])`. Determine their dimensions, shapes and sizes. Explain why their dimensions differ'''
import numpy as np
a = np.array(10)
b = np.array([10, 20, 30])
c = np.array([[10, 20,30]])
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(a.shape)
print(b.shape)
print(c.shape)
print(a.size)
print(b.size)
print(c.size)