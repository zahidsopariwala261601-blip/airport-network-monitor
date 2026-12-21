# Airport Network Monitor

A secure, **read-only** network telemetry and health monitoring platform for airport infrastructure, built with a React + TypeScript + Vite frontend and a Python + FastAPI backend.

> **Security Notice:** This repository is private and strictly for authorized engineering collaboration. Never commit `.env` files, SNMP credentials, passwords, or real airport network inventories, floor plans, or IP maps. All local development and CI tests use dummy devices and sample data (`192.0.2.0/24` TEST-NET-1).

## Project Architecture

```text
airport-network-monitor/
├── .github/                  # GitHub Actions CI/CD workflows & PR templates
├── frontend/                 # React + TypeScript + Vite dashboard
├── backend/                  # Python + FastAPI read-only telemetry API
├── docs/                     # Technical specifications, API, DB, and branching docs
├── infra/                    # Dockerfiles and local-dev docker-compose.yml
├── tests/                    # Unit, integration, and acceptance tests
├── storage/                  # Local development assets only (sample_devices.json)
├── .env.example              # Safe environment variable template
├── .gitignore                # Python, Node.js, secrets, and storage ignore rules
├── CODE_OF_CONDUCT.md        # Team collaboration standards
├── CONTRIBUTING.md           # Engineer workflow and PR guidelines
└── SECURITY.md               # Security policy and data handling rules
```

## Quick Start (Local Development)

### 1. Clone & Create a Feature Branch

```bash
git clone https://github.com/zahidsopariwala261601-blip/airport-network-monitor.git
cd airport-network-monitor
git checkout develop
git checkout -b feature/module-name
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with **local/lab-only** values. Never use production airport credentials.

### 3. Run Frontend

```bash
cd frontend
npm ci
npm run dev
```

### 4. Run Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 5. Submit Changes

```bash
git add .
git commit -m "feat: describe your change"
git push -u origin feature/module-name
```

Open a Pull Request on GitHub targeting `develop` (or `main` for approved releases/hotfixes):
**Pull Request → Review → Merge.**

## Documentation Index

- [CONTRIBUTING.md](CONTRIBUTING.md) — Engineer workflow, PR checklist, and commit conventions
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — Team conduct and collaboration standards
- [SECURITY.md](SECURITY.md) — Credential, SNMP, and airport data protection rules
- [docs/BRANCHING_STRATEGY.md](docs/BRANCHING_STRATEGY.md) — Branching model (`main`, `develop`, `feature/*`, `bugfix/*`, `hotfix/*`)
- [docs/DEVELOPMENT_GUIDELINES.md](docs/DEVELOPMENT_GUIDELINES.md) — Coding standards, linting, testing, and CI rules
- [docs/DEVELOPMENT_SPECIFICATION.md](docs/DEVELOPMENT_SPECIFICATION.md) — System scope, architecture, and non-functional requirements
- [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) — Read-only REST API contract
- [docs/DATABASE_DESIGN.md](docs/DATABASE_DESIGN.md) — Relational schema for telemetry and device metadata
