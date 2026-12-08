
from pathlib import Path

import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from transformers import AutoTokenizer

# Locate the project folders
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

# Load the tokenizer and ONNX model
tokenizer = AutoTokenizer.from_pretrained(str(MODEL_DIR))

session = ort.InferenceSession(
    str(MODEL_DIR / "model.onnx"),
    providers=["CPUExecutionProvider"]
)

# Create the FastAPI application
app = FastAPI(
    title="Sentiment Analysis API",
    description="An ONNX-based sentiment analysis service",
    version="1.0.0"
)

# Define the request format
class PredictionRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

# Sentiment labels for the three output classes
LABELS = ["Negative", "Neutral", "Positive"]

@app.get("/")
def home():
    return {"message": "Sentiment Analysis API is running"}

@app.get("/health")
def health():
    return {"status": "healthy", "model": "loaded"}

@app.post("/predict")
def predict(request: PredictionRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    # Convert text into model inputs
    inputs = tokenizer(
        text,
        return_tensors="np",
        truncation=True,
        max_length=512,
        padding=True
    )

    # Prepare inputs for ONNX Runtime
    model_inputs = {
        "input_ids": inputs["input_ids"].astype(np.int64),
        "attention_mask": inputs["attention_mask"].astype(np.int64)
    }

    # Run the ONNX model
    outputs = session.run(None, model_inputs)
    scores = outputs[0][0]

    # Convert scores into probabilities
    exp_scores = np.exp(scores - np.max(scores))
    probabilities = exp_scores / np.sum(exp_scores)

    predicted_index = int(np.argmax(probabilities))

    return {
        "text": text,
        "sentiment": LABELS[predicted_index],
        "confidence": round(float(probabilities[predicted_index]), 4),
        "probabilities": {
            LABELS[i]: round(float(probabilities[i]), 4)
            for i in range(len(LABELS))
        }
    }
