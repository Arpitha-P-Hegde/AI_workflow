import os
import joblib
import tempfile
import pandas as pd
import numpy as np

from src.models.model import Model


def test_model_predict_roundtrip(tmp_path):
    # train a tiny model and persist
    from sklearn.linear_model import LinearRegression
    X = pd.DataFrame({"feature1": [0, 1], "feature2": [1, 2]})
    y = pd.Series([1.0, 2.0])
    lr = LinearRegression().fit(X, y)
    p = tmp_path / "m.joblib"
    joblib.dump(lr, p)

    m = Model(model_path=str(p))
    preds = m.predict(X)
    assert preds.shape[0] == 2
    assert abs(preds[0] - 1.0) < 1e-6
