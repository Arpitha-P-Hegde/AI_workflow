"""Simple data ingestion script that writes a CSV of sample data.
Usage: python -m src.ingest.ingest --out path
"""
import argparse
import pandas as pd
import numpy as np


def create_sample_dataset(n=200):
    # Simulated dataset with 'country', 'feature1', 'feature2', 'target'
    rng = np.random.RandomState(42)
    countries = ["India", "USA", "Brazil", "All"]
    df = pd.DataFrame({
        "country": rng.choice(countries, size=n),
        "feature1": rng.normal(0, 1, size=n),
        "feature2": rng.normal(5, 2, size=n),
    })
    # simple target
    df["target"] = 2.0 * df["feature1"] + 0.5 * df["feature2"] + rng.normal(0, 0.5, size=n)
    return df


def main(out_path: str):
    df = create_sample_dataset(500)
    df.to_csv(out_path, index=False)
    print(f"Wrote sample data to {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=False, default="src/data/dataset.csv")
    args = parser.parse_args()
    main(args.out)
