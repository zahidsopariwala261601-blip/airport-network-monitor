"""Integration tests for read-only FastAPI endpoints."""

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_get_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "mode": "read-only"}


def test_get_devices_returns_sample_data() -> None:
    response = client.get("/api/v1/devices")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert data[0]["device_id"].startswith("DEV-SAMPLE-")
