# ML Project Template

Minimal production-style ML project with:
- Data ingestion script
- EDA (visualizations)
- Model training (baseline + candidate)
- API (FastAPI) to serve predictions per-country or all countries
- Logging and isolation for tests
- Unit tests for API/model/logging
- A single `run_tests.sh` to run all tests
- Simple performance monitoring (Prometheus metrics endpoint)
- Dockerized

## Quickstart

1. Create virtualenv and install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Run data ingestion (creates sample data):

```bash
python -m src.ingest.ingest --out src/data/dataset.csv
```

3. Train models:

```bash
python -m src.models.train --data src/data/dataset.csv --out_dir src/models/artifacts
```

4. Run API:

```bash
export MODEL_PATH=src/models/artifacts/best_model.joblib
export LOG_PATH=logs/app.log
uvicorn src.api.app:app --host 0.0.0.0 --port 8000
```

5. Run tests:

```bash
./run_tests.sh
```

6. Build Docker image:

```bash
docker build -t ml-project .
```

---

See source files for more details.
