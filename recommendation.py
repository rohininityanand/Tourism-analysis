# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 20:59:36 2026

@author: hp
"""


import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\Final_Tourism_Dataset.csv"
)

print("Dataset Shape:", df.shape)

# Create attraction profiles
attractions = df.groupby("Attraction").agg(
    AttractionType=("AttractionType", "first"),
    AttractionCity=("AttractionCity", "first"),
    AttractionAddress=("AttractionAddress", "first"),
    AverageRating=("Rating", "mean"),
    TotalVisits=("TransactionId", "count")
).reset_index()

# Prepare attraction descriptions
attractions["Description"] = (
    attractions["AttractionType"].fillna("").astype(str) + " " +
    attractions["AttractionCity"].fillna("").astype(str) + " " +
    attractions["Attraction"].fillna("").astype(str) + " " +
    attractions["AttractionAddress"].fillna("").astype(str)
)

# Convert descriptions into numerical features
vectorizer = TfidfVectorizer(stop_words="english")

attraction_vectors = vectorizer.fit_transform(
    attractions["Description"]
)

# Recommendation function
def recommend_attractions(preferred_type, preferred_city, top_n=5):

    search_text = str(preferred_type) + " " + str(preferred_city)

    search_vector = vectorizer.transform([search_text])

    similarity = cosine_similarity(
        search_vector, attraction_vectors
    ).flatten()

    results = attractions.copy()

    results["Similarity"] = similarity

    # Combine similarity, rating and popularity
    results["PopularityScore"] = (
        results["TotalVisits"] / results["TotalVisits"].max()
    )

    results["FinalScore"] = (
        0.6 * results["Similarity"] +
        0.3 * (results["AverageRating"] / 5) +
        0.1 * results["PopularityScore"]
    )

    results = results.sort_values(
        "FinalScore", ascending=False
    )

    return results[
        [
            "Attraction",
            "AttractionType",
            "AttractionCity",
            "AverageRating",
            "TotalVisits"
        ]
    ].head(top_n)


# Test the recommendation system
print("\n========== SAMPLE RECOMMENDATIONS ==========")

recommendations = recommend_attractions(
    preferred_type="Nature & Wildlife Areas",
    preferred_city="Bali",
    top_n=5
)

print(recommendations.to_string(index=False))

# Save attraction profiles
attractions.to_csv(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\attraction_profiles.csv",
    index=False
)

print("\nAttraction profiles saved successfully!")
