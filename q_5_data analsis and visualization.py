import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("\n--------------------------------")
print("Student Name: Sonanzat Horam")
print("Data Analysis and Visualization")
print("--------------------------------")

# Create DataFrame
data = {
    "Name": ["Sonan", "Kan", "Vare", "Rub", "nigga"],
    "Marks": [85, 78, np.nan, 92, 88],
    "Attendance": [90, 85, 88, 95, 92]
}

df = pd.DataFrame(data)

# Data Cleaning
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Display Data
print("\nStudent Data:")
print(df)

# Statistical Analysis
print("\n----- Statistical Analysis -----")
print("Mean Marks      :", round(df["Marks"].mean(), 2))
print("Maximum Marks   :", df["Marks"].max())
print("Minimum Marks   :", df["Marks"].min())
print("Median Marks    :", df["Marks"].median())
print("Standard Dev.   :", round(df["Marks"].std(), 2))

# -------------------------------
# Bar Chart
# -------------------------------
plt.figure(figsize=(6, 4))
plt.bar(df["Name"], df["Marks"], color="skyblue", edgecolor="black")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.figtext(
    0.99, 0.01,
    "Prepared by: Sonanzat Horam",
    ha="right",
    fontsize=9
)
plt.tight_layout()
plt.show()

# -------------------------------
# Histogram
# -------------------------------
plt.figure(figsize=(6, 4))
plt.hist(df["Marks"], bins=5, color="orange", edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.figtext(
    0.99, 0.01,
    "Prepared by: Sonanzat Horam",
    ha="right",
    fontsize=9
)
plt.tight_layout()
plt.show()

# -------------------------------
# Scatter Plot
# -------------------------------
plt.figure(figsize=(6, 4))
plt.scatter(
    df["Attendance"],
    df["Marks"],
    color="red",
    s=100
)
plt.title("Attendance vs Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.figtext(
    0.99, 0.01,
    "Prepared by: Sonanzat Horam",
    ha="right",
    fontsize=9
)
plt.tight_layout()
plt.show()