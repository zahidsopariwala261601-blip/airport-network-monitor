"""Read-only FastAPI application for Airport Network Monitor."""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Airport Network Monitor API",
    version="0.1.0",
    description="Read-only telemetry API using dummy/sample data in development.",
)


class DeviceSummary(BaseModel):
    """Represents a monitored network device (dummy data in dev)."""

    device_id: str
    hostname: str
    zone: str
    status: str
    read_only: bool = True


DUMMY_DEVICES: list[DeviceSummary] = [
    DeviceSummary(
        device_id="DEV-SAMPLE-001",
        hostname="sw-core-sample-01",
        zone="LAB-ZONE-A",
        status="up",
    ),
    DeviceSummary(
        device_id="DEV-SAMPLE-002",
        hostname="ap-gate-sample-02",
        zone="LAB-ZONE-B",
        status="up",
    ),
]


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok", "mode": "read-only"}


@app.get("/api/v1/devices", response_model=list[DeviceSummary])
def list_devices() -> list[DeviceSummary]:
    """Return dummy sample network devices for development."""
    return DUMMY_DEVICES
