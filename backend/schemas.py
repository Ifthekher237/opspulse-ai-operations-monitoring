"""Pydantic response models used by the API."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel


class TelemetryRecord(BaseModel):
    timestamp: str
    service_name: str
    cpu_usage: float
    memory_usage: float
    latency_ms: float
    error_rate: float
    request_count: int
    throughput: float
    temperature: float
    network_latency_ms: float
    is_anomaly: Optional[bool] = None
    anomaly_score: Optional[float] = None


class IncidentRecord(BaseModel):
    timestamp: str
    service_name: str
    cpu_usage: float
    memory_usage: float
    latency_ms: float
    error_rate: float
    anomaly_score: float
    severity: str
    likely_cause: str
    recommended_action: str


class HealthResponse(BaseModel):
    status: str
    backend: str
    redis: str
    uptime_seconds: float


class AnalysisResponse(BaseModel):
    total_records: int
    anomaly_count: int
    severity_counts: dict[str, int]
    incidents: list[IncidentRecord]
    summary: str
