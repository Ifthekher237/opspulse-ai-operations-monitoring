from backend.anomaly_detector import detect_anomalies


def normal_record(index: int = 0) -> dict:
    return {
        "timestamp": f"2026-01-01T00:00:{index:02d}+00:00",
        "service_name": "api-gateway",
        "cpu_usage": 42.0,
        "memory_usage": 55.0,
        "latency_ms": 160.0,
        "error_rate": 0.01,
        "request_count": 600,
        "throughput": 350.0,
        "temperature": 58.0,
        "network_latency_ms": 70.0,
    }


def test_empty_records_returns_empty():
    assert detect_anomalies([]) == []


def test_obvious_anomaly_is_detected():
    record = normal_record()
    record["cpu_usage"] = 99.0
    record["error_rate"] = 0.25

    detected = detect_anomalies([record])

    assert detected[0]["is_anomaly"] is True
    assert detected[0]["anomaly_score"] > 0


def test_normal_records_do_not_all_become_anomalies():
    records = [normal_record(index) for index in range(20)]

    detected = detect_anomalies(records)
    anomaly_count = sum(1 for record in detected if record["is_anomaly"])

    assert anomaly_count < len(records)
