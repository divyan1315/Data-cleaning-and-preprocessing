# ==============================
# Customer Personality Analysis
# Data Cleaning & Preprocessing
# ==============================
# Extensions → search "Julia" → Disable

import pandas as pd
import numpy as np

# 1️⃣ Load Dataset (Kaggle file uses tab separator)
df = pd.read_csv("marketing_campaign.csv", sep="\t")

# 2️⃣ Basic Inspection
print("Shape:", df.shape)
print(df.info())
print(df.head())

# 3️⃣ Clean Column Names
df.columns = (
    df.columns
      .str.lower()
      .str.strip()
      .str.replace(" ", "_")
)

# 4️⃣ Remove Duplicates
dup_count = df.duplicated().sum()
print("Duplicates:", dup_count)
df = df.drop_duplicates()

# 5️⃣ Handle Missing Values
print("Missing values:\n", df.isnull().sum())

# Fill missing income with median
if "income" in df.columns:
    df["income"] = df["income"].fillna(df["income"].median())

# 6️⃣ Convert Date Column
if "dt_customer" in df.columns:
    df["dt_customer"] = pd.to_datetime(df["dt_customer"], errors="coerce")

# Create customer tenure feature
today = pd.Timestamp.today()
df["customer_days"] = (today - df["dt_customer"]).dt.days

# 7️⃣ Standardize Categorical Text
cat_cols = ["education", "marital_status"]
for col in cat_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.title().str.strip()

# Optional regrouping
df["marital_status"] = df["marital_status"].replace({
    "Married": "Partnered",
    "Together": "Partnered",
    "Single": "Single",
    "Divorced": "Single",
    "Widow": "Single",
    "Alone": "Single",
    "Absurd": "Other",
    "Yo": "Other"
})

# 8️⃣ Fix Numeric Data Types
num_convert_cols = ["income", "year_birth"]
for col in num_convert_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# 9️⃣ Feature Engineering — Total Spend
spend_cols = [
    "mntwines","mntfruits","mntmeatproducts",
    "mntfishproducts","mntsweetproducts","mntgoldprods"
]

existing_spend_cols = [c for c in spend_cols if c in df.columns]
df["total_spend"] = df[existing_spend_cols].sum(axis=1)

# 🔟 Outlier Treatment — Income (IQR)
if "income" in df.columns:
    q1 = df["income"].quantile(0.25)
    q3 = df["income"].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    df = df[(df["income"] >= lower) & (df["income"] <= upper)]

# 1️⃣1️⃣ Logical Range Fix — Age
current_year = pd.Timestamp.today().year
df["age"] = current_year - df["year_birth"]
df = df[(df["age"] >= 18) & (df["age"] <= 100)]

# 1️⃣2️⃣ Final Quality Check
print("\nFinal Shape:", df.shape)
print("\nNulls After Cleaning:\n", df.isnull().sum())
print("\nData Types:\n", df.dtypes)

# 1️⃣3️⃣ Export Clean Dataset
df.to_csv("clean_customer_personality.csv", index=False)

print("\n✅ Cleaning complete — file saved as clean_customer_personality.csv")
