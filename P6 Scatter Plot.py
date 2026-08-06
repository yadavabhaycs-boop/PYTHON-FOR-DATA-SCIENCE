import matplotlib.pyplot as plt

# Data
x = [5, 7, 8, 7, 6, 9, 5]
y = [99, 86, 87, 88, 100, 86, 103]

# Create Scatter Plot
plt.scatter(x, y, color="green", s=100)

# Add Title
plt.title("Scatter Plot")

# Label X-axis
plt.xlabel("X Values")

# Label Y-axis
plt.ylabel("Y Values")

# Display Graph
plt.show()
