
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv(
    "Dataset_3/kiln_shift_log_cleaned.csv"
)

# Select one kiln
df = df[df["kiln_id"] == "KILN_1"]

# Select numerical variables
numeric_data = df.select_dtypes(
    include="number"
)

# Calculate correlation
correlation = numeric_data.corr()

# Display heatmap
plt.figure(figsize=(12, 8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Kiln Parameter Correlation Heatmap")

plt.tight_layout()
plt.show()