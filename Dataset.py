# -*- coding: utf-8 -*-
"""


@author: hp
"""


# TOURISM EXPERIENCE ANALYTICS
# STEP 1: DATASET LOADING

import pandas as pd
import os
import zipfile

# Dataset ZIP file location
zip_path = r"C:\Users\hp\Downloads\drive-download-20261213T112743Z-1-001.zip"

# Create a folder to extract datasets
extract_path = r"C:\Tourism_Experience_Analytics\Dataset"

os.makedirs(extract_path, exist_ok=True)

# Extract ZIP file
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_path)

print("Datasets extracted successfully!")

# Read all Excel files
continent = pd.read_excel(os.path.join(extract_path, "Continent.xlsx"))
region = pd.read_excel(os.path.join(extract_path, "Region.xlsx"))
country = pd.read_excel(os.path.join(extract_path, "Country.xlsx"))
type_data = pd.read_excel(os.path.join(extract_path, "Type.xlsx"))
item = pd.read_excel(os.path.join(extract_path, "Item.xlsx"))
city = pd.read_excel(os.path.join(extract_path, "City.xlsx"))
mode = pd.read_excel(os.path.join(extract_path, "Mode.xlsx"))
user = pd.read_excel(os.path.join(extract_path, "User.xlsx"))
transaction = pd.read_excel(os.path.join(extract_path, "Transaction.xlsx"))

print("\nAll 9 datasets loaded successfully!")


# STEP 2: CHECK DATASET INFORMATION

datasets = {
    "Continent": continent,
    "Region": region,
    "Country": country,
    "Type": type_data,
    "Item": item,
    "City": city,
    "Mode": mode,
    "User": user,
    "Transaction": transaction
}

