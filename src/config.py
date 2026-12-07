from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT_PATH = ROOT / "artifacts" / "sniffy_classifier.joblib"
METRICS_PATH = ROOT / "reports" / "training_metrics.json"

SENSOR_COLUMNS = [
    "Temperature[C]", "Humidity[%]", "TVOC[ppb]", "eCO2[ppm]",
    "Raw H2", "Raw Ethanol", "Pressure[hPa]", "PM1.0", "PM2.5",
    "NC0.5", "NC1.0", "NC2.5",
]
TARGET_COLUMN = "risk_label"
GROUP_COLUMN = "recording_group"
CLASS_NAMES = ["Safe", "Elevated", "Pre-fire", "Fire"]
TREND_COLUMNS = ["TVOC[ppb]", "PM2.5", "NC0.5", "Raw H2", "Raw Ethanol"]
LOG_COLUMNS = {"TVOC[ppb]", "PM2.5", "NC0.5"}
RAW_FEATURES = [c for c in SENSOR_COLUMNS if c != "Temperature[C]"]
FEATURE_COLUMNS = RAW_FEATURES + [
    f"{c}{suffix}" for c in TREND_COLUMNS
    for suffix in ("_d60", "_m120", "_s120")
]
WARMUP_ROWS = 120
MIN_LIVE_ROWS = WARMUP_ROWS + 1
MIN_VALIDATION_GROUPS = 5
MIN_MACRO_F1 = 0.80
MIN_FIRE_RECALL = 0.99
MIN_PREFIRE_RECALL = 0.80
