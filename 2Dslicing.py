import numpy as np
# Create a 2D array
arr = np.ndarray([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# Indexing
print("Element at row 1, col 2:", arr[1, 2])
# Slicing
print("First row:", arr[0, :]) 
print("First column:", arr[:, 0])
print("Subarray:", arr[1:3, 1:3])
# Basic operations
print("Sum of all elements:", arr.sum()) 
print("Sum of each column:", arr.sum(axis=0)) 
print("Sum of each row:", arr.sum(axis=1))