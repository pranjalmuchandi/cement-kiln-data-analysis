
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned kiln data
df = pd.read_csv(
    "Dataset_3/kiln_shift_log_cleaned.csv"
)

# Select one kiln
df = df[df["kiln_id"] == "KILN_1"]

# Remove missing values from selected parameters
data = df[["feed_tph", "bz_temp_c"]].dropna()

# Create scatter plot
plt.figure(figsize=(8, 5))

plt.scatter(
    data["feed_tph"],
    data["bz_temp_c"],
    alpha=0.5
)

plt.xlabel("Feed Rate (tonnes/hour)")
plt.ylabel("Burning Zone Temperature (°C)")

plt.title("Feed Rate vs Burning Zone Temperature")

plt.grid(True)
plt.tight_layout()
plt.show()