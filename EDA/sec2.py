import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Make plots look nicer
sns.set()

# Step 1: Generate 10 random 2D points
x = np.random.rand(10, 2)
print("Points:\n", x)

# Step 2: Scatter plot of the points
plt.figure(figsize=(6, 6))
plt.scatter(x[:, 0], x[:, 1], s=80, color="blue", label="Points")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Random 2D Points")
plt.legend()

# Step 3: Compute pairwise squared distances
dist_sq = np.sum((x[:, np.newaxis, :] - x[np.newaxis, :, :])**2, axis=-1)
print("\nPairwise squared distance matrix:\n", dist_sq)

# Step 4: Euclidean distances
dist = np.sqrt(dist_sq)
print("\nPairwise Euclidean distance matrix:\n", dist)

# Step 5: Connect each point to its nearest neighbor
for i in range(len(x)):
    # Find the nearest neighbor (ignore itself by setting 0 -> inf)
    d = dist[i].copy()
    d[i] = np.inf
    j = np.argmin(d)  # nearest neighbor index
    
    # Draw a line between point i and its nearest neighbor
    plt.plot([x[i, 0], x[j, 0]], [x[i, 1], x[j, 1]], "r--", alpha=0.6)

plt.show()
