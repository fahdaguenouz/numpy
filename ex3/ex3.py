import numpy as np

# Question 1
numbers = np.arange(1, 101)

print("Q1")
print(numbers)

# Question 2
odd_numbers = numbers[::2]

print("\nQ2")
print(odd_numbers)

# Question 3
even_reverse = numbers[::-2]

print("\nQ3")
print(even_reverse)

# Question 4
modified = numbers.copy()
modified[1::3] = 0

print("\nQ4")
print(modified)