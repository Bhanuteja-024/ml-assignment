from fastapi import FastAPI
from pydantic import BaseModel
import joblib

# Create the API
app = FastAPI()

# Load the trained model
model = joblib.load("models/model.pkl")


# Input format
class Trip(BaseModel):
    passenger_count: float
    trip_distance: float
    RatecodeID: float
    PULocationID: float
    payment_type: float


@app.get("/")
def home():
    return {"message": "ML API is Running!"}


@app.post("/predict")
def predict(trip: Trip):

    data = [[
        trip.passenger_count,
        trip.trip_distance,
        trip.RatecodeID,
        trip.PULocationID,
        trip.payment_type
    ]]

    prediction = model.predict(data)

    return {
        "prediction": int(prediction[0])
    }