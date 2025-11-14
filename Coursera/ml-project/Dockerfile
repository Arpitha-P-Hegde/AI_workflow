FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && pip install -r requirements.txt
EXPOSE 8000
ENV MODEL_PATH=/app/src/models/artifacts/best_model.joblib
ENV LOG_PATH=/app/logs/app.log
CMD ["uvicorn", "src.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
