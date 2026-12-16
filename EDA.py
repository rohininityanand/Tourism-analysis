# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 20:28:30 2026

@author: hp
"""

import pandas as pd

eda_data = pd.read_csv(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\Final_Tourism_Dataset.csv"
)

print("\n========== EDA DATASET OVERVIEW ==========")

print("Shape:", eda_data.shape)

print("\nColumns:")
print(eda_data.columns.tolist())

print("\nData Types:")
print(eda_data.dtypes)

print("\nMissing Values:")
print(eda_data.isnull().sum())

print("\nDuplicate Rows:")
print(eda_data.duplicated().sum())

print("\nStatistical Summary:")
print(eda_data.describe(include="all").T)  
print("\n========== MISSING RECORD INSPECTION ==========")

missing_records = eda_data[
    eda_data["CityId"].isnull()
]

print("Records with missing CityId:")
print(missing_records[[
    "UserId",
    "VisitYear",
    "VisitMonth",
    "CityId",
    "UserCity",
    "UserCountry",
    "UserRegion"
]])

print("\nRecords with missing UserRegion:")
print(
    eda_data[eda_data["UserRegion"].isnull()][[
        "UserId",
        "CountryId",
        "UserCountry",
        "UserRegion"
    ]].head(15)
) 
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Year-wise tourist visits
year_visits = eda_data["VisitYear"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
year_visits.plot(kind="bar")
plt.title("Year-wise Tourism Visits")
plt.xlabel("Year")
plt.ylabel("Number of Visits")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\Year_Wise_Visits.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


# 2. Most popular attractions
top_attractions = eda_data["Attraction"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_attractions.plot(kind="barh")
plt.title("Top 10 Most Visited Attractions")
plt.xlabel("Number of Visits")
plt.ylabel("Attraction")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# 3. Visit mode distribution
visit_modes = eda_data["VisitMode_y"].value_counts()

plt.figure(figsize=(8, 5))
visit_modes.plot(kind="pie", autopct="%1.1f%%")
plt.title("Tourist Visit Mode Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()


# 4. Visitor ratings
ratings = eda_data["Rating"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
ratings.plot(kind="bar")
plt.title("Tourist Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Ratings")
plt.tight_layout()
plt.show()


# 5. Attraction type distribution
top_types = eda_data["AttractionType"].value_counts()

plt.figure(figsize=(10, 5))
top_types.plot(kind="bar")
plt.title("Visits by Attraction Type")
plt.xlabel("Attraction Type")
plt.ylabel("Number of Visits")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("\n========== TOURISM ANALYSIS COMPLETED ==========") 
print("\n========== KEY TOURISM INSIGHTS ==========")

print("\n1. Year with highest visits:")
print(year_visits.idxmax(), "-", year_visits.max(), "visits")

print("\n2. Top 5 attractions:")
print(top_attractions.head(5))

print("\n3. Most popular visit mode:")
print(visit_modes.idxmax(), "-", visit_modes.max(), "visits")

print("\n4. Most common rating:")
print(ratings.idxmax(), "-", ratings.max(), "ratings")

print("\n5. Most popular attraction type:")
print(top_types.idxmax(), "-", top_types.max(), "visits")