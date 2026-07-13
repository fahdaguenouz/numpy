import numpy as np

# Load the dataset
wine = np.genfromtxt(
    "data/winequality-red.csv",
    delimiter=";",
    skip_header=1,
    dtype=np.float32
)

print("Dataset size (bytes):", wine.nbytes)

# Question 2
rows = wine[[1, 6, 11]]

print("\nRows 2,7,12:")
print(rows)

# Question 3
alcohol = wine[:, 10]

print("\nAlcohol > 20% ?")
print(np.any(alcohol > 20))

# Question 4
print("\nAverage alcohol:")
print(np.nanmean(alcohol))

# Question 5

ph = wine[:, 8]

print("\npH statistics")

print("Minimum :", np.min(ph))
print("25%      :", np.percentile(ph, 25))
print("50%      :", np.percentile(ph, 50))
print("75%      :", np.percentile(ph, 75))
print("Maximum  :", np.max(ph))
print("Mean     :", np.mean(ph))

# Question 6

sulphates = wine[:, 9]
quality = wine[:, 11]

percentile20 = np.percentile(sulphates, 20)

mask = sulphates <= percentile20

print("\nAverage quality of lowest sulphates:")
print(np.mean(quality[mask]))

# Question 7

best_mask = quality == np.max(quality)
worst_mask = quality == np.min(quality)

print("\nMean of best wines:")
print(np.mean(wine[best_mask], axis=0))

print("\nMean of worst wines:")
print(np.mean(wine[worst_mask], axis=0))