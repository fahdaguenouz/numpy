import numpy as np

zeros = np.zeros(300)

print("Shape:", zeros.shape)
print(zeros)

zeros = zeros.reshape(3, 100)

print("\nShape:", zeros.shape)
print(zeros)