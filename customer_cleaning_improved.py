# ==============================
# Customer Personality Analysis
# Data Cleaning & Preprocessing
# ==============================

import pandas as pd
import numpy as np
import os
import sys

def main():
    # 1️⃣ Load Dataset (Kaggle file uses tab separator)
    try:
        if not os.path.exists("marketing_campaign.csv"):
            raise FileNotFoundError("marketing_campaign.csv not found. Please ensure the file exists.")
        
        df = pd.read_csv("marketing_campaign.csv", sep="\t")
        print(f"✓ Dataset loaded successfully")
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        sys.exit(1)

    # 2️⃣ Basic Inspection
    print("\n--- INITIAL DATA INSPECTION ---")
    print(f"Shape: {df.shape}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nFirst few rows:\n{df.head()}")
    print(f"\nDataset Info:")
    df.info()

    # 3️⃣ Clean Column Names
    print("\n--- CLEANING COLUMN NAMES ---")
    original_cols = df.columns.tolist()
    df.columns = (
        df.columns
          .str.lower()
          .str.strip()
          .str.replace(" ", "_")
    )
    print(f"✓ Columns normalized")
    print(f"  Original: {original_cols[:5]}...")
    print(f"  Cleaned: {df.columns.tolist()[:5]}...")

    # 4️⃣ Remove Duplicates
    print("\n--- REMOVING DUPLICATES ---")
    initial_rows = len(df)
    dup_count = df.duplicated().sum()
    print(f"Duplicates found: {dup_count}")
    df = df.drop_duplicates()
    print(f"✓ Rows after deduplication: {len(df)} (removed {initial_rows - len(df)})")

    # 5️⃣ Handle Missing Values
    print("\n--- HANDLING MISSING VALUES ---")
    print(f"Missing values before handling:\n{df.isnull().sum()}")
    
    # Fill missing income with median (only if column exists)
    if "income" in df.columns:
        income_before = df["income"].isnull().sum()
        median_income = df["income"].median()
        df["income"] = df["income"].fillna(median_income)
        print(f"✓ Income: filled {income_before} missing values with median ({median_income:.2f})")
    
    # Fill other numeric columns with 0 if needed
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        missing = df[col].isnull().sum()
        if missing > 0:
            df[col].fillna(0, inplace=True)
            print(f"✓ {col}: filled {missing} missing values with 0")

    # 6️⃣ Convert Date Column
    print("\n--- CONVERTING DATE COLUMNS ---")
    if "dt_customer" in df.columns:
        df["dt_customer"] = pd.to_datetime(df["dt_customer"], errors="coerce")
        invalid_dates = df["dt_customer"].isnull().sum()
        if invalid_dates > 0:
            print(f"⚠ Warning: {invalid_dates} invalid dates found and converted to NaT")
        print(f"✓ dt_customer converted to datetime")

    # Create customer tenure feature
    if "dt_customer" in df.columns:
        today = pd.Timestamp.today()
        df["customer_days"] = (today - df["dt_customer"]).dt.days
        print(f"✓ customer_days feature created (from {df['customer_days'].min()} to {df['customer_days'].max()} days)")

    # 7️⃣ Standardize Categorical Text
    print("\n--- STANDARDIZING CATEGORICAL COLUMNS ---")
    cat_cols = ["education", "marital_status"]
    for col in cat_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.title().str.strip()
            print(f"✓ {col} standardized - unique values: {df[col].nunique()}")

    # Optional regrouping for marital_status
    if "marital_status" in df.columns:
        print("\n--- REGROUPING MARITAL STATUS ---")
        mapping = {
            "Married": "Partnered",
            "Together": "Partnered",
            "Single": "Single",
            "Divorced": "Single",
            "Widow": "Single",
            "Alone": "Single",
            "Absurd": "Other",
            "Yo": "Other"
        }
        df["marital_status"] = df["marital_status"].replace(mapping)
        print(f"✓ Marital status regrouped")
        print(f"  Unique categories: {df['marital_status'].unique().tolist()}")

    # 8️⃣ Fix Numeric Data Types
    print("\n--- CONVERTING NUMERIC COLUMNS ---")
    num_convert_cols = ["income", "year_birth"]
    for col in num_convert_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            invalid = df[col].isnull().sum()
            if invalid > 0:
                print(f"⚠ {col}: {invalid} values could not be converted to numeric")
            else:
                print(f"✓ {col} converted to numeric")

    # 9️⃣ Feature Engineering — Total Spend
    print("\n--- FEATURE ENGINEERING ---")
    spend_cols = [
        "mntwines","mntfruits","mntmeatproducts",
        "mntfishproducts","mntsweetproducts","mntgoldprods"
    ]
    
    existing_spend_cols = [c for c in spend_cols if c in df.columns]
    if existing_spend_cols:
        df["total_spend"] = df[existing_spend_cols].sum(axis=1)
        print(f"✓ total_spend created from: {existing_spend_cols}")
        print(f"  Range: ${df['total_spend'].min():.2f} - ${df['total_spend'].max():.2f}")
    else:
        print("⚠ Warning: No spending columns found")

    # 🔟 Outlier Treatment — Income (IQR)
    print("\n--- OUTLIER TREATMENT (INCOME) ---")
    if "income" in df.columns:
        initial_rows = len(df)
        q1 = df["income"].quantile(0.25)
        q3 = df["income"].quantile(0.75)
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        df = df[(df["income"] >= lower) & (df["income"] <= upper)]
        outliers_removed = initial_rows - len(df)
        print(f"✓ Income outliers removed: {outliers_removed} rows")
        print(f"  IQR bounds: ${lower:.2f} - ${upper:.2f}")

    # 1️⃣1️⃣ Logical Range Fix — Age
    print("\n--- AGE VALIDATION ---")
    if "year_birth" in df.columns:
        initial_rows = len(df)
        current_year = pd.Timestamp.today().year
        df["age"] = current_year - df["year_birth"]
        
        # Remove invalid ages
        df = df[(df["age"] >= 18) & (df["age"] <= 100)]
        invalid_ages = initial_rows - len(df)
        
        print(f"✓ Age calculated from year_birth")
        print(f"  Invalid ages removed: {invalid_ages} rows")
        print(f"  Age range: {df['age'].min()} - {df['age'].max()} years")

    # 1️⃣2️⃣ Final Quality Check
    print("\n--- FINAL QUALITY CHECK ---")
    print(f"Final Shape: {df.shape}")
    print(f"\nNull Values After Cleaning:\n{df.isnull().sum()}")
    print(f"\nFinal Data Types:\n{df.dtypes}")
    print(f"\nBasic Statistics:\n{df.describe()}")

    # 1️⃣3️⃣ Export Clean Dataset
    try:
        output_file = "clean_customer_personality.csv"
        df.to_csv(output_file, index=False)
        print(f"\n✅ CLEANING COMPLETE")
        print(f"   Output file: {output_file}")
        print(f"   Rows: {len(df)} | Columns: {len(df.columns)}")
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
