
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "Dataset_1/Cement_Kiln_English.csv"
)

# Choose kiln temperature
parameter = "Kiln_Outlet_Temperature_C"

if parameter not in df.columns:
    raise ValueError("Check the selected column name.")

# Calculate rolling average over 10 observations
df["Rolling_Mean"] = (
    df[parameter].rolling(window=10).mean()
)

# Calculate rolling standard deviation
df["Rolling_Std"] = (
    df[parameter].rolling(window=10).std()
)

# Plot original values and rolling mean
plt.figure(figsize=(12, 5))

plt.plot(
    df[parameter],
    label="Original Temperature"
)

plt.plot(
    df["Rolling_Mean"],
    label="Rolling Mean"
)

plt.title("Kiln Temperature - Rolling Mean")
plt.xlabel("Observation Number")
plt.ylabel("Temperature")

plt.legend()
plt.grid(True)
plt.show()

# Plot rolling standard deviation
plt.figure(figsize=(12, 5))

plt.plot(df["Rolling_Std"])

plt.title("Kiln Temperature - Rolling Standard Deviation")
plt.xlabel("Observation Number")
plt.ylabel("Rolling Standard Deviation")

plt.grid(True)
plt.show()
