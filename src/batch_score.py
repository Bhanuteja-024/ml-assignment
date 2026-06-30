import pandas as pd
import joblib

print("Loading trained model...")

# Load trained model
model = joblib.load("models/model.pkl")

print("Model loaded successfully!")

print("Loading dataset...")

# Load dataset
df = pd.read_parquet("data/yellow_tripdata_2024-01.parquet")

print("Dataset loaded!")

# Select the same features used during training
features = [
    "passenger_count",
    "trip_distance",
    "RatecodeID",
    "PULocationID",
    "payment_type"
]

# Remove missing values
df = df.dropna(subset=features)

# Use only the first 10 rows
sample = df[features].head(10)

print("\nMaking predictions...")

# Predict
predictions = model.predict(sample)

# Add predictions to the dataframe
sample["prediction"] = predictions

print(sample)