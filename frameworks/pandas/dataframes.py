"""
Pandas DataFrames - Data Manipulation
Study notes on data analysis
"""

import pandas as pd
import numpy as np

# Creating DataFrames
data = {
    "name": ["Alice", "Bob", "Charlie", "Diana"],
    "age": [25, 30, 35, 28],
    "city": ["NYC", "LA", "NYC", "Chicago"],
    "salary": [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)

# From CSV
# df = pd.read_csv("data.csv")

# Basic exploration
print(df.head())           # First 5 rows
print(df.tail(2))          # Last 2 rows
print(df.shape)            # (rows, cols)
print(df.dtypes)           # Data types
print(df.describe())       # Statistics
print(df.info())           # Summary

# Selection
print(df["name"])          # Single column
print(df[["name", "age"]]) # Multiple columns
print(df.iloc[0])          # Row by index
print(df.loc[0, "name"])   # Specific cell

# Filtering
adults = df[df["age"] >= 30]
nyc_people = df[df["city"] == "NYC"]
high_earners = df[(df["salary"] > 55000) & (df["age"] < 35)]

# Adding columns
df["bonus"] = df["salary"] * 0.1
df["full_info"] = df["name"] + " - " + df["city"]

# Aggregations
print(df["salary"].mean())
print(df["salary"].sum())
print(df.groupby("city")["salary"].mean())

# Groupby
city_stats = df.groupby("city").agg({
    "salary": ["mean", "max", "count"],
    "age": "mean"
}).round(2)

# Sorting
df_sorted = df.sort_values("salary", ascending=False)
df_multi_sort = df.sort_values(["city", "salary"])

# Missing values
df["phone"] = [None, "123", None, "456"]
print(df.isna().sum())     # Count nulls
df_clean = df.dropna()     # Remove nulls
df_filled = df.fillna("Unknown")  # Fill nulls

# Apply functions
df["name_upper"] = df["name"].apply(str.upper)
df["salary_grade"] = df["salary"].apply(
    lambda x: "High" if x > 55000 else "Normal"
)

# Updated: 2024-12-17
