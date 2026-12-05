
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Dataset location
DATASET_PATH = "test/input/cicd_build_training_dataset.csv"

# Features used for prediction
FEATURES = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors"
]

TARGET = "build_status"

# Load training dataset
print("Loading training dataset...")
df = pd.read_csv(DATASET_PATH)

# Check required columns
required_columns = FEATURES + [TARGET]

if not all(column in df.columns for column in required_columns):
    raise ValueError("The training dataset is missing required columns.")

if df[required_columns].isnull().any().any():
    raise ValueError("Missing values found in training data.")

# Separate features and target
X = df[FEATURES]
y = df[TARGET]

# Split data into training and validation sets
X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Initialize Random Forest classifier
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Train model
print("Training Random Forest model...")
model.fit(X_train, y_train)

# Validate model
predictions = model.predict(X_val)

accuracy = accuracy_score(y_val, predictions)

print("\nMODEL EVALUATION")
print("-------------------------")
print(f"Training records: {len(X_train)}")
print(f"Validation records: {len(X_val)}")
print(f"Accuracy: {accuracy:.4f}")

print("\nClassification Report:")
print(classification_report(y_val, predictions))

print("Confusion Matrix:")
print(confusion_matrix(y_val, predictions))

# Save trained model and feature configuration
model_bundle = {
    "model": model,
    "features": FEATURES,
    "target": TARGET
}

joblib.dump(model_bundle, "model.pkl")

print("\nModel successfully saved as model.pkl")

import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Dataset location
DATASET_PATH = "test/input/cicd_build_training_dataset.csv"

# Features used for prediction
FEATURES = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors"
]

TARGET = "build_status"

# Load training dataset
print("Loading training dataset...")
df = pd.read_csv(DATASET_PATH)

# Check required columns
required_columns = FEATURES + [TARGET]

if not all(column in df.columns for column in required_columns):
    raise ValueError("The training dataset is missing required columns.")

if df[required_columns].isnull().any().any():
    raise ValueError("Missing values found in training data.")

# Separate features and target
X = df[FEATURES]
y = df[TARGET]

# Split data into training and validation sets
X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Initialize Random Forest classifier
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Train model
print("Training Random Forest model...")
model.fit(X_train, y_train)

# Validate model
predictions = model.predict(X_val)

accuracy = accuracy_score(y_val, predictions)

print("\nMODEL EVALUATION")
print("-------------------------")
print(f"Training records: {len(X_train)}")
print(f"Validation records: {len(X_val)}")
print(f"Accuracy: {accuracy:.4f}")

print("\nClassification Report:")
print(classification_report(y_val, predictions))

print("Confusion Matrix:")
print(confusion_matrix(y_val, predictions))

# Save trained model and feature configuration
model_bundle = {
    "model": model,
    "features": FEATURES,
    "target": TARGET
}

joblib.dump(model_bundle, "model.pkl")

print("\nModel successfully saved as model.pkl")
