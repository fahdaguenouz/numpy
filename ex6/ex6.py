import numpy as np

# Question 1
array1 = np.arange(1, 51)

# Question 2
array2 = np.arange(51, 101)

# Question 3
combined = np.concatenate((array1, array2))

# Question 4
matrix = combined.reshape(10, 10)

print("Array 1:")
print(array1)

print("\nArray 2:")
print(array2)

print("\nConcatenated:")
print(combined)

print("\nReshaped:")
print(matrix)