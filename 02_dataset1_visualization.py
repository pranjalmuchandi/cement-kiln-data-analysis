
import pandas as pd
import matplotlib.pyplot as plt

# Load English dataset
df = pd.read_csv(
    "Dataset_1/Cement_Kiln_English.csv"
)

# Parameters we want to study
parameters = [
    "Kiln_Outlet_Temperature_C",
    "Kiln_Outlet_Negative_Pressure_Pa",
    "Average_Kiln_Current_A",
    "Calciner_Coal_Feed_kg_h",
    "Feeding_Rate_t_h"
]

# Check whether selected parameters exist
for parameter in parameters:

    if parameter not in df.columns:
        print("Column not found:", parameter)
        continue

    # Create a separate graph
    plt.figure(figsize=(12, 5))

    plt.plot(
        df.index,
        df[parameter],
        label=parameter
    )

    plt.title(parameter + " Over Observations")
    plt.xlabel("Observation Number")
    plt.ylabel(parameter)

    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
