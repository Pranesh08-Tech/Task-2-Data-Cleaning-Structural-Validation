"""
VirtualWorks Internship - Task 2
Data Cleaning & Structural Validation
NOTE: This project uses a synthetic practice dataset because no official
VirtualWorks dataset was supplied. Replace raw_customer_data.csv with the
official dataset if your coordinator later provides one.
"""
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).parent
raw_path = DATA_DIR / "raw_customer_data.csv"
clean_path = DATA_DIR / "cleaned_customer_data.csv"

df = pd.read_csv(raw_path)
print("RAW SHAPE:", df.shape)
print("RAW MISSING VALUES:\n", df.isna().sum())
print("EXACT DUPLICATE ROWS:", int(df.duplicated().sum()))

# 1. Remove exact duplicate records
df = df.drop_duplicates().copy()

# 2. Standardize text fields
for col in ["customer_id", "customer_name", "email", "city", "plan", "status"]:
    df[col] = df[col].astype("string").str.strip()

df["customer_name"] = df["customer_name"].str.title()
df["email"] = df["email"].str.lower()
df["city"] = df["city"].str.title()
df["plan"] = df["plan"].str.title()
df["status"] = df["status"].str.title()

# 3. Convert data types and normalize dates
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["monthly_spend"] = pd.to_numeric(df["monthly_spend"], errors="coerce")
df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce", dayfirst=True, format="mixed")

# 4. Handle missing numeric values with medians
for col in ["age", "monthly_spend"]:
    df[col] = df[col].fillna(df[col].median())

# 5. Structural validation
assert df["customer_id"].notna().all(), "Customer ID contains missing values"
assert df["customer_id"].is_unique, "Customer IDs are not unique"
assert df["email"].str.contains("@", na=False).all(), "Invalid email found"
assert df["age"].between(18, 100).all(), "Age outside expected range"
assert (df["monthly_spend"] >= 0).all(), "Negative monthly spend found"
assert df["signup_date"].notna().all(), "Invalid or missing signup date"
assert set(df["status"].dropna().unique()).issubset({"Active", "Inactive"})
assert set(df["plan"].dropna().unique()).issubset({"Basic", "Standard", "Premium"})

df.to_csv(clean_path, index=False, date_format="%Y-%m-%d")

print("\nCLEANED SHAPE:", df.shape)
print("CLEANED MISSING VALUES:\n", df.isna().sum())
print("VALIDATION: PASSED")
print("Saved:", clean_path)
