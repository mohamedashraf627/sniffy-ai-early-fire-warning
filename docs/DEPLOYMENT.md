# Deployment Guide

## Architecture
- Streamlit dashboard: standalone Render web service.
- FastAPI: separate Render web service with /healthz, /readyz, /docs, and /predict.
- GitHub Actions runs lint-free compile checks and pytest.
- Both services are research/demo deployments on the Render free plan in Frankfurt.

## Deploy from GitHub
1. Confirm the repository contains the root render.yaml and that Render has access to this repository.
2. In Render, create a Blueprint from this repository and review the proposed dashboard and API resources.
3. Apply only after reviewing the plan. Initial deployments may take time; use Render's dashboard to inspect build logs and health status.
4. Confirm the dashboard responds at /_stcore/health and API responds at /healthz.
5. Confirm /readyz reports model_not_trained until a validated artifact exists. This is expected for the initial deployment.

## Model artifact
Do not commit raw sensor data, credentials, or an unvalidated model to a public repository. The training command requires prepared data with 12 sensor columns, risk_label and recording_group. It uses Leave-One-Recording-Group-Out validation and does not save a model unless the documented gates pass. The original analysis found only three independent groups, so the original dataset does not qualify.

## Free-plan caveats
Free web services can sleep when idle and have limited resources. The filesystem is ephemeral; artifacts written during runtime should not be assumed durable across redeploys. A production architecture would need appropriate persistent storage, monitoring, access controls, independent safety validation, and a formal certification path.

## Endpoints
- GET /: API metadata
- GET /healthz: process liveness
- GET /readyz: model readiness
- GET /docs: OpenAPI docs
- POST /predict: chronological readings; requires at least 121 rows and a validated artifact

## Security
No user passwords or secrets are required by the demo Blueprint. Keep raw sensor data and private identifiers out of the public repository. Configure any later credentials as Render environment variables, not in source control.
