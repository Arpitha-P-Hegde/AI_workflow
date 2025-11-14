import os
import tempfile
import joblib
import pytest
import pandas as pd
from fastapi.testclient import TestClient

# Make sure imports use package path
from src.api.app import app
from src.models.model import Model

client = TestClient(app)


def test_predict_all_and_country(tmp_path, monkeypatch):
    # create small dataset
    df = pd.DataFrame({
        "country": ["India", "USA", "India"],
        "feature1": [0.1, 0.2, 0.3],
        "feature2": [1.0, 2.0, 3.0],
        "target": [1.0, 2.0, 3.0],
    })
    data_file = tmp_path / "dataset.csv"
    df.to_csv(data_file, index=False)

    # monkeypatch DATA_PATH used by app
    monkeypatch.setenv("DATA_PATH", str(data_file))

    # create a dummy model and set MODEL_PATH
    from sklearn.linear_model import LinearRegression
    import numpy as np
    X = df[["feature1", "feature2"]]
    y = df["target"]
    lr = LinearRegression().fit(X, y)
    model_file = tmp_path / "model.joblib"
    joblib.dump(lr, model_file)
    monkeypatch.setenv("MODEL_PATH", str(model_file))

    # Re-import app endpoints by using TestClient after env vars set
    resp_all = client.get("/predict?country=all")
    assert resp_all.status_code == 200
    j = resp_all.json()
    assert j["count"] == 3

    resp_india = client.get("/predict?country=India")
    assert resp_india.status_code == 200
    j2 = resp_india.json()
    assert j2["count"] == 2
