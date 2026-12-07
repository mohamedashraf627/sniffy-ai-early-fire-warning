import numpy as np
import pandas as pd
from .config import (
    SENSOR_COLUMNS, FEATURE_COLUMNS, TREND_COLUMNS, LOG_COLUMNS, MIN_LIVE_ROWS,
)

class DataValidationError(ValueError):
    """Sensor input violates the documented schema or warm-up requirement."""

def validate_sensor_frame(raw: pd.DataFrame, require_min_rows: bool = False) -> pd.DataFrame:
    if not isinstance(raw, pd.DataFrame):
        raise DataValidationError("Sensor input must be a CSV table / DataFrame.")
    missing = [c for c in SENSOR_COLUMNS if c not in raw.columns]
    if missing:
        raise DataValidationError("Missing required sensor columns: " + ", ".join(missing))
    frame = raw.loc[:, SENSOR_COLUMNS].copy()
    for c in SENSOR_COLUMNS:
        frame[c] = pd.to_numeric(frame[c], errors="coerce")
    frame = frame.replace([np.inf, -np.inf], np.nan)
    if frame.empty:
        raise DataValidationError("No sensor readings were supplied.")
    if frame.isna().any().any():
        cols = [c for c in SENSOR_COLUMNS if frame[c].isna().any()]
        raise DataValidationError("Missing / non-numeric sensor values block prediction: " + ", ".join(cols))
    if require_min_rows and len(frame) < MIN_LIVE_ROWS:
        raise DataValidationError(f"At least {MIN_LIVE_ROWS} sequential readings are required (120-row warm-up plus latest reading).")
    return frame

def build_features(raw: pd.DataFrame, require_min_rows: bool = False) -> pd.DataFrame:
    frame = validate_sensor_frame(raw, require_min_rows=require_min_rows)
    features = frame.copy()
    for c in TREND_COLUMNS:
        s = frame[c].clip(lower=0)
        transformed = np.log1p(s) if c in LOG_COLUMNS else s
        features[f"{c}_d60"] = transformed.diff(60)
        features[f"{c}_m120"] = transformed.rolling(120, min_periods=1).mean()
        features[f"{c}_s120"] = transformed.rolling(120, min_periods=2).std()
    return features.replace([np.inf, -np.inf], np.nan).reindex(columns=FEATURE_COLUMNS).fillna(0.0).astype(float)