for name, df in datasets.items():

    print("\n------------------------------")
    print("DATASET:", name)
    print("------------------------------")

    print("Number of Rows and Columns:", df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Records:")
    print(df.head())

# STEP 2: DATA QUALITY CHECK

print("\n========== DATA QUALITY REPORT ==========")

for name, df in datasets.items():

    print("\nDataset Name:", name)
    print("Number of Rows:", df.shape[0])
    print("Number of Columns:", df.shape[1])

    # Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Check duplicate records
    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    # Check placeholder values
    print("\nPlaceholder '-' Values:")
    for column in df.columns:
        count = (df[column].astype(str).str.strip() == '-').sum()

        if count > 0:
            print(column, ":", count)

print("\n========== QUALITY CHECK COMPLETED ==========")

# ==========================================
# STEP 3: DATA CLEANING AND PREPROCESSING
# ==========================================

# Create clean copies of original datasets

continent_clean = continent.copy()
region_clean = region.copy()
country_clean = country.copy()
type_clean = type_data.copy()
item_clean = item.copy()
city_clean = city.copy()
mode_clean = mode.copy()
user_clean = user.copy()
transaction_clean = transaction.copy()

# Combine clean datasets into dictionary

clean_datasets = {
    "Continent": continent_clean,
    "Region": region_clean,
    "Country": country_clean,
    "Type": type_clean,
    "Item": item_clean,
    "City": city_clean,
    "Mode": mode_clean,
    "User": user_clean,
    "Transaction": transaction_clean
}

# Replace placeholder '-' with missing values

for name, df in clean_datasets.items():

    for column in df.select_dtypes(include=["object","str"]).columns:
        df[column] = df[column].replace("-", pd.NA)

    print("\nDataset:", name)
    print("Missing values after cleaning:")
    print(df.isnull().sum())

print("\nDATA CLEANING COMPLETED!")

# ==========================================
# STEP 4: MERGING ALL DATASETS
# ==========================================

# Merge Transaction with User
merged_data = pd.merge(
    transaction_clean,
    user_clean,
    on="UserId",
    how="left"
)

# Merge Attraction details
merged_data = pd.merge(
    merged_data,
    item_clean,
    on="AttractionId",
    how="left"
)

# Merge Visit Mode
merged_data = pd.merge(
    merged_data,
    mode_clean,
    left_on="VisitMode",
    right_on="VisitModeId",
    how="left"
)

# Merge Attraction Type
merged_data = pd.merge(
    merged_data,
    type_clean,
    on="AttractionTypeId",
    how="left"
)

# Merge User City
user_city = city_clean.rename(columns={
    "CityId": "UserCityId",
    "CityName": "UserCity",
    "CountryId": "UserCountryId"
})

merged_data = pd.merge(
    merged_data,
    user_city,
    left_on="CityId",
    right_on="UserCityId",
    how="left"
)

# Merge Country
country_user = country_clean.rename(columns={
    "CountryId": "UserCountryId",
    "Country": "UserCountry",
    "RegionId": "UserRegionId"
})

merged_data = pd.merge(
    merged_data,
    country_user,
    on="UserCountryId",
    how="left"
)


# Merge User Region
region_user = region_clean.rename(columns={
    "RegionId": "UserRegionId",
    "Region": "UserRegion",
    "ContinentId": "RegionContinentId"
})

merged_data = pd.merge(
    merged_data,
    region_user,
    on="UserRegionId",
    how="left"
)

# Merge User Continent
continent_user = continent_clean.rename(columns={
    "ContinentId": "UserContinentId",
    "Continent": "UserContinent"
})

merged_data = pd.merge(
    merged_data,
    continent_user,
    left_on="ContinentId",
    right_on="UserContinentId",
    how="left"
)

print("\nRegion and Continent merged successfully!")


print("\n========== DEBUGGING ==========")

print("merged_data columns:")
for col in merged_data.columns:
    print(repr(col))

print("\ncontinent_user columns:")
for col in continent_user.columns:
    print(repr(col))

print("\n================================")


# Merge Attraction City
attraction_city = city_clean.rename(columns={
    "CityId": "AttractionCityId",
    "CityName": "AttractionCity",
    "CountryId": "AttractionCountryId"
})

merged_data = pd.merge(
    merged_data,
    attraction_city,
    on="AttractionCityId",
    how="left"
)

# Display merged dataset

print("\nMERGED DATASET CREATED SUCCESSFULLY!")
# Check merged dataset columns
print("\n========== MERGED DATA COLUMNS ==========")
print(merged_data.columns.tolist())
print("Rows and Columns:", merged_data.shape)

print("\nColumn Names:")
print(merged_data.columns.tolist())

print("\nFirst 5 Records:")
print(merged_data.head())

print("\nMissing Values:")
print(merged_data.isnull().sum())

# ==========================================
# STEP 5: INVESTIGATE MISSING USER DETAILS
# ==========================================

print("\n========== MISSING USER DETAILS ==========")

missing_users = merged_data[
    merged_data["UserCity"].isnull() |
    merged_data["UserRegion"].isnull()
]

print("Number of affected transactions:",
      len(missing_users))

print("\nUser geographical details:")

print(
    missing_users[
        [
            "UserId",
            "CityId",
            "UserCityId",
            "UserCity",
            "UserCountryId",
            "UserCountry",
            "UserRegionId",
            "UserRegion",
            "ContinentId",
            "UserContinent"
        ]
    ].drop_duplicates().to_string(index=False)
)

print("\n========== INVESTIGATION COMPLETED ==========")
# ==========================================
# STEP 6: VERIFY GEOGRAPHICAL PLACEHOLDERS
# ==========================================

print("\n========== REGION ID 0 CHECK ==========")

print("Transactions with Region ID 0:",
      (merged_data["UserRegionId"] == 0).sum())

print("\n========== MISSING CITY ID CHECK ==========")

print("Transactions with missing City ID:",
      merged_data["CityId"].isnull().sum())

print("\n========== REGION ID 0 DETAILS ==========")

print(
    merged_data.loc[
        merged_data["UserRegionId"] == 0,
        ["UserId", "UserCity", "UserCountry", "UserRegionId"]
    ].drop_duplicates().to_string(index=False)
)
# ==========================================
# STEP 7: CHECK GEOGRAPHICAL ID CONSISTENCY
# ==========================================

print("\n========== GEOGRAPHICAL ID VALIDATION ==========")

# Check User Region ID against Country Region ID
print("\nUser Region ID vs Country Region ID:")

print(
    (merged_data["RegionId"] != merged_data["UserRegionId"])
    .sum()
)

# Check User Continent ID against Region Continent ID
print("\nUser Continent ID vs Region Continent ID:")

print(
    (merged_data["ContinentId"] != merged_data["RegionContinentId"])
    .sum()
)

print("\n========== VALIDATION COMPLETED ==========")
# ==========================================
# STEP 8: INVESTIGATE GEOGRAPHICAL MISMATCHES
# ==========================================

print("\n========== REGION MISMATCH DETAILS ==========")

region_mismatch = merged_data[
    merged_data["RegionId"] != merged_data["UserRegionId"]
]

print("Total Region mismatches:", len(region_mismatch))

print(
    region_mismatch[
        [
            "UserId",
            "CountryId",
            "RegionId",
            "UserCountry",
            "UserRegionId",
            "UserRegion"
        ]
    ].drop_duplicates().head(20).to_string(index=False)
)


print("\n========== CONTINENT MISMATCH DETAILS ==========")

continent_mismatch = merged_data[
    merged_data["ContinentId"] != merged_data["RegionContinentId"]
]

print("Total Continent mismatches:", len(continent_mismatch))

print(
    continent_mismatch[
        [
            "UserId",
            "ContinentId",
            "RegionId",
            "RegionContinentId",
            "UserContinent"
        ]
    ].drop_duplicates().head(20).to_string(index=False)
)

print("\n========== MISMATCH INVESTIGATION COMPLETED ==========")

# ==========================================
# STEP 9: CHECK ORIGINAL USER AND COUNTRY DATA
# ==========================================

print("\n========== ORIGINAL DATA COMPARISON ==========")

# Select one mismatched user
sample_user_id = 70456

# Get original User table record
user_record = user_clean[
    user_clean["UserId"] == sample_user_id
]

print("\nOriginal User Dataset:")
print(user_record.to_string(index=False))

# Get Country ID from the User record
sample_country_id = user_record["CountryId"].iloc[0]

# Get original Country table record
country_record = country_clean[
    country_clean["CountryId"] == sample_country_id
]

print("\nOriginal Country Dataset:")
print(country_record.to_string(index=False))

print("\n========== CHECK COMPLETED ==========")

# ==========================================
# STEP 10: CHECK USER AND COUNTRY MERGE
# ==========================================

print("\n========== USER COUNTRY MERGE CHECK ==========")

print("\nOriginal User record:")
print(
    user_clean.loc[
        user_clean["UserId"] == 70456
    ].to_string(index=False)
)

print("\nCountry record for CountryId 163:")
print(
    country_clean.loc[
        country_clean["CountryId"] == 163
    ].to_string(index=False)
)

print("\nMerged record:")
print(
    merged_data.loc[
        merged_data["UserId"] == 70456,
        ["UserId", "CountryId", "RegionId",
         "UserCountry", "UserRegionId", "UserRegion"]
    ].head(5).to_string(index=False)
)

print("\n========== CHECK COMPLETED ==========")

# ==========================================
# STEP 11: CHECK CITY AND COUNTRY MAPPING
# ==========================================

print("\n========== CITY ID 4341 CHECK ==========")

print("\nOriginal City Dataset:")
print(
    city_clean.loc[
        city_clean["CityId"] == 4341
    ].to_string(index=False)
)

print("\nOriginal User Dataset:")
print(
    user_clean.loc[
        user_clean["UserId"] == 70456
    ].to_string(index=False)
)

print("\n========== CHECK COMPLETED ==========")

# ==========================================
# STEP 12: VALIDATE USER AND CITY COUNTRY IDs
# ==========================================

print("\n========== USER VS CITY COUNTRY VALIDATION ==========")

country_mismatch = merged_data[
    merged_data["CountryId"] != merged_data["UserCountryId"]
]

print(
    "Total country mismatches:",
    len(country_mismatch)
)

print("\nFirst 20 mismatched records:")

print(
    country_mismatch[
        [
            "UserId",
            "CityId",
            "CountryId",
            "UserCountryId",
            "UserCountry"
        ]
    ].drop_duplicates().head(20).to_string(index=False)
)

print("\n========== VALIDATION COMPLETED ==========")
print("\n========== COUNTRY ID VERIFICATION ==========")

print(country_clean[
    country_clean["CountryId"].isin([109, 163])
])

print("\n========== CITY ID VERIFICATION ==========")

print(city_clean[
    city_clean["CityId"] == 4341
])

print("\n========== USER ID VERIFICATION ==========")

print(user_clean[
    user_clean["UserId"] == 70456
])
print("\n========== GUILDFORD CITY CHECK ==========")

print(
    city_clean[
        city_clean["CityName"].str.contains(
            "Guildford",
            case=False,
            na=False
        )
    ]
)

print("\n========== COUNTRY 109 CITY CHECK ==========")

print(
    city_clean[
        city_clean["CountryId"] == 109
    ][["CityId", "CityName", "CountryId"]].head(20)
)
print("\n========== DUPLICATE CITY NAME VALIDATION ==========")

print(
    city_clean[
        (city_clean["CityName"] == "Guildford") &
        (city_clean["CountryId"] == 163)
    ]
)

print("\n========== USER COUNTRY VS CITY COUNTRY ==========")

city_check = city_clean[
    ["CityId", "CityName", "CountryId"]
].rename(columns={
    "CountryId": "CityCountryId"
})

check = user_clean.merge(
    city_check,
    on="CityId",
    how="left"
)

print(check[check["UserId"] == 70456][[
    "UserId",
    "CountryId",
    "CityId",
    "CityName",
    "CityCountryId"
]])
print("\n========== MERGED DATA COLUMNS ==========")

for col in merged_data.columns:
    print(repr(col))  
print("\n========== USER 70456 CITY VALIDATION ==========")

city_check = city_clean[
    ["CityId", "CityName", "CountryId"]
].rename(columns={
    "CountryId": "CityCountryId"
})

check = user_clean.merge(
    city_check,
    on="CityId",
    how="left"
)

print(
    check[check["UserId"] == 70456][[
        "UserId",
        "CountryId",
        "CityId",
        "CityName",
        "CityCountryId"
    ]]
)
print("\n========== TOTAL COUNTRY MISMATCHES ==========")

all_city_check = user_clean.merge(
    city_check,
    on="CityId",
    how="left"
)

mismatches = all_city_check[
    all_city_check["CountryId"] != all_city_check["CityCountryId"]
]

print("Total mismatches:", len(mismatches))

print("\nFirst 10 mismatches:")
print(mismatches[[
    "UserId",
    "CountryId",
    "CityId",
    "CityName",
    "CityCountryId"
]].head(10))
# Export final merged dataset

output_path = r"C:\Users\hp\OneDrive\Desktop\Tourism\Final_Tourism_Dataset.csv"

merged_data.to_csv(output_path, index=False)

print("\n================================")
print("FINAL DATASET EXPORTED SUCCESSFULLY")
print("File location:", output_path)
print("Total rows:", merged_data.shape[0])
print("Total columns:", merged_data.shape[1])
print("================================") 
