# ML Assignment

## Project Overview

This project builds a Machine Learning model using the NYC Yellow Taxi dataset.

The project includes:

- Model Training
- FastAPI Prediction API
- Batch Prediction
- Docker Containerization

---

## Project Structure

```
ML_Assignment/
│
├── data/
│   └── yellow_tripdata_2024-01.parquet
│
├── models/
    └── model.pkl (generated after running train.py)![alt text](image.png)
│
├── src/
│   ├── train.py
│   ├── api.py
│   ├── batch_score.py
│   ├── preprocess.py
│   └── utils.py
│
├── Dockerfile
├── requirements.txt
└── README.md
```

## Train the Model

```bash
python src/train.py
```
This command trains the model and generates:

```text
models/model.pkl
```

## Run the API

```bash
uvicorn src.api:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

## Batch Prediction

```bash
python src/batch_score.py
```

## Docker

Build Image

```bash
docker build -t ml-assignment .
```

Run Container

```bash
docker run -p 8000:8000 ml-assignment
```

Swagger:

```
http://localhost:8000/docs
```
# ml-assignment
Machine Learning Assignment using FastAPI, Docker, and Scikit-learn
