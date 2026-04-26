import numpy as np
# Using least squares to solve an underdetermined system in the L2 norm
A = np.array([[1, 1, 1], [1, -1, 2], [2, 0, 3]])
b = np.array([3, 2, 5])
x, residuals, rank, s = np.linalg.lstsq(A, b, rcond=None)
print("Particular solution (minimum norm):", x)
