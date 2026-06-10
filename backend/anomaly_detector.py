"""Anomaly detection for operational telemetry."""

from __future__ import annotations

import numpy as np
from sklearn.ensemble import IsolationForest


FEATURE_COLUMNS = [
    "cpu_usage",
    "memory_usage",
    "latency_ms",
    "error_rate",
    "request_count",
    "throughput",
    "temperature",
    "network_latency_ms",
]


def _is_rule_based_anomaly(record: dict) -> bool:
    return (
        record.get("cpu_usage", 0) > 85
        or record.get("memory_usage", 0) > 90
        or record.get("latency_ms", 0) > 700
        or record.get("error_rate", 0) > 0.12
        or record.get("temperature", 0) > 85
        or record.get("network_latency_ms", 0) > 350
    )


def _rule_score(record: dict) -> float:
    checks = [
        record.get("cpu_usage", 0) / 100,
        record.get("memory_usage", 0) / 100,
        record.get("latency_ms", 0) / 1200,
        record.get("error_rate", 0) / 0.25,
        record.get("temperature", 0) / 100,
        record.get("network_latency_ms", 0) / 500,
    ]
    return round(max(checks), 4)


def _to_feature_matrix(records: list[dict]) -> np.ndarray:
    return np.array(
        [[float(record.get(column, 0.0)) for column in FEATURE_COLUMNS] for record in records]
    )


def detect_anomalies(records: list[dict]) -> list[dict]:
    """Detect anomalies with IsolationForest and add simple anomaly fields.

    IsolationForest is used because it is unsupervised, works well for unknown
    operational patterns, and does not require labelled incident data. For tiny
    batches, a simple threshold fallback is easier to explain and more stable.
    """
    if not records:
        return []

    enriched_records = [record.copy() for record in records]

    if len(enriched_records) < 10:
        for record in enriched_records:
            is_anomaly = _is_rule_based_anomaly(record)
            record["is_anomaly"] = is_anomaly
            record["anomaly_score"] = _rule_score(record) if is_anomaly else 0.0
        return enriched_records

    feature_matrix = _to_feature_matrix(enriched_records)
    if np.allclose(feature_matrix.std(axis=0), 0):
        for record in enriched_records:
            is_anomaly = _is_rule_based_anomaly(record)
            record["is_anomaly"] = is_anomaly
            record["anomaly_score"] = _rule_score(record) if is_anomaly else 0.0
        return enriched_records

    model = IsolationForest(n_estimators=100, contamination="auto", random_state=42)
    predictions = model.fit_predict(feature_matrix)
    scores = -model.decision_function(feature_matrix)

    for record, prediction, score in zip(enriched_records, predictions, scores):
        rule_anomaly = _is_rule_based_anomaly(record)
        record["is_anomaly"] = bool(prediction == -1 or rule_anomaly)
        record["anomaly_score"] = round(float(max(score, _rule_score(record) if rule_anomaly else 0)), 4)

    return enriched_records
