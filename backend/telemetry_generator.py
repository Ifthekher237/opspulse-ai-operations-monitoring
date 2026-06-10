"""Synthetic operational telemetry generation for OpsPulse."""

from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone


SERVICE_NAMES = [
    "auth-service",
    "payment-service",
    "api-gateway",
    "data-ingestion",
    "prediction-service",
    "notification-service",
]


def _round(value: float) -> float:
    return round(value, 3)


def _normal_record(timestamp: datetime) -> dict:
    return {
        "timestamp": timestamp.isoformat(),
        "service_name": random.choice(SERVICE_NAMES),
        "cpu_usage": _round(random.uniform(20, 65)),
        "memory_usage": _round(random.uniform(30, 75)),
        "latency_ms": _round(random.uniform(80, 300)),
        "error_rate": _round(random.uniform(0.0, 0.04)),
        "request_count": random.randint(100, 1500),
        "throughput": _round(random.uniform(50, 1000)),
        "temperature": _round(random.uniform(40, 70)),
        "network_latency_ms": _round(random.uniform(20, 120)),
    }


def _inject_anomaly(record: dict) -> dict:
    """Inject abnormal values that look like operational incidents."""
    anomaly_fields = random.sample(
        [
            "cpu_usage",
            "memory_usage",
            "latency_ms",
            "error_rate",
            "temperature",
            "network_latency_ms",
        ],
        k=random.randint(1, 3),
    )

    if "cpu_usage" in anomaly_fields:
        record["cpu_usage"] = _round(random.uniform(90, 100))
    if "memory_usage" in anomaly_fields:
        record["memory_usage"] = _round(random.uniform(90, 99))
    if "latency_ms" in anomaly_fields:
        record["latency_ms"] = _round(random.uniform(800, 1600))
    if "error_rate" in anomaly_fields:
        record["error_rate"] = _round(random.uniform(0.15, 0.35))
    if "temperature" in anomaly_fields:
        record["temperature"] = _round(random.uniform(85, 105))
    if "network_latency_ms" in anomaly_fields:
        record["network_latency_ms"] = _round(random.uniform(400, 900))

    return record


def generate_telemetry(n: int, anomaly_rate: float) -> list[dict]:
    """Generate synthetic service telemetry with optional anomalies.

    This is fake operational telemetry for a portfolio project. Normal records
    mimic common infrastructure metrics, while anomalous records simulate spikes
    that an operations team would want to investigate.
    """
    if n <= 0:
        return []

    anomaly_rate = max(0.0, min(anomaly_rate, 1.0))
    start_time = datetime.now(timezone.utc) - timedelta(seconds=n)
    records = []

    for index in range(n):
        timestamp = start_time + timedelta(seconds=index)
        record = _normal_record(timestamp)
        if random.random() < anomaly_rate:
            record = _inject_anomaly(record)
        records.append(record)

    return records
