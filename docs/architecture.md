# OpsPulse Architecture

OpsPulse is a small operational AI monitoring prototype. It is designed to be easy to explain in an internship interview while still showing realistic deployment-oriented components.

## Backend

The backend is a FastAPI application in `backend/main.py`. It exposes endpoints for health checks, telemetry generation, anomaly analysis, incident retrieval, dashboard summaries, and Prometheus-style metrics.

## Frontend

The dashboard is a Streamlit app in `frontend/app.py`. It calls the FastAPI backend, shows KPI cards, charts severity distribution, plots telemetry trends, lists incidents, and displays a plain-English incident summary.

## Storage

`backend/storage.py` tries to use Redis first. If Redis is unavailable, it falls back to module-level in-memory lists. This keeps local development reliable and demonstrates deployment awareness without making the project complex.

## Anomaly Detection

`backend/anomaly_detector.py` uses scikit-learn `IsolationForest` for unsupervised anomaly detection. This is useful when operational incident labels are unavailable. For very small batches, it uses simple threshold rules so the behavior stays stable and understandable.

## Severity Scoring

`backend/incident_scoring.py` converts anomalous telemetry records into incidents. Severity is based on clear rules for error rate, latency, CPU, memory, temperature, and network latency.

## Docker and Redis

`docker-compose.yml` runs three services:

- `api`: FastAPI backend on port 8000
- `redis`: Redis cache on port 6379
- `dashboard`: Streamlit dashboard on port 8501

The API can still run without Redis because the memory fallback is built into the storage layer.
