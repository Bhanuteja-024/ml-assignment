# Benchmark Summary

## Online Prediction

- Framework: FastAPI
- Endpoint: POST /predict
- Status: Successfully tested
- Response Format: JSON

Example Response:

```json
{
  "prediction": 1
}
```

## Batch Prediction

- Script: src/batch_score.py
- Input: NYC Yellow Taxi dataset
- Output: Predictions for the first 10 records
- Status: Successfully tested

## Docker

- Docker image built successfully.
- Container started successfully.
- API accessible through:

http://localhost:8000/docs