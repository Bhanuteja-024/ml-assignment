import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

print("Loading dataset...")

# Load dataset
df = pd.read_parquet("data/yellow_tripdata_2024-01.parquet")

print("Dataset Loaded Successfully!")

# Create target column
df["tip_given"] = (df["tip_amount"] > 0).astype(int)

# Features
features = [
    "passenger_count",
    "trip_distance",
    "RatecodeID",
    "PULocationID",
    "payment_type"
]

# Remove missing values
df = df.dropna(subset=features)

# Inputs and Output
X = df[features]
y = df["tip_given"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training model...")

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

print("Model training completed!")

# Save model
joblib.dump(model, "models/model.pkl")

print("✅ Model saved successfully!")