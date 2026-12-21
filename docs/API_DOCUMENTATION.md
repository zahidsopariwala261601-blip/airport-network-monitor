# API Documentation

All endpoints in **Airport Network Monitor** are strictly **read-only** (`GET`). No state-mutating operations on network devices are exposed.

Base URL (local development): `http://localhost:8000`

## Endpoints

### `GET /health`
Returns service liveness and confirms read-only operating mode.

**Response `200 OK`:**
```json
{
  "status": "ok",
  "mode": "read-only"
}
```

### `GET /api/v1/devices`
Returns the list of monitored network devices (dummy/sample fixtures in development).

**Response `200 OK`:**
```json
[
  {
    "device_id": "DEV-SAMPLE-001",
    "hostname": "sw-core-sample-01",
    "zone": "LAB-ZONE-A",
    "status": "up",
    "read_only": true
  }
]
```

## Planned Endpoints (Phase 2)

- `GET /api/v1/devices/{device_id}` — Detailed device metadata and interface summary
- `GET /api/v1/devices/{device_id}/metrics` — Time-series CPU, memory, and link utilization
- `GET /api/v1/alerts` — Active read-only threshold alerts
