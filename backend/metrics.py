"""Simple app metrics and dashboard summaries."""

from __future__ import annotations

import time
from collections import Counter
from datetime import datetime, timezone


APP_START_TIME = time.time()
TOTAL_RECORDS = 0
TOTAL_INCIDENTS = 0
TOTAL_API_REQUESTS = 0
LAST_ANALYSIS_TIME: str | None = None
CRITICAL_INCIDENTS = 0
HIGH_INCIDENTS = 0
AVERAGE_LATENCY_MS = 0.0
AVERAGE_ERROR_RATE = 0.0


def get_uptime_seconds() -> float:
    return round(time.time() - APP_START_TIME, 2)


def increment_request_count() -> None:
    global TOTAL_API_REQUESTS
    TOTAL_API_REQUESTS += 1


def _average(records: list[dict], field: str) -> float:
    if not records:
        return 0.0
    return round(sum(float(record.get(field, 0.0)) for record in records) / len(records), 3)


def update_metrics(records: list[dict], incidents: list[dict]) -> None:
    global TOTAL_RECORDS
    global TOTAL_INCIDENTS
    global LAST_ANALYSIS_TIME
    global CRITICAL_INCIDENTS
    global HIGH_INCIDENTS
    global AVERAGE_LATENCY_MS
    global AVERAGE_ERROR_RATE

    severity_counts = Counter(incident.get("severity", "Unknown") for incident in incidents)
    TOTAL_RECORDS = len(records)
    TOTAL_INCIDENTS = len(incidents)
    CRITICAL_INCIDENTS = severity_counts.get("Critical", 0)
    HIGH_INCIDENTS = severity_counts.get("High", 0)
    AVERAGE_LATENCY_MS = _average(records, "latency_ms")
    AVERAGE_ERROR_RATE = _average(records, "error_rate")
    LAST_ANALYSIS_TIME = datetime.now(timezone.utc).isoformat()


def get_metrics_text() -> str:
    lines = [
        f"opspulse_uptime_seconds {get_uptime_seconds()}",
        f"opspulse_total_records {TOTAL_RECORDS}",
        f"opspulse_total_incidents {TOTAL_INCIDENTS}",
        f"opspulse_critical_incidents {CRITICAL_INCIDENTS}",
        f"opspulse_high_incidents {HIGH_INCIDENTS}",
        f"opspulse_average_latency_ms {AVERAGE_LATENCY_MS}",
        f"opspulse_average_error_rate {AVERAGE_ERROR_RATE}",
        f"opspulse_total_api_requests {TOTAL_API_REQUESTS}",
    ]
    return "\n".join(lines) + "\n"


def get_dashboard_summary(records: list[dict], incidents: list[dict]) -> dict:
    severity_counts = Counter(incident.get("severity", "Unknown") for incident in incidents)
    service_counts = Counter(incident.get("service_name", "unknown") for incident in incidents)

    return {
        "total_records": len(records),
        "total_incidents": len(incidents),
        "severity_counts": dict(severity_counts),
        "critical_incidents": severity_counts.get("Critical", 0),
        "high_incidents": severity_counts.get("High", 0),
        "avg_cpu": _average(records, "cpu_usage"),
        "avg_memory": _average(records, "memory_usage"),
        "avg_latency": _average(records, "latency_ms"),
        "avg_error_rate": _average(records, "error_rate"),
        "top_service_by_incidents": service_counts.most_common(1)[0][0] if service_counts else None,
        "last_updated": datetime.now(timezone.utc).isoformat(),
    }
