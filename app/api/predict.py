# app/api/predict.py
from fastapi import APIRouter
from app.schemas.message import MessageRequest
from app.database.crud import save_message
import joblib
import numpy as np
from pathlib import Path

router = APIRouter()

# Charger modèle et vectorizer
BASE_DIR = Path(__file__).resolve().parent.parent
model = joblib.load(BASE_DIR / "ml" / "classifier.pkl")
vectorizer = joblib.load(BASE_DIR / "ml" / "vectorizer.pkl")

@router.post("/predict")
def predict(data: MessageRequest):
    message = data.message

    # Vectorisation
    X = vectorizer.transform([message])

    # Prédiction
    category = model.predict(X)[0]

    # Probabilité
    proba = model.predict_proba(X)
    confidence = float(np.max(proba))

    # Sauvegarde en DB
    save_message(message, category, confidence)

    return {
        "category": category,
        "confidence": round(confidence, 4),
        "message": message
    }