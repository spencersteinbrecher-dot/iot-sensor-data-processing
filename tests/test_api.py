import pytest

from fastapi.testclient import TestClient
from app import database
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        str(tmp_path / "test_sensor.db"),
    )

    with TestClient(app) as test_client:
        yield test_client


def normal_reading():
    return {
        "sensor_id": "SENSOR-001",
        "temperature": 25.5,
        "humidity": 55.0,
        "pressure": 1013.25,
    }


def abnormal_reading():
    return {
        "sensor_id": "SENSOR-001",
        "temperature": 65.0,
        "humidity": 90.0,
        "pressure": 1010.0,
    }


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_normal_reading(client):
    response = client.post(
        "/api/v1/readings", json=normal_reading()
    )
    assert response.status_code == 201
    assert response.json()["is_anomaly"] is False
    assert response.json()["anomaly_reason"] == ""


def test_create_abnormal_reading(client):
    response = client.post(
        "/api/v1/readings", json=abnormal_reading()
    )
    assert response.status_code == 201
    assert response.json()["is_anomaly"] is True
    assert "Temperature" in response.json()["anomaly_reason"]
    assert "Humidity" in response.json()["anomaly_reason"]


def test_list_readings(client):
    client.post("/api/v1/readings", json=normal_reading())
    client.post("/api/v1/readings", json=abnormal_reading())

    response = client.get("/api/v1/readings")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_sensor_readings(client):
    first = normal_reading()
    second = normal_reading()
    second["sensor_id"] = "SENSOR-002"

    client.post("/api/v1/readings", json=first)
    client.post("/api/v1/readings", json=second)

    response = client.get(
        "/api/v1/readings",
        params={"sensor_id": "SENSOR-001"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["sensor_id"] == "SENSOR-001"


def test_list_anomalies(client):
    client.post("/api/v1/readings", json=normal_reading())
    client.post("/api/v1/readings", json=abnormal_reading())

    response = client.get("/api/v1/anomalies")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["is_anomaly"] is True


def test_sensor_statistics(client):
    client.post("/api/v1/readings", json=normal_reading())
    client.post("/api/v1/readings", json=abnormal_reading())

    response = client.get(
        "/api/v1/sensors/SENSOR-001/statistics"
    )

    assert response.status_code == 200
    data = response.json()

    assert data["total_readings"] == 2
    assert data["anomaly_count"] == 1
    assert data["average_temperature"] == pytest.approx(45.25)
    assert data["average_humidity"] == pytest.approx(72.5)
    assert data["average_pressure"] == pytest.approx(1011.625)


def test_missing_sensor(client):
    response = client.get(
        "/api/v1/sensors/UNKNOWN/statistics"
    )
    assert response.status_code == 404


def test_invalid_sensor_data(client):
    reading = normal_reading()
    reading["humidity"] = 150

    response = client.post(
        "/api/v1/readings", json=reading
    )

    assert response.status_code == 422


def test_invalid_limit(client):
    response = client.get(
        "/api/v1/readings", params={"limit": 0}
    )
    assert response.status_code == 422
