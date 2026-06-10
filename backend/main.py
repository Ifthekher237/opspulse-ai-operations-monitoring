"""FastAPI backend for OpsPulse."""

from __future__ import annotations

from collections import Counter

from fastapi import FastAPI, Query, Request, Response

from .anomaly_detector import detect_anomalies
from .config import DEFAULT_ANOMALY_RATE, DEFAULT_RECORD_COUNT, PROJECT_DESCRIPTION
from .incident_scoring import score_incident
from .incident_summary import generate_summary
from .metrics import (
    get_dashboard_summary,
    get_metrics_text,
    get_uptime_seconds,
    increment_request_count,
    update_metrics,
)
from .storage import (
    get_incidents,
    get_storage_status,
    get_telemetry,
    save_incidents,
    save_telemetry,
)
from .telemetry_generator import generate_telemetry


app = FastAPI(title="OpsPulse", description=PROJECT_DESCRIPTION, version="1.0.0")


@app.middleware("http")
async def count_api_requests(request: Request, call_next):
    increment_request_count()
    return await call_next(request)


def _incidents_from_records(records: list[dict]) -> tuple[list[dict], list[dict]]:
    analyzed_records = detect_anomalies(records)
    incidents = [
        incident
        for incident in (score_incident(record) for record in analyzed_records)
        if incident
    ]
    return analyzed_records, incidents


def _severity_counts(incidents: list[dict]) -> dict[str, int]:
    return dict(Counter(incident.get("severity", "Unknown") for incident in incidents))


@app.get("/")
def root() -> dict:
    return {
        "project": "OpsPulse",
        "description": "AI Operations Monitoring and Incident Intelligence Platform",
        "status": "running",
    }


@app.get("/health")
def health() -> dict:
    return {
        "status": "healthy",
        "backend": "running",
        "redis": get_storage_status(),
        "uptime_seconds": get_uptime_seconds(),
    }


@app.get("/generate")
def generate(
    n: int = Query(DEFAULT_RECORD_COUNT, ge=1, le=5000),
    anomaly_rate: float = Query(DEFAULT_ANOMALY_RATE, ge=0.0, le=1.0),
) -> dict:
    records = generate_telemetry(n=n, anomaly_rate=anomaly_rate)
    save_telemetry(records)
    save_incidents([])
    update_metrics(records, [])

    return {
        "records": records,
        "count": len(records),
        "anomaly_rate": anomaly_rate,
    }


@app.get("/telemetry")
def telemetry(limit: int = Query(200, ge=1, le=5000)) -> dict:
    records = get_telemetry(limit=limit)
    return {
        "records": records,
        "count": len(records),
        "storage": get_storage_status(),
    }


@app.get("/incidents")
def incidents(limit: int = Query(100, ge=1, le=5000)) -> dict:
    records = get_telemetry(limit=5000)
    analyzed_records, all_incidents = _incidents_from_records(records)
    save_telemetry(analyzed_records)
    save_incidents(all_incidents)
    update_metrics(analyzed_records, all_incidents)

    return {
        "incidents": all_incidents[-limit:],
        "count": min(len(all_incidents), limit),
        "severity_counts": _severity_counts(all_incidents),
    }


@app.get("/analyze")
def analyze() -> dict:
    records = get_telemetry(limit=5000)
    if not records:
        records = generate_telemetry(n=DEFAULT_RECORD_COUNT, anomaly_rate=DEFAULT_ANOMALY_RATE)

    analyzed_records, incidents = _incidents_from_records(records)
    save_telemetry(analyzed_records)
    save_incidents(incidents)
    update_metrics(analyzed_records, incidents)

    return {
        "total_records": len(analyzed_records),
        "anomaly_count": len(incidents),
        "severity_counts": _severity_counts(incidents),
        "incidents": incidents,
        "summary": generate_summary(incidents),
    }


@app.get("/metrics")
def metrics() -> Response:
    return Response(content=get_metrics_text(), media_type="text/plain")


@app.get("/dashboard-summary")
def dashboard_summary() -> dict:
    records = get_telemetry(limit=5000)
    incidents = get_incidents(limit=5000)
    return get_dashboard_summary(records, incidents)
