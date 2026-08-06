import matplotlib.pyplot as plt

# Data
categories = ["Data Structures", "Scala for DS", "Operating System", "Python for DS"]
scores = [65, 70, 74, 60]

# Create Horizontal Bar Chart
plt.barh(categories, scores)

# Add Title
plt.title("Student Scores")

# Label X-axis
plt.xlabel("Scores")

# Label Y-axis
plt.ylabel("Subjects")

# Display Graph
plt.show()
