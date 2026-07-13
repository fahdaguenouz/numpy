import numpy as np

your_numpy_array = np.array(
    [
        42,
        3.14,
        "Hello",
        {"language": "Python"},
        [1, 2, 3],
        (4, 5),
        {6, 7},
        True,
    ],
    dtype=object,
)

print(type(your_numpy_array))

for i in your_numpy_array:
    print(type(i))