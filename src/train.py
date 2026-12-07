"""Train only on a prepared, documented four-class dataset with independent group IDs."""
import argparse, json, sys
import pandas as pd
import joblib
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import f1_score, recall_score
from sklearn.model_selection import LeaveOneGroupOut
from .config import (
    SENSOR_COLUMNS, TARGET_COLUMN, GROUP_COLUMN, CLASS_NAMES, FEATURE_COLUMNS,
    MIN_VALIDATION_GROUPS, MIN_MACRO_F1, MIN_FIRE_RECALL, MIN_PREFIRE_RECALL,
    ARTIFACT_PATH, METRICS_PATH,
)
from .features import build_features, validate_sensor_frame

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", help="Prepared CSV with 12 sensors, risk_label, and recording_group.")
    args = parser.parse_args()
    df = pd.read_csv(args.csv_path)
    required = SENSOR_COLUMNS + [TARGET_COLUMN, GROUP_COLUMN]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise SystemExit("Training stopped; missing columns: " + ", ".join(missing))
    if not set(df[TARGET_COLUMN].dropna().unique()).issubset(set(CLASS_NAMES)):
        raise SystemExit("risk_label must use only: " + ", ".join(CLASS_NAMES))
    if df[[TARGET_COLUMN, GROUP_COLUMN]].isna().any().any():
        raise SystemExit("Training stopped; risk_label and recording_group cannot be empty.")
    raw = validate_sensor_frame(df[SENSOR_COLUMNS])
    x = build_features(raw)
    y = df[TARGET_COLUMN].astype(str)
    groups = df[GROUP_COLUMN].astype(str)
    group_count = int(groups.nunique())
    logo = LeaveOneGroupOut()
    truth, pred = [], []
    for train_idx, test_idx in logo.split(x, y, groups):
        if y.iloc[train_idx].nunique() < 2:
            continue
        model = HistGradientBoostingClassifier(
            max_iter=160, learning_rate=0.08, max_leaf_nodes=15, random_state=42
        )
        model.fit(x.iloc[train_idx], y.iloc[train_idx])
        truth.extend(y.iloc[test_idx].tolist())
        pred.extend(model.predict(x.iloc[test_idx]).tolist())
    macro = float(f1_score(truth, pred, labels=CLASS_NAMES, average="macro", zero_division=0)) if truth else 0.0
    fire_recall = float(recall_score(truth, pred, labels=["Fire"], average="macro", zero_division=0)) if truth else 0.0
    prefire_recall = float(recall_score(truth, pred, labels=["Pre-fire"], average="macro", zero_division=0)) if truth else 0.0
    reasons = []
    if group_count < MIN_VALIDATION_GROUPS: reasons.append(f"Only {group_count} independent groups; at least {MIN_VALIDATION_GROUPS} required.")
    if macro < MIN_MACRO_F1: reasons.append(f"Macro-F1 {macro:.3f} is below {MIN_MACRO_F1:.2f}.")
    if fire_recall < MIN_FIRE_RECALL: reasons.append(f"Fire recall {fire_recall:.3f} is below {MIN_FIRE_RECALL:.2f}.")
    if prefire_recall < MIN_PREFIRE_RECALL: reasons.append(f"Pre-fire recall {prefire_recall:.3f} is below {MIN_PREFIRE_RECALL:.2f}.")
    metrics = {
        "validation_method":"Leave-One-Recording-Group-Out",
        "independent_groups":group_count,
        "macro_f1":macro, "fire_recall":fire_recall, "prefire_recall":prefire_recall,
        "deployment_gate":"BLOCKED" if reasons else "RESEARCH_VALIDATION_PASS",
        "gate_reasons":reasons,
        "research_only":True, "life_safety_approved":False,
    }
    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    if reasons:
        print(json.dumps(metrics, indent=2))
        raise SystemExit("Deployment gate blocked. No model artifact was written.")
    final_model = HistGradientBoostingClassifier(
        max_iter=160, learning_rate=0.08, max_leaf_nodes=15, random_state=42
    )
    final_model.fit(x, y)
    ARTIFACT_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model":final_model,"validation":metrics}, ARTIFACT_PATH)
    print(json.dumps(metrics, indent=2))
    print(f"Research model saved to {ARTIFACT_PATH}; it is not safety-certified.")

if __name__ == "__main__":
    main()
