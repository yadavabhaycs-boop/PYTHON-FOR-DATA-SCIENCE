import matplotlib.pyplot as plt

# Data
categories = ["Data Structures", "Scala for DS", "Operating System", "Python for DS"]
scores = [65, 70, 74, 60]

# Create Bar Chart
plt.bar(categories, scores)

# Add Title
plt.title("Student Scores")

# Label X-axis
plt.xlabel("Subjects")

# Label Y-axis
plt.ylabel("Scores")

# Display Graph
plt.show()
