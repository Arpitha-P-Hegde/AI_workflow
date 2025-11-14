"""Train baseline and candidate model and persist the best one.
Usage: python -m src.models.train --data src/data/dataset.csv --out_dir src/models/artifacts
"""
import argparse
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error


def train_and_select(df: pd.DataFrame, out_dir: str):
    os.makedirs(out_dir, exist_ok=True)
    X = df[["feature1", "feature2"]]
    y = df["target"]

    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

    # Baseline
    baseline = LinearRegression()
    baseline.fit(X_train, y_train)
    pred_b = baseline.predict(X_val)
    rmse_b = mean_squared_error(y_val, pred_b, squared=False)

    # Candidate
    cand = RandomForestRegressor(n_estimators=50, random_state=42)
    cand.fit(X_train, y_train)
    pred_c = cand.predict(X_val)
    rmse_c = mean_squared_error(y_val, pred_c, squared=False)

    # Save both
    joblib.dump(baseline, os.path.join(out_dir, "baseline.joblib"))
    joblib.dump(cand, os.path.join(out_dir, "candidate.joblib"))

    # Choose best
    best, best_name = (baseline, "baseline") if rmse_b <= rmse_c else (cand, "candidate")
    joblib.dump(best, os.path.join(out_dir, "best_model.joblib"))

    # Persist a simple comparison
    with open(os.path.join(out_dir, "metrics.txt"), "w") as f:
        f.write(f"baseline_rmse={rmse_b}\n")
        f.write(f"candidate_rmse={rmse_c}\n")
        f.write(f"chosen={best_name}\n")

    print("Training done. Results:")
    print(f"baseline_rmse={rmse_b}")
    print(f"candidate_rmse={rmse_c}")
    print(f"chosen={best_name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="src/data/dataset.csv")
    parser.add_argument("--out_dir", default="src/models/artifacts")
    args = parser.parse_args()
    df = pd.read_csv(args.data)
    train_and_select(df, args.out_dir)
