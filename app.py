
import joblib
import pandas as pd

from pathlib import Path
from fastapi import FastAPI, HTTPException
from typing import Any


# Initialize FastAPI
app = FastAPI(
    title="Phishing URL Detection API",
    description="ML-based API for detecting phishing URLs.",
    version="1.0.0"
)


# Load trained model
MODEL_PATH = Path("models/phishing_model.joblib")

if not MODEL_PATH.exists():
    raise FileNotFoundError("Trained model not found. Run train.py first.")

model = joblib.load(MODEL_PATH)

# Retrieve the feature names used during training
FEATURE_NAMES = model.feature_names_in_.tolist()


@app.get("/")
def home():
    return {
        "message": "Phishing URL Detection API is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": True
    }


@app.get("/features")
def get_features():
    return {
        "total_features": len(FEATURE_NAMES),
        "features": FEATURE_NAMES
    }


@app.post("/predict")
def predict(data: dict[str, Any]):

    # Check for missing features
    missing_features = [
        feature for feature in FEATURE_NAMES
        if feature not in data
    ]

    if missing_features:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "Missing required features",
                "missing_features": missing_features
            }
        )

    try:
        # Arrange input features in training order
        input_data = pd.DataFrame(
            [[data[feature] for feature in FEATURE_NAMES]],
            columns=FEATURE_NAMES
        )

        # Make prediction
        prediction = int(model.predict(input_data)[0])

        # Get prediction probabilities
        probabilities = model.predict_proba(input_data)[0]

        probability_by_class = {
            int(label): float(probability)
            for label, probability in zip(
                model.classes_,
                probabilities
            )
        }

        # Dataset mapping: 0 = phishing, 1 = legitimate
        result = "Phishing" if prediction == 0 else "Legitimate"

        return {
            "prediction": prediction,
            "result": result,
            "confidence": probability_by_class[prediction],
            "probabilities": {
                "phishing": probability_by_class[0],
                "legitimate": probability_by_class[1]
            }
        }

    except (TypeError, ValueError) as error:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid feature values: {str(error)}"
        )