
import pandas as pd
import numpy as np

# Load original raw kiln data
df = pd.read_csv("Dataset_3/kiln_shift_log.csv")

print("Original dataset size:", df.shape)

# ------------------------------------------------
# STEP 1: Remove duplicate records
# ------------------------------------------------

# Duplicate rows can incorrectly increase statistics
df = df.drop_duplicates()

# ------------------------------------------------
# STEP 2: Clean kiln identification
# ------------------------------------------------

# Example:
# " KILN_1 ", "kiln_1" and "KILN_1"
# should all become "KILN_1"

df["kiln_id"] = (
    df["kiln_id"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# ------------------------------------------------
# STEP 3: Convert timestamps
# ------------------------------------------------

# The file contains mixed timestamp formats.
# dayfirst=True helps interpret European-style dates.
df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

# ------------------------------------------------
# STEP 4: Convert alternative fuel percentage
# ------------------------------------------------

# Some values may be stored like "24.2%"
if "af_rate_pct" in df.columns:

    df["af_rate_pct"] = pd.to_numeric(
        df["af_rate_pct"]
        .astype("string")
        .str.replace("%", "", regex=False),
        errors="coerce"
    )

# ------------------------------------------------
# STEP 5: Replace sentinel values
# ------------------------------------------------

# -999 and -9999 indicate unavailable readings.
# They are not real sensor measurements.

df = df.replace([-999, -9999], np.nan)

# ------------------------------------------------
# STEP 6: Check physical values
# ------------------------------------------------

# A negative feed rate is not physically meaningful.
if "feed_tph" in df.columns:
    df.loc[df["feed_tph"] < 0, "feed_tph"] = np.nan

# An extremely high burning-zone temperature is invalid.
# This 2000 C upper bound is an illustrative screening
# rule for this exercise, not a plant-specific limit.
if "bz_temp_c" in df.columns:
    df.loc[df["bz_temp_c"] > 2000, "bz_temp_c"] = np.nan

# ------------------------------------------------
# STEP 7: Sort the data
# ------------------------------------------------

df = df.sort_values(
    ["kiln_id", "timestamp"]
).reset_index(drop=True)

# ------------------------------------------------
# STEP 8: Display cleaning results
# ------------------------------------------------

print("\nCleaned dataset size:", df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nCleaned kiln IDs:")
print(df["kiln_id"].value_counts())

# ------------------------------------------------
# STEP 9: Save cleaned data
# ------------------------------------------------

df.to_csv(
    "Dataset_3/kiln_shift_log_cleaned.csv",
    index=False
)

print("\nCleaned data saved successfully!")