# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 21:01:08 2026

@author: hp
"""

import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Tourism Recommendation System",
    page_icon="🌍",
    layout="wide"
)

# Application title
st.title("🌍 Tourism Recommendation System")

st.write(
    "Discover popular tourist attractions "
    "and get personalized recommendations."
)

# Load dataset
DATA_PATH = r"C:\Users\hp\OneDrive\Desktop\Tourism\Final_Tourism_Dataset.csv"

df = pd.read_csv(DATA_PATH)

# Load trained models
classifier = joblib.load(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\visit_mode_classifier.pkl"
)

rating_model = joblib.load(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\rating_regressor.pkl"
)

# Load attraction profiles
attractions = pd.read_csv(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\attraction_profiles.csv"
)

st.success("Dataset and models loaded successfully!")

st.write("Dataset Shape:", df.shape)

# ==========================================
# VISITOR MODE PREDICTION
# ==========================================

st.header("👤 Predict Visitor Mode")

st.write("Enter visitor details to predict their visit mode.")

col1, col2 = st.columns(2)

with col1:
    continent = st.selectbox(
        "Select Continent",
        sorted(df["UserContinent"].dropna().unique())
    )

    country = st.selectbox(
        "Select Country",
        sorted(df["UserCountry"].dropna().unique())
    )

    region = st.selectbox(
        "Select Region",
        sorted(df["UserRegion"].dropna().unique())
    )

with col2:
    attraction_type = st.selectbox(
        "Preferred Attraction Type",
        sorted(df["AttractionType"].dropna().unique())
    )

    attraction_city = st.selectbox(
        "Preferred Attraction City",
        sorted(df["AttractionCity"].dropna().unique())
    )

    visit_year = st.selectbox(
        "Visit Year",
        sorted(df["VisitYear"].dropna().unique())
    )

    visit_month = st.selectbox(
        "Visit Month",
        list(range(1, 13))
    )

if st.button("Predict Visit Mode"):

    visitor_data = pd.DataFrame([{
        "VisitYear": visit_year,
        "VisitMonth": visit_month,
        "UserContinent": continent,
        "UserCountry": country,
        "UserRegion": region,
        "AttractionType": attraction_type,
        "AttractionCity": attraction_city
    }])

    prediction = classifier.predict(visitor_data)

    st.success(
        f"Predicted Visitor Mode: {prediction[0]}"
    )

# ==========================================
# PERSONALIZED ATTRACTION RECOMMENDATIONS
# ==========================================

st.header("🎯 Recommended Tourist Attractions")

st.write(
    "Explore attractions based on your selected "
    "attraction type and preferred city."
)

if st.button("Get Attraction Recommendations"):

    # First, find attractions matching both preferences
    recommended = attractions[
        (attractions["AttractionType"] == attraction_type) &
        (attractions["AttractionCity"] == attraction_city)
    ].copy()

    # If no exact city match, use the selected attraction type
    if recommended.empty:
        recommended = attractions[
            attractions["AttractionType"] == attraction_type
        ].copy()

        st.info(
            "No attractions found for both selections. "
            "Showing attractions from your preferred type."
        )

    # If still empty, show popular attractions
    if recommended.empty:
        recommended = attractions.copy()

        st.info(
            "Showing popular attractions from all categories."
        )

    # Rank by rating and popularity
    recommended = recommended.sort_values(
        by=["AverageRating", "TotalVisits"],
        ascending=False
    ).head(5)

    st.subheader("Top 5 Recommended Attractions")

    st.dataframe(
        recommended[
            [
                "Attraction",
                "AttractionType",
                "AttractionCity",
                "AverageRating",
                "TotalVisits"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.success("Your attraction recommendations are ready!")

# ==========================================
# TOURISM ANALYTICS DASHBOARD
# ==========================================

st.header("📊 Tourism Analytics Dashboard")

st.write("Explore tourism trends and visitor statistics.")

# Summary metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Visits", len(df))

with col2:
    st.metric("Unique Visitors", df["UserId"].nunique())

with col3:
    st.metric("Total Attractions", df["Attraction"].nunique())


# 1. Top 10 Attractions
st.subheader("🏆 Top 10 Popular Attractions")

top_attractions = (
    df["Attraction"]
    .value_counts()
    .head(10)
)

st.bar_chart(top_attractions)


# 2. Top 10 Visitor Regions
st.subheader("🌍 Top 10 Visitor Regions")

top_regions = (
    df["UserRegion"]
    .dropna()
    .value_counts()
    .head(10)
)

st.bar_chart(top_regions)


# 3. Visitor Segments
st.subheader("👥 Visitor Segments")

visitor_segments = df["VisitMode_y"].value_counts()

st.bar_chart(visitor_segments)


# 4. Rating Distribution
st.subheader("⭐ Tourist Rating Distribution")

rating_distribution = df["Rating"].value_counts().sort_index()

st.bar_chart(rating_distribution)

st.success("Tourism dashboard loaded successfully!")

