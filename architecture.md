# Architecture Diagram

```text
                    NYC TLC Dataset
                           |
                           |
                    train.py
                           |
                           |
                     model.pkl
                     /       \
                    /         \
             api.py         batch_score.py
                |                 |
                |                 |
          FastAPI API      Batch Prediction
                |
                |
            Docker Container
                |
                |
             Client/User
```

## Flow

1. Load NYC TLC dataset.
2. Train the Random Forest model.
3. Save the trained model as `model.pkl`.
4. Load the same model in the FastAPI API for online predictions.
5. Load the same model in the batch scoring script for offline predictions.
6. Package the application using Docker.