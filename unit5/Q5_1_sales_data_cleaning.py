# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Furniture", "Chair", 2, 2500],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 4, 900],
    [1004, "2026-01-05", "West", "Stationery", "Notebook", 10, 60],
    [1005, "2026-01-06", "North", "Furniture", "Table", 1, 5500],
    [1006, "2026-01-07", "South", "Electronics", "Monitor", 2, 8000],
    [1007, "2026-01-08", "East", "Stationery", "Pen", 20, 15],
    [1008, "2026-01-09", "West", "Electronics", "Webcam", 2, 1500],
    [1009, "2026-01-10", "North", "Stationery", "File", 8, 40],
    [1010, "2026-01-11", "South", "Furniture", "Desk", 1, 7000],
    [1011, "2026-01-12", "East", "Electronics", "Speaker", 3, 1200],
    [1012, "2026-01-13", "West", "Stationery", "Marker", 6, 35],
    [1013, "2026-01-14", "North", "Electronics", "USB Drive", 5, 450],
    [1014, "2026-01-15", "South", "Stationery", "Folder", 7, 25],
    [1015, "2026-01-16", "East", "Furniture", "Shelf", 2, 3200],
    [1016, "2026-01-17", "West", "Electronics", "Mouse", 3, 500],  # intentional duplicate of row 1
    [1016, "2026-01-17", "West", "Electronics", "Mouse", 3, 500],  # second copy
]

columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

# Add intentional missing values.
df.loc[2, "Units_Sold"] = np.nan
df.loc[5, "Unit_Price"] = np.nan
df.loc[8, "Region"] = np.nan

print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nMissing values before cleaning:\n", df.isna().sum())

# Remove exact duplicate rows, then impute numeric columns with median and text with mode.
df = df.drop_duplicates().copy()
for column in ["Units_Sold", "Unit_Price"]:
    df[column] = df[column].fillna(df[column].median())
for column in ["Region"]:
    df[column] = df[column].fillna(df[column].mode()[0])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))

print("\nRows selected using loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\nFirst five rows using iloc:")
print(df.iloc[:5])

print("\n--- REGION SUMMARY ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- CATEGORY SUMMARY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")
