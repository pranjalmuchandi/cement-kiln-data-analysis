from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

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

# 3. Univariate Z-score anomalies (|z| > 3 on any variable)
z_scores = (dcs - dcs.mean()) / dcs.std(ddof=0).replace(0, 1)
z_anomaly = (z_scores.abs() > 3).any(axis=1)

# 4. Multivariate Isolation Forest anomalies (unusual combinations across all 11 tags)
scaled = StandardScaler().fit_transform(dcs)
iso = IsolationForest(contamination=0.02, random_state=42)
iso_anomaly = iso.fit_predict(scaled) == -1

print(f"Aligned 1-min rows: {len(dcs)}")
print(f"Z-score anomalies (|z| > 3): {z_anomaly.sum()} ({z_anomaly.mean():.1%})")
print(f"Isolation Forest anomalies (2%): {iso_anomaly.sum()} ({iso_anomaly.mean():.1%})")
print("\nMost frequent sensors exceeding |z| > 3:")
print((z_scores.abs() > 3).sum().sort_values(ascending=False).head(5))

# 5. Plot Kiln Current and Calciner Outlet Pressure with Isolation Forest anomalies highlighted
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(13, 7), sharex=True)

for ax, col in [(ax1, "Kiln_Current_A"), (ax2, "Calciner_Outlet_Pressure_Pa")]:
    ax.plot(dcs.index, dcs[col], color="steelblue", linewidth=0.7, label=col)
    ax.scatter(dcs.index[iso_anomaly], dcs.loc[iso_anomaly, col], color="red", s=14, zorder=5, label="Anomaly")
    ax.set_ylabel(col, fontsize=9)
    ax.legend(loc="best", fontsize=8.5)
    ax.grid(True, alpha=0.3)

ax1.set_title("Dataset 2 (Cement-DCS-data): Detected Process Anomalies")
ax2.set_xlabel("Timestamp")
fig.tight_layout()
plt.show()
