"""Unit tests for Airport Network Monitor health and read-only guarantees."""

from app.main import DUMMY_DEVICES, health_check


def test_health_check_returns_read_only() -> None:
    result = health_check()
    assert result["status"] == "ok"
    assert result["mode"] == "read-only"


def test_dummy_devices_are_read_only() -> None:
    assert len(DUMMY_DEVICES) >= 1
    assert all(device.read_only is True for device in DUMMY_DEVICES)
