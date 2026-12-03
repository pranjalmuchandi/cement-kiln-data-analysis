
import pandas as pd

# ==========================================
# LOAD DATASET 3
# ==========================================

# File 1: Raw kiln sensor data
kiln = pd.read_csv(
    "Dataset_3/kiln_shift_log.csv"
)

# File 2: Laboratory quality data
lab = pd.read_csv(
    "Dataset_3/xrf_lab_results.csv"
)

# File 3: Prepared modelling data
modelling = pd.read_csv(
    "Dataset_3/kiln_modelling.csv"
)

# ==========================================
# INSPECT EACH DATASET
# ==========================================

datasets = {
    "RAW KILN DATA": kiln,
    "LABORATORY DATA": lab,
    "MODELLING DATA": modelling
}

for name, df in datasets.items():

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    # Number of rows and columns
    print("\nDataset shape:")
    print(df.shape)

    # Column names
    print("\nParameter names:")
    print(df.columns.tolist())

    # First five records
    print("\nFirst five records:")
    print(df.head())

    # Data types
    print("\nData types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Statistical summary
    print("\nStatistical summary:")
    print(df.describe())

print("\nDATASET 3 INSPECTION COMPLETED!")
