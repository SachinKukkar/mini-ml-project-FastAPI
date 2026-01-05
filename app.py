from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Mini ML FastAPI")

# Load model at startup
model = joblib.load("model.joblib")

class InputData(BaseModel):
    x: float

class PredictionOut(BaseModel):
    prediction: float

@app.get("/")
def health_check():
    return {"status": "API is running"}

@app.post("/predict", response_model=PredictionOut)
def predict(data: InputData):
    X = np.array([[data.x]])
    pred = model.predict(X)[0]
    return {"prediction": float(pred)}
