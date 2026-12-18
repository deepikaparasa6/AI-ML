'''  Explain how a grayscale image can be represented as a matrix, why an RGB image
requires three color channels, and how a collection of images can be represented using a higher-dimensional array
(tensor)'''

import numpy as np

# Grayscale image
image = np.array([
    [0, 50, 100],
    [120, 150, 180],
    [200, 230, 255]
])

print("Image:")
print(image)

print("Shape:", image.shape)
print("Dimensions:", image.ndim)