
import pandas as pd

# Load original dataset
df = pd.read_csv(
    "Dataset_1/CementCalcinationProcessData.csv",
    encoding="gbk"
)

# Display original column names
print("Original columns:")
print(df.columns.tolist())

# Convert Chinese column names into English
column_mapping = {
    "尾排风机变频电流反馈": "Tail_Fan_Current_A",
    "铝氧率平均值": "Aluminum_Oxygen_Ratio",
    "窑头排风机工频电流": "Kiln_Head_Fan_Current_A",
    "吨熟料标煤耗": "Coal_Consumption_kgce_t",
    "C4B出口温度": "C4B_Outlet_Temperature_C",
    "窑电流平均值": "Average_Kiln_Current_A",
    "喂料量反馈": "Feeding_Rate_t_h",
    "窑尾温度平均值": "Kiln_Outlet_Temperature_C",
    "C2A出口压力": "C2A_Outlet_Pressure_Pa",
    "高温风机入口气体温度": "High_Temp_Fan_Inlet_Temp_C",
    "高温风机入口气体压力": "High_Temp_Fan_Inlet_Pressure_Pa",
    "分解炉煤反馈": "Calciner_Coal_Feed_kg_h",
    "二次风温平均值": "Secondary_Air_Temperature_C",
    "窑尾负压": "Kiln_Outlet_Negative_Pressure_Pa",
    "三次风温": "Tertiary_Air_Temperature_C",
    "窑喂料提升机电流": "Kiln_Feeding_Hoist_Current_A",
    "窑系统单位电耗": "Kiln_Unit_Power_Consumption_kWh_t",
    "C4A出口温度": "C4A_Outlet_Temperature_C",
    "C2A出口温度": "C2A_Outlet_Temperature_C",
    "f_CaO": "Free_Lime_Percent"
}

# Rename matching columns
df.rename(columns=column_mapping, inplace=True)

# Save the converted file
df.to_csv(
    "Dataset_1/Cement_Kiln_English.csv",
    index=False
)

print("\nConverted columns:")
print(df.columns.tolist())

print("\nEnglish CSV file created successfully!")