from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Variable mapping for Cement-DCS-data
var_names = {
    "x1": "Calciner_Outlet_Temp_C",
    "x2": "Kiln_Head_Pressure_Pa",
    "x3": "Raw_Feed_t_per_h",
    "x4": "Total_Oil_Flow_Kiln",
    "x5": "Kiln_Main_Motor_Speed_rpm",
    "x6": "Cooler_Speed",
    "x7": "ID_Fan_1_Speed_rpm",
    "x8": "ID_Fan_2_Speed_rpm",
    "y1": "Kiln_Current_A",
    "y2": "Calciner_Outlet_Pressure_Pa",
    "y3": "Cyclone1_Outlet_Temp_C",
}

# 2. Load and align part1 & part2 onto a 1-minute grid
data_dir = Path("Dataset_2")
aligned_parts = []
for part_name, suffix in [("part1", "1"), ("part2", "2")]:
    series_list = []
    for code, label in var_names.items():
        df = pd.read_csv(data_dir / part_name / f"{code}_{suffix}.csv", usecols=["值", "时间戳"])
        df["Timestamp"] = pd.to_datetime(df["时间戳"])
        s = df.set_index("Timestamp")["值"].sort_index().resample("1min").mean()
        series_list.append(s.rename(label))
    aligned_parts.append(pd.concat(series_list, axis=1, sort=True).ffill().dropna())

dcs = pd.concat(aligned_parts)

# 3. Plot 5 core DCS kiln variables across the full December 2023 timeline
plot_vars = [
    ("Raw_Feed_t_per_h", "Raw Feed (t/h)"),
    ("Calciner_Outlet_Temp_C", "Calciner Temp (°C)"),
    ("Kiln_Main_Motor_Speed_rpm", "Kiln Speed (rpm)"),
    ("Kiln_Current_A", "Kiln Current (A)"),
    ("Calciner_Outlet_Pressure_Pa", "Calciner Pressure (Pa)"),
]

fig, axes = plt.subplots(len(plot_vars), 1, figsize=(13, 10), sharex=True)
for ax, (col, ylabel) in zip(axes, plot_vars):
    ax.plot(dcs.index, dcs[col], linewidth=0.7)
    ax.set_ylabel(ylabel, fontsize=9)
    ax.grid(True, alpha=0.3)

axes[0].set_title("Dataset 2 (Cement-DCS-data): 1-Min Aligned Process Trends")
axes[-1].set_xlabel("Timestamp")
fig.tight_layout()
plt.show()
