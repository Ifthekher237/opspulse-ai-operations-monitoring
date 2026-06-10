from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_health_returns_200():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_returns_project_name():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["project"] == "OpsPulse"


def test_generate_returns_records():
    response = client.get("/generate", params={"n": 5, "anomaly_rate": 0.1})
    body = response.json()

    assert response.status_code == 200
    assert body["count"] == 5
    assert len(body["records"]) == 5
