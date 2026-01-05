# Mini ML FastAPI Project 🚀

An end-to-end Machine Learning project demonstrating how to train a model and serve it as a REST API using FastAPI, with Docker support for reproducibility.

---

## 📌 Overview

This project trains a simple **Linear Regression** model using scikit-learn and exposes it via a **FastAPI** endpoint for inference.

The goal is to demonstrate a **production-style ML workflow**:
- Model training
- Model persistence
- Model serving
- API testing
- Containerization

---

## 🧱 Project Structure

```
mini-ml-project/
├── app.py              # FastAPI application
├── train.py            # Model training script
├── model.joblib        # Trained ML model
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker configuration
├── README.md
```

---

## ⚙️ Local Setup (Without Docker)

### Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Train the model
```bash
python train.py
```

This generates `model.joblib`.

### Run the FastAPI server
```bash
uvicorn app:app --reload
```

Open Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

## 🔁 API Usage

### Endpoint
```
POST /predict
```

### Request Body
```json
{
  "x": 6
}
```

### Response
```json
{
  "prediction": 12.0
}
```

---

## 🐳 Run Using Docker

### Build Docker image
```bash
docker build -t mini-ml-api .
```

### Run container
```bash
docker run -p 8000:8000 mini-ml-api
```

Open:
```
http://localhost:8000/docs
```

---

## 🧠 Tech Stack

- Python 3.12
- scikit-learn
- FastAPI
- Uvicorn
- Docker

---

## ✨ What This Project Demonstrates

- Separation of training and inference
- REST API for ML model serving
- Request validation using Pydantic
- Interactive API testing with Swagger UI
- Dockerized ML service

---

## 👤 Author

Sachin Kukkar
