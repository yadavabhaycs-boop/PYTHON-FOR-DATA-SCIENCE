import pandas as pd

# Create dataset
data = {
    "Marks": [85, 78, 92, 88, 76]
}

df = pd.DataFrame(data)

# Statistical Information
print(df.describe()) 