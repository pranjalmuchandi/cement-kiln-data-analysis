from pathlib import Path
import pandas as pd

# 1. Map Cement-DCS-data variable codes (X1-X8, Y1-Y3) to engineering names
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

data_dir = Path("Dataset_2")
parts = [("part1", "1"), ("part2", "2")]

# 2. Inspect raw per-sensor DCS files across part1 and part2
print("--- Raw Sensor Files Inspection ---")
for part_name, suffix in parts:
    print(f"\n[{part_name}]")
    for code, label in var_names.items():
        csv_path = data_dir / part_name / f"{code}_{suffix}.csv"
        df = pd.read_csv(csv_path, usecols=["值", "时间戳", "质量"])
        non_good = (df["质量"] != "GOOD").sum()
        print(
            f"{code}_{suffix}.csv ({label:28s}) | rows={len(df):6d} | "
            f"{df['时间戳'].min()} -> {df['时间戳'].max()} | "
            f"min={df['值'].min():8.2f}, max={df['值'].max():8.2f} | non-GOOD={non_good}"
        )

# 3. Align irregular DCS streams onto a 1-minute grid (separately per part to avoid bridging downtime)
aligned_parts = []
for part_name, suffix in parts:
    series_list = []
    for code, label in var_names.items():
        df = pd.read_csv(data_dir / part_name / f"{code}_{suffix}.csv", usecols=["值", "时间戳"])
        df["Timestamp"] = pd.to_datetime(df["时间戳"])
        s = df.set_index("Timestamp")["值"].sort_index().resample("1min").mean()
        series_list.append(s.rename(label))
    part_df = pd.concat(series_list, axis=1, sort=True).ffill().dropna()
    part_df["Part"] = part_name
    aligned_parts.append(part_df)

merged = pd.concat(aligned_parts)
print(f"\nAligned 1-min dataset shape: {merged.shape}")
print(merged.drop(columns=["Part"]).describe().T[["min", "50%", "mean", "max"]].round(2))
