import joblib
import pandas as pd
from .config import ARTIFACT_PATH, MIN_LIVE_ROWS
from .features import build_features

class ModelUnavailableError(RuntimeError):
    pass

def load_model_bundle():
    if not ARTIFACT_PATH.exists():
        raise ModelUnavailableError("No validated model artifact is installed. Training is blocked until the required independent recording groups and validation gates are satisfied.")
    bundle = joblib.load(ARTIFACT_PATH)
    if not isinstance(bundle, dict) or "model" not in bundle or "validation" not in bundle:
        raise ModelUnavailableError("Model artifact is incomplete or has an unsupported format.")
    return bundle

def predict_history(raw: pd.DataFrame, bundle: dict):
    if len(raw) < MIN_LIVE_ROWS:
        raise ValueError(f"At least {MIN_LIVE_ROWS} sequential readings are required.")
    x = build_features(raw, require_min_rows=True).iloc[[-1]]
    model = bundle["model"]
    label = str(model.predict(x)[0])
    scores = model.predict_proba(x)[0] if hasattr(model, "predict_proba") else []
    classes = list(getattr(model, "classes_", []))
    confidence = float(max(scores)) if len(scores) else None
    return {
        "risk_label": label,
        "confidence": confidence,
        "class_scores": {str(c): float(s) for c, s in zip(classes, scores)},
        "research_only": True,
        "life_safety_approved": False,
    }
