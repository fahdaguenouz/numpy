import numpy as np
from itertools import combinations

# Load predictions
forecast = np.loadtxt("data/model_forecasts.txt")

teams = np.arange(10)

# Generate every possible pair
pairs = np.array(list(combinations(teams, 2)))

best_score = np.inf
best_matches = None


def search(remaining, current):
    global best_score
    global best_matches

    if len(remaining) == 0:

        current = np.array(current)

        score = np.sum(
            forecast[current[:, 0], current[:, 1]] ** 2
        )

        if score < best_score:
            best_score = score
            best_matches = current

        return

    first = remaining[0]

    for second in remaining[1:]:

        new_remaining = remaining[
            (remaining != first) &
            (remaining != second)
        ]

        search(
            new_remaining,
            current + [(first, second)]
        )


search(teams, [])

print(best_matches.T)