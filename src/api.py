from functools import lru_cache
from typing import Any
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .config import MIN_LIVE_ROWS
from .features import DataValidationError
from .inference import ModelUnavailableError, load_model_bundle, predict_history

app = FastAPI(
    title="Sniffy Research API", version="1.0.0",
    description="Academic environmental sensor classifier. Not a certified fire alarm or life-safety control.",
)

class PredictionRequest(BaseModel):
    readings: list[dict[str, float]] = Field(min_length=MIN_LIVE_ROWS, max_length=10000)

@lru_cache(maxsize=1)
def _bundle():
    return load_model_bundle()

@app.get("/")
def root():
    return {"service":"Sniffy Research API","docs":"/docs","health":"/healthz","readiness":"/readyz","research_only":True}

@app.get("/healthz")
def healthz():
    return {"status":"ok","service":"sniffy-api"}

@app.get("/readyz")
def readyz():
    try:
        bundle = _bundle()
        return {"status":"model_loaded_for_research","model_loaded":True,"deployment_status":"RESEARCH_ONLY","validation":bundle["validation"],"life_safety_approved":False}
    except ModelUnavailableError as exc:
        return {"status":"model_not_trained","model_loaded":False,"deployment_status":"BLOCKED","detail":str(exc),"life_safety_approved":False}

@app.post("/predict")
def predict(request: PredictionRequest) -> dict[str, Any]:
    try:
        result = predict_history(pd.DataFrame(request.readings), _bundle())
        return {
            "prediction":result,
            "rows_received":len(request.readings),
            "research_only":True,
            "life_safety_approved":False,
            "safety_notice":"Research demonstration only. Never use this output to trigger, delay, suppress, or replace a certified alarm, evacuation instruction, or emergency response.",
        }
    except ModelUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except DataValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
