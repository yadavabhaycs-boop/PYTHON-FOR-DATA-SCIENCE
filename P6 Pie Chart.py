import matplotlib.pyplot as plt

# Data
categories = ["Data Structures", "Scala for DS", "Operating System", "Python for DS"]
scores = [65, 70, 74, 60]

# Explode the "Python for DS" slice
explode = (0, 0, 0, 0.1)

# Create Pie Chart
plt.pie(scores,
        labels=categories,
        autopct="%1.1f%%",
        explode=explode)

# Add Title
plt.title("Student Scores")

# Display Graph
plt.show()
