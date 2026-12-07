from fastapi.testclient import TestClient
from src.api import app, _bundle

client = TestClient(app)

def test_liveness_is_separate_from_model_readiness():
    assert client.get("/healthz").status_code == 200
    assert client.get("/readyz").json()["model_loaded"] is False

def test_prediction_is_blocked_without_trained_model(monkeypatch):
    _bundle.cache_clear()
    response = client.post("/predict", json={"readings":[]})
    assert response.status_code == 422
