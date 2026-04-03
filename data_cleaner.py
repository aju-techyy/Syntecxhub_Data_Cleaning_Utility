import pandas as pd
import numpy as np
import os
from io import StringIO

# ─── 1. Generate a dirty dataset ───────────────────────────────────────────────
# This simulates a real messy CSV you might receive from a client or colleague.
# The dirt is intentional: missing values, wrong types, duplicates, bad column names.

raw_csv = """Order ID,customer name,  Product  ,sale_Amount,order date,  Region
1001,Alice,Laptop,1200.00,2024-01-15,North
1002,Bob,Phone,850.50,2024-02-20,South
1003,Carol,Tablet,,2024-03-05,East
1004,Dave,Laptop,1200.00,2024-01-15,North
1001,Alice,Laptop,1200.00,2024-01-15,North
1005,,Monitor,430.00,15-04-2024,West
1006,Frank,Keyboard,95.00,2024-05-10,
1007,Grace,Phone,850.50,not-a-date,South
1008,Heidi,Mouse,forty,2024-06-18,North
1009,Ivan,Tablet,620.00,2024-07-22,East
1010,Judy,Laptop,1350.00,2024-08-30,West
1011,Karl,Monitor,,2024-09-14,North
1012,Leo,Keyboard,95.00,2024-10-01,South
1004,Dave,Laptop,1200.00,2024-01-15,North
1013,Mia,Phone,780.00,2024-11-11,East
1014,Nina,Tablet,620.00,2024-12-05,West
"""

# ─── 2. Load into DataFrame ─────────────────────────────────────────────────────

df = pd.read_csv(StringIO(raw_csv))

print("=== RAW DATA ===")
print(df)
print()
print("Shape:", df.shape)
print()
print("Dtypes:\n", df.dtypes)
print()

# ─── 3. Set up cleaning log and output folder ───────────────────────────────────

log = []
os.makedirs("output", exist_ok=True)

original_shape = df.shape

# ─── 4. Standardize column names ────────────────────────────────────────────────
# Strip whitespace, lowercase, replace spaces with underscores

old_columns = df.columns.tolist()
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
new_columns = df.columns.tolist()

renamed = {o: n for o, n in zip(old_columns, new_columns) if o != n}
if renamed:
    log.append(f"Renamed columns: {renamed}")

print("=== AFTER COLUMN STANDARDIZATION ===")
print("Columns:", df.columns.tolist())
print()

# ─── 5. Remove duplicates ────────────────────────────────────────────────────────

before = len(df)
df = df.drop_duplicates()
after = len(df)
dupes_removed = before - after
log.append(f"Duplicate rows removed: {dupes_removed}")

print(f"Duplicates removed: {dupes_removed} (rows: {before} → {after})")
print()

# ─── 6. Fix incorrect dtypes ────────────────────────────────────────────────────

# sale_amount: coerce non-numeric values (like "forty") to NaN
df["sale_amount"] = pd.to_numeric(df["sale_amount"], errors="coerce")
log.append("sale_amount: non-numeric values coerced to NaN using pd.to_numeric")

# order_date: parse dates, coerce unparseable strings (like "not-a-date") to NaT
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce", dayfirst=False)
log.append("order_date: parsed to datetime, unparseable values coerced to NaT")

print("=== AFTER DTYPE FIXES ===")
print(df.dtypes)
print()

# ─── 7. Detect and handle missing values ────────────────────────────────────────

print("=== MISSING VALUES BEFORE HANDLING ===")
print(df.isnull().sum())
print()

# customer_name: only 1 missing — fill with "Unknown"
missing_customer = df["customer_name"].isnull().sum()
df["customer_name"] = df["customer_name"].fillna("Unknown")
log.append(f"customer_name: {missing_customer} missing value(s) filled with 'Unknown'")

# region: only 1 missing — fill with "Unknown"
missing_region = df["region"].isnull().sum()
df["region"] = df["region"].fillna("Unknown")
log.append(f"region: {missing_region} missing value(s) filled with 'Unknown'")

# sale_amount: impute with column median (robust to outliers)
missing_sale = df["sale_amount"].isnull().sum()
median_sale = df["sale_amount"].median()
df["sale_amount"] = df["sale_amount"].fillna(median_sale)
log.append(
    f"sale_amount: {missing_sale} missing value(s) imputed with median ({median_sale:.2f})"
)

# order_date: 1 row has NaT after coercion — drop it (date is unrecoverable)
missing_date = df["order_date"].isnull().sum()
df = df.dropna(subset=["order_date"])
log.append(
    f"order_date: {missing_date} row(s) with unparseable dates dropped"
)

print("=== MISSING VALUES AFTER HANDLING ===")
print(df.isnull().sum())
print()

# ─── 8. Final clean dataset ─────────────────────────────────────────────────────

df = df.reset_index(drop=True)
final_shape = df.shape

print("=== CLEANED DATA ===")
print(df.to_string())
print()
print("Shape:", final_shape)
print()
print("Dtypes:\n", df.dtypes)
print()

# ─── 9. Save cleaned dataset ─────────────────────────────────────────────────────

df.to_csv("output/cleaned_dataset.csv", index=False)
df.to_excel("output/cleaned_dataset.xlsx", index=False)

print("Saved: output/cleaned_dataset.csv")
print("Saved: output/cleaned_dataset.xlsx")
print()

# ─── 10. Write cleaning log ──────────────────────────────────────────────────────

log_lines = [
    "DATA CLEANING LOG",
    "=================",
    f"Original shape : {original_shape[0]} rows x {original_shape[1]} columns",
    f"Final shape    : {final_shape[0]} rows x {final_shape[1]} columns",
    f"Rows removed   : {original_shape[0] - final_shape[0]}",
    "",
    "Steps performed:",
]
for i, entry in enumerate(log, 1):
    log_lines.append(f"  {i}. {entry}")

log_text = "\n".join(log_lines)

with open("output/cleaning_log.txt", "w") as f:
    f.write(log_text)

print("=== CLEANING LOG ===")
print(log_text)