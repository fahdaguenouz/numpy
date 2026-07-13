import numpy as np

# Create the dataset
generator = np.random.default_rng(123)

grades = np.round(
    generator.uniform(
        low=0.0,
        high=10.0,
        size=(10, 2)
    )
)

grades[[1, 2, 5, 7], [0, 0, 0, 0]] = np.nan

print("Original array:")
print(grades)

# Create third column:
# If first exam exists -> use it
# Otherwise -> use second exam

third_column = np.where(
    np.isnan(grades[:, 0]),
    grades[:, 1],
    grades[:, 0]
)

# Add the third column
grades = np.column_stack((grades, third_column))

print("\nFinal array:")
print(grades)