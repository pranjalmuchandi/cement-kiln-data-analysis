
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(
    "Dataset_1/Cement_Kiln_English.csv"
)

# Select numerical parameters
numeric_data = df.select_dtypes(
    include="number"
)

# Calculate correlation
correlation = numeric_data.corr()

# Display heatmap
plt.figure(figsize=(15, 10))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Cement Kiln Parameter Correlation")
plt.tight_layout()
plt.show()

# Print correlation with free lime
target = "Free_Lime_Percent"

if target in correlation.columns:
    print("\nCORRELATION WITH FREE LIME")
    print(
        correlation[target].sort_values(
            ascending=False
        )
    )
