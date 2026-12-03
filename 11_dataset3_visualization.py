
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv(
    "Dataset_3/kiln_shift_log_cleaned.csv"
)

# Convert timestamp into date-time format
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Select one kiln for analysis
# This avoids mixing two kiln lines.
kiln_id = "KILN_1"

kiln = df[df["kiln_id"] == kiln_id].copy()

# Sort readings by time
kiln = kiln.sort_values("timestamp")

# Parameters we want to study
parameters = [
    "bz_temp_c",
    "feed_tph",
    "af_rate_pct",
    "o2_pct",
    "co_ppm",
    "sec_kwh_per_t"
]

# Create one graph for each parameter
for parameter in parameters:

    if parameter not in kiln.columns:
        print("Parameter not available:", parameter)
        continue

    plt.figure(figsize=(12, 5))

    # Plot the parameter against actual timestamp
    plt.plot(
        kiln["timestamp"],
        kiln[parameter]
    )

    plt.title(f"{parameter} - {kiln_id}")
    plt.xlabel("Time")
    plt.ylabel(parameter)

    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()