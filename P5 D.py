import pandas as pd

# Create Series
series = pd.Series([10, 25, 30, 15, 40, 18])

print("Original Series:")
print(series)

# Filter values greater than 20
filtered = series[series > 20]

print("\nFiltered Series:")
print(filtered)