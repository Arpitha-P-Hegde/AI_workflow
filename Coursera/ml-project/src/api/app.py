"""FastAPI app exposing /predict and /metrics
"""
import os
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import pandas as pd
from typing import Optional
import time

from src.models.model import Model
from src.logger_config import logger
from src.monitoring import REQUEST_COUNT, REQUEST_LATENCY, metrics_response

app = FastAPI(title="ML Model API")

# Load dataset on startup (or you can make ingestion separate)
DATA_PATH = os.environ.get("DATA_PATH", "src/data/dataset.csv")

try:
    df = pd.read_csv(DATA_PATH)
except Exception:
    df = pd.DataFrame(columns=["country", "feature1", "feature2", "target"])

model = Model()

class PredictResponse(BaseModel):
    country: str
    count: int
    predictions: list


@app.get("/metrics")
def metrics():
    return metrics_response()


@app.get("/predict", response_model=PredictResponse)
def predict(country: Optional[str] = Query("all", description="Country name or 'all'")):
    REQUEST_COUNT.inc()
    start = time.time()
    logger.info(f"Received predict request for country={country}")

    if country is None:
        country = "all"

    if country.lower() == "all":
        subset = df
    else:
        subset = df[df["country"].str.lower() == country.lower()]

    if subset.empty:
        logger.warning("No data available for requested country")
        raise HTTPException(status_code=404, detail="No data for requested country")

    X = subset[["feature1", "feature2"]]
    preds = model.predict(X)
    latency = time.time() - start
    REQUEST_LATENCY.observe(latency)
    logger.info(f"Prediction done for {len(preds)} rows in {latency:.4f}s")

    return PredictResponse(country=country, count=len(preds), predictions=preds.tolist())
