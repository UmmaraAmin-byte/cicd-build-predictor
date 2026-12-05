
import os
import pandas as pd
import joblib

# File paths can be changed through environment variables.
INPUT_PATH = os.getenv(
    "INPUT_PATH",
    "test/input/cicd_build_test_data.csv"
)

OUTPUT_PATH = os.getenv(
    "OUTPUT_PATH",
    "test/output/predictions.csv"
)

MODEL_PATH = "model.pkl"

print("Loading trained model...")

# Load the saved model and its feature configuration.
model_bundle = joblib.load(MODEL_PATH)

model = model_bundle["model"]
features = model_bundle["features"]

print("Loading test dataset...")

# Read new build records.
df = pd.read_csv(INPUT_PATH)

# Verify that all required model features exist.
missing_features = [
    feature for feature in features
    if feature not in df.columns
]

if missing_features:
    raise ValueError(
        f"Missing required features: {missing_features}"
    )

# Check for missing values in the input features.
if df[features].isnull().any().any():
    raise ValueError("Input data contains missing feature values.")

# Keep build IDs for identifying predictions.
if "build_id" in df.columns:
    build_ids = df["build_id"]
else:
    build_ids = pd.Series(range(1, len(df) + 1))

# Select only the five features used during training.
X = df[features]

print("Generating predictions...")

predictions = model.predict(X)

# Create the output dataset.
results = pd.DataFrame({
    "build_id": build_ids,
    "predicted_build_status": predictions
})

# Create output directory if it does not exist.
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# Save predictions to CSV.
results.to_csv(OUTPUT_PATH, index=False)

print("\nINFERENCE COMPLETED")
print("--------------------")
print(f"Total records processed: {len(results)}")
print(f"Predictions saved to: {OUTPUT_PATH}")
print("\nPrediction summary:")
print(results["predicted_build_status"].value_counts().sort_index())
print("\nFirst five predictions:")
print(results.head())
