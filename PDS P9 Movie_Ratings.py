import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("movie_ratings.csv")

# 1. Display Complete Dataset
print("COMPLETE DATASET:")
print(df)

# First 5 records
print("\nFIRST 5 RECORDS:")
print(df.head())

# Last 5 records
print("\nLAST 5 RECORDS:")
print(df.tail())

# Number of rows and columns
print("\nSHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Dataset information
print("\nDATASET INFORMATION:")
df.info()

# Statistical information
print("\nSTATISTICAL INFORMATION:")
print(df.describe())


# 2. Basic Analysis
print("\nNUMBER OF MOVIES:")
print(len(df))

print("\nAVERAGE RATING:")
print(df["Rating"].mean())

print("\nAVERAGE VOTES:")
print(df["Votes"].mean())


# 3. Selecting and Filtering
print("\nMOVIE AND RATING:")
print(df[["Movie", "Rating"]])

print("\nMOVIES WITH RATING > 8:")
print(df[df["Rating"] > 8])

print("\nMOVIES WITH VOTES > 150000:")
print(df[df["Votes"] > 150000])

print("\nHINDI MOVIES:")
print(df[df["Language"] == "Hindi"])

print("\nSCI-FI MOVIES:")
print(df[df["Genre"] == "Sci-Fi"])


# 4. Sorting
print("\nRATING IN ASCENDING ORDER:")
print(df.sort_values("Rating"))

print("\nRATING IN DESCENDING ORDER:")
print(df.sort_values("Rating", ascending=False))

print("\nVOTES IN DESCENDING ORDER:")
print(df.sort_values("Votes", ascending=False))

print("\nTOP 5 MOVIES:")
print(df.sort_values("Rating", ascending=False).head(5))

print("\nBOTTOM 3 MOVIES:")
print(df.sort_values("Rating").head(3))


# 5. Statistical Analysis
print("\nAVERAGE RATING:", df["Rating"].mean())
print("MAXIMUM RATING:", df["Rating"].max())
print("MINIMUM RATING:", df["Rating"].min())
print("MEDIAN RATING:", df["Rating"].median())
print("STANDARD DEVIATION:", df["Rating"].std())
print("AVERAGE VOTES:", df["Votes"].mean())
print("NUMBER OF MOVIES:", df["Movie"].count())

print("MOVIES WITH RATING ABOVE 8:",
      (df["Rating"] > 8).sum())


# 6. Grouping and Aggregation
print("\nNUMBER OF MOVIES BY GENRE:")
print(df.groupby("Genre")["Movie"].count())

print("\nAVERAGE RATING BY GENRE:")
print(df.groupby("Genre")["Rating"].mean())

print("\nMAXIMUM RATING BY GENRE:")
print(df.groupby("Genre")["Rating"].max())

print("\nAVERAGE VOTES BY GENRE:")
print(df.groupby("Genre")["Votes"].mean())


# 7. Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(df["Movie"], df["Rating"])
plt.xlabel("Movie")
plt.ylabel("Rating")
plt.title("Movie Ratings")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 8. Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Movie"], df["Rating"], marker="o")
plt.xlabel("Movie")
plt.ylabel("Rating")
plt.title("Movie Ratings - Line Chart")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 9. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Rating"], bins=5)
plt.xlabel("Rating")
plt.ylabel("Number of Movies")
plt.title("Distribution of Movie Ratings")
plt.show()


# 10. Pie Chart
genre_count = df["Genre"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(
    genre_count,
    labels=genre_count.index,
    autopct="%1.1f%%"
)
plt.title("Movies by Genre")
plt.show()
