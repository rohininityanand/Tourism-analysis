# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 20:50:18 2026

@author: hp
"""


import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
df = pd.read_csv(
    r"C:\Users\hp\OneDrive\Desktop\Tourism\Final_Tourism_Dataset.csv"
)

print("Dataset Shape:", df.shape)

# 2. Define target
target = "VisitMode_y"

# 3. Select features
# Do NOT include VisitMode_x or VisitModeId.
# They directly represent the target and would cause data leakage.

numeric_features = [
    "VisitYear",
    "VisitMonth"
]

categorical_features = [
    "UserContinent",
    "UserCountry",
    "UserRegion",
    "AttractionType",
    "AttractionCity"
]

features = numeric_features + categorical_features

X = df[features].copy()
y = df[target].copy()

# 4. Preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# 5. Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# 6. Create Random Forest classifier
classifier = RandomForestClassifier(
    n_estimators=50,
    max_depth=12,
    min_samples_leaf=5,
    max_features="sqrt",
    random_state=42,
    class_weight="balanced_subsample",
    n_jobs=-1
)

# 7. Create complete ML pipeline
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", classifier)
])

# 8. Train model
print("\nTraining classification model...")

model.fit(X_train, y_train)

# 9. Predict
y_pred = model.predict(X_test)

# 10. Evaluate model
print("\n========== CLASSIFICATION RESULTS ==========")

print("Accuracy:",
      round(accuracy_score(y_test, y_pred), 4))

print("Precision (Macro):",
      round(precision_score(
          y_test, y_pred, average="macro", zero_division=0
      ), 4))

print("Recall (Macro):",
      round(recall_score(
          y_test, y_pred, average="macro", zero_division=0
      ), 4))

print("F1 Score (Macro):",
      round(f1_score(
          y_test, y_pred, average="macro", zero_division=0
      ), 4))

print("\nDetailed Classification Report:")
print(classification_report(
    y_test,
    y_pred,
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# 11. Save trained model
joblib.dump(
    model,
    r"C:\Users\hp\OneDrive\Desktop\Tourism\visit_mode_classifier.pkl",
    compress=3
)
print("\nClassification model saved successfully!")

# ==========================================
# REGRESSION MODEL - RATING PREDICTION
# ==========================================

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

print("\nTraining Rating Regression Model...")

reg_numeric = ["VisitYear", "VisitMonth"]

reg_categorical = [
    "UserContinent",
    "UserCountry",
    "UserRegion",
    "AttractionType",
    "AttractionCity",
    "Attraction"
]

reg_features = reg_numeric + reg_categorical

X = df[reg_features].copy()
y = df["Rating"].copy()

reg_preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, reg_numeric),
    ("cat", categorical_transformer, reg_categorical)
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

regressor = RandomForestRegressor(
    n_estimators=50,
    max_depth=12,
    min_samples_leaf=5,
    random_state=42,
    n_jobs=-1
)

rating_model = Pipeline(steps=[
    ("preprocessor", reg_preprocessor),
    ("regressor", regressor)
])

rating_model.fit(X_train, y_train)

y_pred = rating_model.predict(X_test)

print("\n========== REGRESSION RESULTS ==========")
print("R2 Score:", round(r2_score(y_test, y_pred), 4))
print("MSE:", round(mean_squared_error(y_test, y_pred), 4))
print("MAE:", round(mean_absolute_error(y_test, y_pred), 4))

joblib.dump(
    rating_model,
    r"C:\Users\hp\OneDrive\Desktop\Tourism\rating_regressor.pkl",
    compress=3
)

print("\nRating regression model saved successfully!")
