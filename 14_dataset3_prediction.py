
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Load the prepared modelling dataset
df = pd.read_csv(
    "Dataset_3/kiln_modelling.csv"
)

# Display all available columns
print("Available columns:")
print(df.columns.tolist())

# Find the free-lime target column
targets = [
    col for col in df.columns
    if "free_lime" in col.lower()
]

if not targets:
    raise ValueError(
        "Free lime target column not found. "
        "Check the printed column names."
    )

target = targets[0]

# Select useful input features.
# These names must exist in the modelling file.
possible_features = [
    "bz_temp_c",
    "feed_tph",
    "af_rate_pct",
    "o2_pct",
    "co_ppm",
    "sec_kwh_per_t"
]

features = [
    col for col in possible_features
    if col in df.columns
]

if len(features) == 0:
    raise ValueError(
        "No expected input features found. "
        "Inspect the column names."
    )

# Remove rows with missing input or target values
data = df[features + [target]].dropna().copy()

# Sort by timestamp when it is available
if "timestamp" in df.columns:
    data["timestamp"] = pd.to_datetime(
        df.loc[data.index, "timestamp"]
    )

    data = data.sort_values("timestamp")

# Separate inputs and target
X = data[features]
y = data[target]

# Split chronologically:
# First 80% for training, last 20% for testing.
split = int(len(data) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Create linear regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Predict free lime on unseen later observations
predictions = model.predict(X_test)

# Evaluate predictions
mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

r2 = r2_score(
    y_test,
    predictions
)

print("\nMODEL RESULTS")
print("Input features:", features)
print("MAE:", round(mae, 3))
print("RMSE:", round(rmse, 3))
print("R2 score:", round(r2, 3))

# Compare actual and predicted values
results = pd.DataFrame({
    "Actual_Free_Lime": y_test.values,
    "Predicted_Free_Lime": predictions
})

print("\nACTUAL VS PREDICTED")
print(results.head(10))

# Save prediction results
results.to_csv(
    "Dataset_3/free_lime_predictions.csv",
    index=False
)