"""Readable incident summaries for dashboard and API responses."""

from __future__ import annotations

from collections import Counter


def _main_signals(incidents: list[dict]) -> list[str]:
    signals = set()
    for incident in incidents:
        if incident.get("latency_ms", 0) >= 500:
            signals.add("latency spikes")
        if incident.get("cpu_usage", 0) >= 80:
            signals.add("CPU pressure")
        if incident.get("error_rate", 0) >= 0.12:
            signals.add("elevated error rates")
        if incident.get("memory_usage", 0) >= 85:
            signals.add("memory pressure")
        if incident.get("network_latency_ms", 0) >= 300:
            signals.add("network degradation")
    return sorted(signals) or ["mixed operational anomalies"]


def generate_summary(incidents: list[dict]) -> str:
    if not incidents:
        return (
            "OpsPulse did not detect active incidents. Continue monitoring latency, "
            "error rate, and resource usage for emerging changes."
        )

    severity_counts = Counter(incident["severity"] for incident in incidents)
    service_counts = Counter(incident["service_name"] for incident in incidents)
    top_service = service_counts.most_common(1)[0][0]
    signals = ", ".join(_main_signals(incidents)[:3])

    return (
        f"OpsPulse detected {len(incidents)} incidents. "
        f"{severity_counts.get('Critical', 0)} were Critical and "
        f"{severity_counts.get('High', 0)} were High severity. "
        f"Most incidents were linked to {top_service}. "
        f"Main signals include {signals}. "
        "Recommended next step: inspect service logs, recent deployments, and dependency health."
    )


def generate_ollama_summary_placeholder(incidents: list[dict]) -> str:
    """Optional future hook for local LLM summaries; disabled by default."""
    return generate_summary(incidents)
