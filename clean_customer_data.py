import pandas as pd
import numpy as np

print("=== Customer Personality Analysis — Cleaning Started ===")

# 1. Load dataset (Kaggle file uses tab separator)
df = pd.read_csv("marketing_campaign.csv", sep="\t")

# 2. Basic info
print("\nOriginal Shape:", df.shape)

# 3. Clean column names
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

# 4. Remove duplicates
dups = df.duplicated().sum()
df = df.drop_duplicates()
print("Duplicates removed:", dups)

# 5. Handle missing income
missing_income = df["income"].isna().sum()
df["income"] = df["income"].fillna(df["income"].median())
print("Missing income filled:", missing_income)

# 6. Convert date
df["dt_customer"] = pd.to_datetime(df["dt_customer"], errors="coerce")

# 7. Feature engineering — customer tenure
today = pd.Timestamp.today()
df["customer_days"] = (today - df["dt_customer"]).dt.days

# 8. Standardize categories
df["education"] = df["education"].str.title().str.strip()
df["marital_status"] = df["marital_status"].str.title().str.strip()

# 9. Income outlier removal (IQR)
q1, q3 = df["income"].quantile([0.25, 0.75])
iqr = q3 - q1
lower, upper = q1 - 1.5*iqr, q3 + 1.5*iqr
before = df.shape[0]
df = df[(df["income"] >= lower) & (df["income"] <= upper)]
print("Outliers removed:", before - df.shape[0])

# 10. Create total spend feature
spend_cols = [
    "mntwines","mntfruits","mntmeatproducts",
    "mntfishproducts","mntsweetproducts","mntgoldprods"
]
df["total_spend"] = df[spend_cols].sum(axis=1)

# 11. Final checks
print("\nFinal Shape:", df.shape)
print("Nulls remaining:\n", df.isnull().sum())

# 12. Save cleaned dataset
df.to_csv("clean_customer_personality.csv", index=False)

# 13. Save learning summary file
with open("project_learnings.txt", "w") as f:
    f.write("""Key Learnings:
- Real-world datasets contain missing and inconsistent values
- Median is safer than mean for skewed income data
- Column standardization improves usability
- IQR method is effective for outlier control
- Feature engineering increases analysis value
- Data cleaning is mandatory before modeling
""")

print("\n✅ Clean file saved: clean_customer_personality.csv")
print("✅ Learnings file saved: project_learnings.txt")
print("=== Cleaning Completed Successfully ===")
