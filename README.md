# Sniffy — Multi-Sensor Early Fire-Risk Research Prototype

**Status:** academic/research demo only. Not a certified fire or smoke alarm.

The complete project source, tests, UX specification, model card, business analysis and deployment documentation are packaged in `sniffy_source_bundle.tar.gz`. The Render Blueprint extracts that source bundle during the build before installing dependencies and starting the app.

## Deployment
- Streamlit dashboard: separate Render web service.
- FastAPI inference API: separate Render web service.
- GitHub Actions: extracts the source bundle and runs the automated test suite.

## Important limitations
- The trained model artifact and original CSV dataset are not included because they were not supplied as files.
- The service can start in demo/health-check mode, but real predictions require a validated model artifact and the correct 12-sensor input schema.
- Data analysis found only three independent recording groups and weak performance on unseen groups. The current prototype is not demonstrated to generalize reliably to new environments.
- Never use Sniffy to replace, delay, or override certified alarms, evacuation procedures, or emergency response.

See `DEPLOYMENT_STATUS.md` and `docs/MODEL_CARD.md` after extracting the source bundle for detailed status and limitations.
