# Database Design

The local development and staging database stores **read-only** telemetry snapshots and sanitized device metadata. Never connect local environments to production airport databases.

## Core Tables

### `devices`
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `UUID` | `PRIMARY KEY` | Internal unique identifier |
| `device_id` | `VARCHAR(64)` | `UNIQUE, NOT NULL` | Logical device code (e.g., `DEV-SAMPLE-001`) |
| `hostname` | `VARCHAR(128)` | `NOT NULL` | Sanitized hostname |
| `zone` | `VARCHAR(64)` | `NOT NULL` | Logical zone/lab identifier |
| `role` | `VARCHAR(32)` | `NOT NULL` | `core-switch`, `access-point`, `router` |
| `status` | `VARCHAR(16)` | `NOT NULL` | `up`, `degraded`, `down` |
| `read_only` | `BOOLEAN` | `DEFAULT TRUE` | Enforces read-only monitoring flag |
| `updated_at` | `TIMESTAMPTZ` | `NOT NULL` | Last poll timestamp |

### `telemetry_snapshots`
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `BIGSERIAL` | `PRIMARY KEY` | Snapshot sequence ID |
| `device_id` | `VARCHAR(64)` | `FK -> devices(device_id)` | Target device |
| `cpu_percent` | `NUMERIC(5,2)` | `CHECK (0..100)` | CPU utilization |
| `memory_percent` | `NUMERIC(5,2)` | `CHECK (0..100)` | Memory utilization |
| `latency_ms` | `NUMERIC(8,2)` | `>= 0` | Probe round-trip latency |
| `recorded_at` | `TIMESTAMPTZ` | `NOT NULL` | Observation timestamp |

### `alerts`
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `UUID` | `PRIMARY KEY` | Alert identifier |
| `device_id` | `VARCHAR(64)` | `FK -> devices(device_id)` | Affected device |
| `severity` | `VARCHAR(16)` | `NOT NULL` | `info`, `warning`, `critical` |
| `message` | `TEXT` | `NOT NULL` | Alert summary |
| `acknowledged` | `BOOLEAN` | `DEFAULT FALSE` | Operator acknowledgement |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL` | Alert trigger time |
