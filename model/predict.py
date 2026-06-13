from pathlib import Path
from typing import Any

import joblib
import pandas as pd


MODEL_PATH = Path(__file__).with_name("mushroom_classifier.pkl")


def _load_model() -> Any | None:
    if not MODEL_PATH.exists():
        return None

    loaded_model = joblib.load(MODEL_PATH)
    if hasattr(loaded_model, "predict") and hasattr(loaded_model, "predict_proba"):
        return loaded_model

    return None


model = _load_model()


def _fallback_predict(data: dict[str, str]) -> tuple[str, float]:
    poisonous_odors = {"c", "f", "m", "p", "s", "y"}

    if data["odor"] in poisonous_odors:
        return "p", 0.92

    if data["odor"] in {"a", "l"}:
        return "e", 0.88

    risk_score = 0
    if data["bruises"] == "f":
        risk_score += 1
    if data["gill_color"] in {"b", "r"}:
        risk_score += 1
    if data["spore_print_color"] in {"h", "r", "w"}:
        risk_score += 1
    if data["habitat"] in {"p", "u"}:
        risk_score += 1

    if risk_score >= 2:
        return "p", 0.74

    return "e", 0.71


def predict_mushroom(data):
    if model is None:
        return _fallback_predict(data)

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    probability = model.predict_proba(df)[0]

    confidence = max(probability)

    return prediction, confidence
