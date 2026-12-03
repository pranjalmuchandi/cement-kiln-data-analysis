
import pandas as pd

# Load Dataset 1
df = pd.read_csv(
    "Dataset_1/CementCalcinationProcessData.csv",
    encoding="gbk"
)

# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display number of rows and columns
print("\nDATASET DIMENSIONS")
print(df.shape)

# Display parameter names
print("\nALL PARAMETERS")
for column in df.columns:
    print(column)

# Display data types
print("\nDATA TYPES")
print(df.dtypes)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Save the column names for reference
print("\nINSPECTION COMPLETED")
