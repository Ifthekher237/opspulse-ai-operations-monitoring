"""Rule-based incident severity scoring."""

from __future__ import annotations


def _severity(record: dict) -> str:
    if (
        record.get("error_rate", 0) >= 0.20
        or record.get("latency_ms", 0) >= 1200
        or record.get("cpu_usage", 0) >= 97
        or record.get("temperature", 0) >= 95
    ):
        return "Critical"

    if (
        record.get("error_rate", 0) >= 0.12
        or record.get("latency_ms", 0) >= 800
        or record.get("cpu_usage", 0) >= 90
        or record.get("memory_usage", 0) >= 92
    ):
        return "High"

    if (
        record.get("latency_ms", 0) >= 500
        or record.get("cpu_usage", 0) >= 80
        or record.get("memory_usage", 0) >= 85
        or record.get("network_latency_ms", 0) >= 300
    ):
        return "Medium"

    return "Low"


def _likely_cause(record: dict) -> str:
    if record.get("error_rate", 0) >= 0.12:
        return "Error-rate anomaly"
    if record.get("latency_ms", 0) >= 500:
        return "Service latency spike"
    if record.get("cpu_usage", 0) >= 80:
        return "High CPU pressure"
    if record.get("memory_usage", 0) >= 85:
        return "Memory saturation"
    if record.get("network_latency_ms", 0) >= 300:
        return "Network degradation"
    if record.get("temperature", 0) >= 85:
        return "Thermal risk"
    return "Mixed operational anomaly"


def _recommended_action(cause: str) -> str:
    actions = {
        "High CPU pressure": "Check autoscaling and resource allocation.",
        "Memory saturation": "Check autoscaling and resource allocation.",
        "Network degradation": "Review upstream dependency health.",
        "Service latency spike": "Inspect service logs and recent deployments.",
        "Error-rate anomaly": "Investigate error traces and failed requests.",
        "Thermal risk": "Monitor closely and escalate if trend continues.",
        "Mixed operational anomaly": "Inspect service logs and recent deployments.",
    }
    return actions.get(cause, "Monitor closely and escalate if trend continues.")


def score_incident(record: dict) -> dict:
    """Convert one anomalous telemetry record into an incident record."""
    if not record.get("is_anomaly", False):
        return {}

    cause = _likely_cause(record)
    incident = {
        "timestamp": record.get("timestamp"),
        "service_name": record.get("service_name"),
        "cpu_usage": record.get("cpu_usage"),
        "memory_usage": record.get("memory_usage"),
        "latency_ms": record.get("latency_ms"),
        "error_rate": record.get("error_rate"),
        "anomaly_score": record.get("anomaly_score", 0.0),
        "severity": _severity(record),
        "likely_cause": cause,
        "recommended_action": _recommended_action(cause),
    }
    return incident
