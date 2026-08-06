import matplotlib.pyplot as plt
import numpy as np

# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

categories = ["A", "B", "C", "D"]
values = [10, 20, 15, 25]

x_scatter = [5, 7, 8, 7, 6, 9, 5]
y_scatter = [99, 86, 87, 88, 100, 86, 103]

data = np.random.randn(100)

# Create 2x2 Subplots
plt.figure(figsize=(8, 6))

# Top-left: Line Plot
plt.subplot(2, 2, 1)
plt.plot(x, y)
plt.title("Line Plot")

# Top-right: Bar Chart
plt.subplot(2, 2, 2)
plt.bar(categories, values)
plt.title("Bar Chart")

# Bottom-left: Scatter Plot
plt.subplot(2, 2, 3)
plt.scatter(x_scatter, y_scatter)
plt.title("Scatter Plot")

# Bottom-right: Histogram
plt.subplot(2, 2, 4)
plt.hist(data, bins=20)
plt.title("Histogram")

# Adjust Layout
plt.tight_layout()

# Display All Plots
plt.show()
