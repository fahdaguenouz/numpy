import numpy as np

# 1. Set the seed
np.random.seed(888)

# 2. One-dimensional array (100 values) with a normal distribution
normal_array = np.random.randn(100)

# 3. 8x8 array with random integers from 1 to 10 (inclusive)
random_matrix = np.random.randint(1, 11, (8, 8))

# 4. 4x2x5 array with random integers from 1 to 17 (inclusive)
random_3d = np.random.randint(1, 18, (4, 2, 5))

print("Question 2:")
print(normal_array)

print("\nQuestion 3:")
print(random_matrix)

print("\nQuestion 4:")
print(random_3d)