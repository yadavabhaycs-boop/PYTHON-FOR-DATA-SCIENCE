import pandas as pd

# Create a dictionary
data = {
    "RollNo": [101, 102, 103, 104],
    "Name": ["Amit", "Rahul", "Priya", "Neha"],
    "Marks": [85, 78, 92, 88]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display DataFrame
print(df) 