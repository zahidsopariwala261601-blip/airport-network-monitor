# Branching Strategy

This repository follows a structured multi-engineer Git branching model to protect production stability while enabling parallel feature development.

## Branch Types

| Branch | Purpose | Base | Merge Target |
| :--- | :--- | :--- | :--- |
| `main` | Stable, production-ready code | — | — |
| `develop` | Integrated development branch | `main` | `main` (via Release PR) |
| `feature/*` | Individual engineer tasks (e.g., `feature/snmp-poller`) | `develop` | `develop` (via PR) |
| `bugfix/*` | Non-urgent bug fixes (e.g., `bugfix/chart-overflow`) | `develop` | `develop` (via PR) |
| `hotfix/*` | Urgent production corrections (e.g., `hotfix/health-timeout`) | `main` | `main` & `develop` (via PR) |

## Protection Rules

- **Direct pushes to `main` are prohibited.**
- **Pull Requests are required** for all merges into `main`.
- **At least 1 approving review** is required for production-bound changes (`main`).
- **All CI status checks must pass** before merging.
- **No destructive Git operations** (no `git push --force` on `main` or `develop`).

## Standard Engineer Commands

```bash
git clone https://github.com/zahidsopariwala261601-blip/airport-network-monitor.git
cd airport-network-monitor
git checkout develop
git checkout -b feature/module-name
git add .
git commit -m "feat: implement module"
git push -u origin feature/module-name
# Open Pull Request -> Review -> Merge
```
