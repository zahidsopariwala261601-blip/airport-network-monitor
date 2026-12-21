# Development Guidelines

## Tech Stack

- **Frontend:** React 19, TypeScript, Vite, ESLint
- **Backend:** Python 3.11+, FastAPI, Pydantic, Ruff, Pytest
- **Infrastructure:** Docker, Docker Compose (local development only)

## Coding Standards

### Frontend (`frontend/`)
- Enable TypeScript `strict` mode; avoid `any`.
- Run `npm run lint` and `npm run build` before pushing.
- Keep API base URLs configurable via `VITE_API_BASE_URL`.

### Backend (`backend/`)
- Add type annotations to all functions and endpoints.
- Use Pydantic models for request/response schemas.
- Run `ruff check` and `pytest` before pushing.
- Enforce read-only behavior in all monitoring services and API routes.

### Testing (`tests/`)
- `tests/unit/` — Pure unit tests for business logic and models.
- `tests/integration/` — FastAPI `TestClient` tests using dummy/sample data.
- `tests/acceptance/` — End-to-end validation checklists against lab fixtures.

## CI/CD Gates

Every Pull Request targeting `main` or `develop` triggers GitHub Actions to:
1. Install frontend dependencies and run lint + TypeScript/Vite build.
2. Install Python dependencies and run `ruff` lint + `pytest` test suite.
3. Run dependency and security audits (`npm audit`, `pip-audit`).

Pull Requests cannot be merged into `main` until CI checks pass and at least one reviewer approves.
