import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Create Customized Line Plot
plt.plot(x, y, color="red", linestyle="--", marker="o")

# Add Title
plt.title("Simple Line Plot")

# Label X-axis
plt.xlabel("Numbers")

# Label Y-axis
plt.ylabel("Doubles")

# Display Graph
plt.show()
