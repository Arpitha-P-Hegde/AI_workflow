#!/usr/bin/env bash
set -e
# Use a test-specific environment so tests don't clobber prod
export MODEL_PATH=tests/artifacts/test_model.joblib
export LOG_PATH=tests/logs/test_app.log
mkdir -p tests/logs tests/artifacts
pytest -q
