import numpy as np
import matplotlib.pyplot as plt

# Generate 100 random numbers (Normal Distribution)
data = np.random.randn(100)

# Create Histogram with 20 bins
plt.hist(data, bins=20)

# Add Title
plt.title("Histogram")

# Label X-axis
plt.xlabel("Values")

# Label Y-axis
plt.ylabel("Frequency")

# Add Grid
plt.grid(True)

# Display Graph
plt.show()
