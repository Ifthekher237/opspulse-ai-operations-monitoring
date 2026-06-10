# OpsPulse — AI Operations Monitoring & Incident Intelligence Platform

OpsPulse is a deployment-oriented AI monitoring prototype that simulates operational telemetry, detects anomalous system behavior, scores incident severity, and provides an operational intelligence dashboard for monitoring system health and incident trends.

The project was designed to demonstrate practical concepts in operational AI, observability, anomaly detection, deployment-oriented ML workflows, monitoring systems, and incident intelligence.

---

# Why This Project Matters

Machine learning systems and software services require monitoring after deployment because operational behavior can change over time due to traffic spikes, infrastructure failures, latency issues, resource saturation, or abnormal service activity.

OpsPulse demonstrates how operational telemetry such as:

* CPU usage
* memory usage
* latency
* error rate
* throughput
* temperature
* network latency

can be monitored and analyzed to detect unusual patterns before they escalate into major failures.

This project combines:

* anomaly detection,
* incident scoring,
* monitoring dashboards,
* API-based workflows,
* Redis caching,
* Dockerized deployment,
* and Prometheus-style metrics

to simulate a lightweight operational intelligence workflow.

---

# Architecture

```text
Synthetic Telemetry Generator
        ↓
Anomaly Detection Engine
        ↓
Severity Scoring + Incident Summary
        ↓
FastAPI Backend + Redis Cache
        ↓
Streamlit Operational Dashboard
        ↓
Prometheus-style Metrics Endpoint
```

---

# Key Features

* Synthetic operational telemetry generation
* IsolationForest-based anomaly detection
* Rule-based incident severity scoring
* Operational incident intelligence workflows
* Redis caching with automatic memory fallback
* FastAPI backend services
* Streamlit operational dashboard
* Prometheus-style monitoring metrics
* Docker and Docker Compose support
* Modular project structure
* Basic automated tests using pytest

---

# Tech Stack

## Backend

* Python
* FastAPI
* Uvicorn
* Pydantic

## Frontend

* Streamlit
* Plotly
* pandas

## Machine Learning

* scikit-learn
* IsolationForest
* NumPy

## Infrastructure & Monitoring

* Redis
* Docker
* Docker Compose

## Development & Testing

* pytest
* requests
* python-dotenv

---

# Dashboard Screenshots

## Main Operational Dashboard

![Main Dashboard](screenshots/dashboard_main.png)

## Incident Intelligence Table

![Incident Table](screenshots/incident_table.png)

## Metrics & Operational AI Explanation

![Metrics Panel](screenshots/metrics_panel.png)

---

# How OpsPulse Works

In simple terms:

1. The system generates realistic operational telemetry records for multiple simulated services.
2. A small percentage of records are intentionally modified to simulate operational incidents.
3. IsolationForest identifies unusual telemetry patterns without requiring labelled incident data.
4. Rule-based logic converts anomalies into Low, Medium, High, or Critical incidents.
5. Incident summaries explain likely operational causes and recommended actions.
6. FastAPI exposes APIs for telemetry generation, incident analysis, and monitoring metrics.
7. Streamlit visualizes KPIs, severity distributions, telemetry trends, and operational incidents.
8. Redis stores recent telemetry and incident data when available, with automatic fallback to memory storage.

---

# Example Operational Metrics

OpsPulse monitors operational indicators such as:

* CPU utilization
* Memory utilization
* Service latency
* Error rate
* Throughput
* Network latency
* Temperature metrics
* Incident severity trends
* API request statistics

---

# API Endpoints

| Method | Endpoint             | Purpose                                     |
| ------ | -------------------- | ------------------------------------------- |
| GET    | `/`                  | Project information and API status          |
| GET    | `/health`            | Backend health, Redis status, and uptime    |
| GET    | `/generate`          | Generate synthetic telemetry records        |
| GET    | `/telemetry`         | Retrieve recent telemetry data              |
| GET    | `/incidents`         | Retrieve detected incidents                 |
| GET    | `/analyze`           | Run anomaly detection and incident analysis |
| GET    | `/metrics`           | Return Prometheus-style metrics             |
| GET    | `/dashboard-summary` | Return compact dashboard KPI data           |

---

# Running Locally

## 1. Clone Repository

```bash
git clone https://github.com/Ifthekher237/opspulse-ai-operations-monitoring.git
cd opspulse-ai-operations-monitoring
```

---

## 2. Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Start FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

Backend:

```text
http://localhost:8000
```

Swagger Docs:

```text
http://localhost:8000/docs
```

---

## 5. Start Streamlit Dashboard

In a second terminal:

```bash
streamlit run frontend/app.py
```

Dashboard:

```text
http://localhost:8501
```

---

# Running With Docker

```bash
docker compose up --build
```

Services:

* Backend → http://localhost:8000
* Dashboard → http://localhost:8501
* Redis → localhost:6379

---

# Running Tests

```bash
pytest -q
```

---

# Operational AI Concepts Demonstrated

This project demonstrates:

* anomaly detection
* operational monitoring
* deployment-oriented AI workflows
* observability concepts
* incident intelligence
* monitoring metrics
* API-based AI systems
* lightweight MLOps thinking
* Redis-backed operational caching
* Dockerized deployment packaging

---

# Interview-Friendly Project Explanation

A short explanation suitable for interviews:

> OpsPulse simulates operational telemetry from multiple services, detects anomalous behavior using IsolationForest, scores incident severity using rule-based operational logic, and visualizes system health through a FastAPI + Streamlit monitoring platform with Redis caching and Dockerized deployment support.

---

# Limitations

This project intentionally keeps the architecture lightweight and interview-friendly.

Current limitations:

* Uses synthetic telemetry instead of real production logs
* No cloud deployment yet
* No authentication or RBAC
* Simple rule-based incident scoring
* No persistent long-term database
* No distributed monitoring infrastructure
* No real Prometheus/Grafana integration

---

# Future Improvements

Potential future extensions:

* AWS / Azure / GCP deployment
* Real telemetry ingestion pipelines
* Kafka-based streaming
* MLflow experiment tracking
* Prometheus + Grafana integration
* Alert notifications
* CI/CD pipelines
* Kubernetes deployment
* Real-time log ingestion
* Time-series database integration

---

# Project Goals

The main purpose of OpsPulse is to demonstrate:

* operational AI workflows,
* monitoring-oriented ML systems,
* deployment-aware AI engineering,
* and practical observability concepts

using a clean, modular, and interview-friendly architecture.

---
