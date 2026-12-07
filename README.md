# Sniffy | Multi-Sensor Fire-Risk Research Prototype

Sniffy is an academic prototype for exploring environmental sensor patterns associated with fire-risk stages. It includes a Streamlit dashboard, a FastAPI inference service, a guarded model-training workflow, tests, and business/UX documentation.

> **Safety status: research/demo only. Sniffy is NOT a certified smoke detector, fire alarm, fire panel, or life-safety system. Never rely on it for evacuation or emergency decisions. Maintain independent certified alarms and follow local emergency procedures.**

## What is included
- 12-sensor schema and source-compatible trend features.
- Streamlit dashboard and FastAPI service.
- Separate liveness and model-readiness checks.
- Model training with Leave-One-Recording-Group-Out validation and strict deployment gates.
- Documentation for model limitations, product value, UX, risks, and cloud deployment.
- CI workflow and automated tests.

## Important project evidence
The source analysis reported 62,630 rows across five sessions, but paired sessions were near-duplicates across 11 of 12 sensors. After grouping duplicate sessions, only **three independent recording groups** remained. Same/near-environment validation looked strong, while validation on held-out recording groups was poor (best Macro-F1 approximately 0.102 and near-zero Pre-fire recall). A seconds-to-fire regression also overfit badly. Therefore no production-grade model artifact is shipped or claimed here.

## Data and model status
The source CSV and a validated trained model artifact were not supplied with this deployment request. The service can run and expose health/status endpoints, but `/predict` returns a clear unavailable response until a model is trained and passes the documented group-validation gates. The training command expects a prepared CSV with all 12 sensor columns plus `risk_label` and `recording_group`; it deliberately refuses to publish a model when the sample's independent-group evidence is insufficient.

## Sensor input contract
`Temperature[C]`, `Humidity[%]`, `TVOC[ppb]`, `eCO2[ppm]`, `Raw H2`, `Raw Ethanol`, `Pressure[hPa]`, `PM1.0`, `PM2.5`, `NC0.5`, `NC1.0`, `NC2.5`.

Live feature generation requires at least 121 chronological readings at approximately 1 Hz, including the 120-reading rolling warm-up. Missing or non-numeric sensor values block prediction; they are never interpreted as Safe.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
streamlit run src/ui.py
```
In a second terminal: `uvicorn src.api:app --reload`. API docs: `/docs`; liveness: `/healthz`; model readiness: `/readyz`.

## Cloud deployment
Render uses `render.yaml` to define two separate free web services in Frankfurt: dashboard and API. Free services may sleep when idle, and should be treated as demo endpoints. Review the proposed resources before applying the Blueprint.

## Training
```bash
python -m src.train path/to/prepared_training_data.csv
```
The prepared dataset must contain a four-class `risk_label` field (`Safe`, `Elevated`, `Pre-fire`, `Fire`) and an independent `recording_group` field. Do not manufacture `Pre-fire` labels from arbitrary time windows; the label definition must be documented and validated against source events.

## Reports and project pack
See `docs/` for the model card, business case, UX specification, deployment guide, risk register, and roadmap. The companion PDF reports are available in the delivered project pack outside this repository.

## License
For academic evaluation and research demonstration. Do not represent as certified safety equipment.
