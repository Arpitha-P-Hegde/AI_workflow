"""Model wrapper to load and run predictions.
This reads MODEL_PATH from env (so tests can override it)
"""
import os
import joblib
import numpy as np
import pandas as pd
from typing import Union

MODEL_PATH = os.environ.get("MODEL_PATH", "src/models/artifacts/best_model.joblib")


class Model:
    def __init__(self, model_path: str = None):
        self.model_path = model_path or MODEL_PATH
        self._model = None

    def load(self):
        if self._model is None:
            self._model = joblib.load(self.model_path)
        return self._model

    def predict(self, X: Union[pd.DataFrame, np.ndarray]):
        model = self.load()
        return model.predict(X)
