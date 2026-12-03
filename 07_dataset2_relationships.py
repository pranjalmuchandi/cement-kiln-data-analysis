from pathlib import Path
import pandas as pd
import numpy as np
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

# 2. Align part1 & part2 onto a 1-minute grid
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

# 3. Filter to active kiln production (exclude low-feed/startup rows)
active = dcs[(dcs["Raw_Feed_t_per_h"] > 200) & (dcs["Kiln_Main_Motor_Speed_rpm"] > 1.5)]
print(f"Total 1-min rows: {len(dcs)} | Active production rows: {len(active)} ({len(active) / len(dcs):.1%})")

# 4. Compute 11x11 correlation matrix and print top 10 pairs
corr = active.corr()
upper = np.triu(np.ones(corr.shape, dtype=bool), k=1)
pairs = (
    corr.where(upper)
    .stack()
    .rename("Corr")
    .reset_index()
    .rename(columns={"level_0": "Param_1", "level_1": "Param_2"})
)
pairs["Abs_Corr"] = pairs["Corr"].abs()
print("\n--- Top 10 Active-Operation Correlations in Dataset 2 ---")
print(pairs.sort_values("Abs_Corr", ascending=False).head(10)[["Param_1", "Param_2", "Corr"]].round(3).to_string(index=False))

# 5. Plot correlation heatmap and 4 key scatter relationships
fig, ax = plt.subplots(figsize=(10, 8))
im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="Pearson r")
ax.set_xticks(range(len(corr.columns)))
ax.set_yticks(range(len(corr.columns)))
ax.set_xticklabels(corr.columns, rotation=45, ha="right", fontsize=8.5)
ax.set_yticklabels(corr.columns, fontsize=8.5)
ax.set_title("Dataset 2 (Cement-DCS-data) Active-Operation Correlation Matrix")
fig.tight_layout()

sample = active.sample(n=min(4000, len(active)), random_state=42)
key_pairs = [
    ("ID_Fan_1_Speed_rpm", "ID_Fan_2_Speed_rpm"),
    ("Raw_Feed_t_per_h", "ID_Fan_1_Speed_rpm"),
    ("Raw_Feed_t_per_h", "Calciner_Outlet_Pressure_Pa"),
    ("Kiln_Current_A", "Calciner_Outlet_Temp_C"),
]
fig2, axes = plt.subplots(2, 2, figsize=(11, 8))
for ax, (x_col, y_col) in zip(axes.flat, key_pairs):
    r = corr.loc[x_col, y_col]
    ax.scatter(sample[x_col], sample[y_col], s=6, alpha=0.35)
    ax.set_xlabel(x_col, fontsize=9)
    ax.set_ylabel(y_col, fontsize=9)
    ax.set_title(f"{x_col} vs {y_col} (r = {r:+.3f})", fontsize=9.5)
    ax.grid(True, alpha=0.3)

fig2.tight_layout()
plt.show()
