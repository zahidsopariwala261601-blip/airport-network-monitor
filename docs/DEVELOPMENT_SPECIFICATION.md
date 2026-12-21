# Development Specification — Airport Network Monitor

## 1. Objective
Provide a centralized, **read-only** network monitoring dashboard for airport IT/network operations teams, enabling real-time visibility into device health, link status, and threshold alerts without risking configuration changes to live infrastructure.

## 2. System Boundaries & Constraints
- **Read-Only Guarantee:** All collectors and APIs must only read telemetry (SNMP GET / read-only probes). Write operations to network gear are strictly out of scope.
- **Data Isolation:** Development and CI environments use dummy devices (`storage/sample_devices.json`) and RFC 5737 test IP ranges (`192.0.2.0/24`).
- **No Auto-Deploy to Production:** CI/CD validates code quality, tests, and security; production releases require explicit manual approval.

## 3. Component Architecture
- **Frontend (`frontend/`):** React + TypeScript + Vite SPA consuming `/api/v1/*`.
- **Backend (`backend/`):** Python + FastAPI service exposing read-only REST endpoints and polling workers.
- **Infrastructure (`infra/`):** Containerized local development setup via Docker Compose.
- **Testing (`tests/`):** Automated unit, integration, and acceptance test suites.

## 4. Multi-Engineer Collaboration
- Engineers develop independently on `feature/*` or `bugfix/*` branches off `develop`.
- All changes are integrated via Pull Requests with automated CI validation and peer review.
