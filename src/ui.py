import streamlit as st
import pandas as pd
from src.config import SENSOR_COLUMNS, ARTIFACT_PATH
from src.features import validate_sensor_frame, DataValidationError
from src.inference import load_model_bundle, predict_history, ModelUnavailableError

st.set_page_config(page_title="Sniffy | Fire-Risk Research", page_icon="🔥", layout="wide")
st.title("🔥 Sniffy")
st.caption("Multi-Sensor Fire-Risk Research Prototype")
st.error("Academic/demo only — NOT a certified smoke or fire alarm. Never use this interface for evacuation, emergency response, or life-safety decisions.")

with st.sidebar:
    st.header("Project status")
    st.metric("Independent recording groups", "3")
    st.metric("Best held-out Macro-F1 in source analysis", "≈ 0.102")
    st.caption("Source analysis found duplicate sessions and poor generalization to unseen recording groups.")
    st.markdown("---")
    st.write("**Model artifact**")
    st.write("Available" if ARTIFACT_PATH.exists() else "Not installed / validation gate blocked")

overview, inspect, predict_tab = st.tabs(["Overview", "Sensor data", "Research inference"])
with overview:
    c1,c2,c3 = st.columns(3)
    c1.metric("Sensor channels", "12")
    c2.metric("Rolling warm-up", "120 readings")
    c3.metric("Minimum input", "121 rows")
    st.subheader("Purpose")
    st.write("Explore multivariate environmental sensor patterns and investigate a four-stage risk taxonomy: Safe, Elevated, Pre-fire, and Fire.")
    st.subheader("Evidence and limitations")
    st.write("The supplied project analysis covered 62,630 rows across five sessions. Paired sessions were near-duplicates across 11 sensors, leaving only three independent recording groups. Validation on held-out groups was weak; a reliable model for unseen environments has not been demonstrated.")
    st.info("Missing or invalid sensor readings are treated as a data-quality problem, never as Safe.")
with inspect:
    st.write("Upload a CSV to inspect its sensor schema and data quality. This does not certify or validate a sensor installation.")
    upload = st.file_uploader("Sensor CSV", type=["csv"], key="inspect_csv")
    if upload:
        try:
            df = pd.read_csv(upload)
            clean = validate_sensor_frame(df)
            st.success(f"Schema OK: {len(clean):,} rows and all 12 sensor columns.")
            st.dataframe(clean.tail(10), use_container_width=True)
            st.write(clean.describe().T)
        except Exception as exc:
            st.error(str(exc))
with predict_tab:
    st.write("Prediction requires a locally validated model artifact and at least 121 chronological readings at approximately 1 Hz.")
    upload2 = st.file_uploader("Chronological 1 Hz sensor CSV", type=["csv"], key="predict_csv")
    if upload2:
        try:
            history = pd.read_csv(upload2)
            clean = validate_sensor_frame(history, require_min_rows=True)
            try:
                bundle = load_model_bundle()
                if st.button("Run research inference"):
                    result = predict_history(clean, bundle)
                    st.subheader(f"Latest model class: {result['risk_label']}")
                    if result["confidence"] is not None:
                        st.metric("Model confidence (not probability of safety)", f"{result['confidence']:.1%}")
                    st.json(result["class_scores"])
                    st.warning("Research output only. Do not use it to make safety or emergency decisions.")
            except ModelUnavailableError as exc:
                st.warning(str(exc))
                st.caption("No prediction was generated.")
        except Exception as exc:
            st.error(str(exc))

st.markdown("---")
st.caption("Sniffy — academic evaluation build. Independent certified alarms and local emergency procedures remain authoritative.")
