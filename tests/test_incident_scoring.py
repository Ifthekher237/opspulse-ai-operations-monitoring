from backend.incident_scoring import score_incident


def anomaly_record(**overrides) -> dict:
    record = {
        "timestamp": "2026-01-01T00:00:00+00:00",
        "service_name": "payment-service",
        "cpu_usage": 50.0,
        "memory_usage": 60.0,
        "latency_ms": 200.0,
        "error_rate": 0.01,
        "request_count": 500,
        "throughput": 250.0,
        "temperature": 60.0,
        "network_latency_ms": 80.0,
        "is_anomaly": True,
        "anomaly_score": 0.9,
    }
    record.update(overrides)
    return record


def test_critical_severity():
    incident = score_incident(anomaly_record(error_rate=0.22))
    assert incident["severity"] == "Critical"


def test_high_severity():
    incident = score_incident(anomaly_record(cpu_usage=92.0))
    assert incident["severity"] == "High"


def test_medium_severity():
    incident = score_incident(anomaly_record(network_latency_ms=320.0))
    assert incident["severity"] == "Medium"


def test_likely_cause_exists():
    incident = score_incident(anomaly_record(memory_usage=94.0))
    assert incident["likely_cause"]


def test_recommended_action_exists():
    incident = score_incident(anomaly_record(latency_ms=900.0))
    assert incident["recommended_action"]
