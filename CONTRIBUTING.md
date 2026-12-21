# Contributing to Airport Network Monitor

Thank you for contributing to **Airport Network Monitor**. To keep the codebase secure, stable, and easy to review across a multi-engineer team, follow this workflow for every change.

## Engineer Workflow

All engineers must work on their own branches—never push directly to `main`.

1. **Clone the repository**
   ```bash
   git clone https://github.com/zahidsopariwala261601-blip/airport-network-monitor.git
   cd airport-network-monitor
   ```

2. **Create a feature branch from `develop`**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/module-name
   ```
   *(Use `bugfix/issue-name` for bug fixes or `hotfix/critical-fix` from `main` for urgent production fixes.)*

3. **Develop and test locally**
   - Use only dummy devices and sample data in `storage/sample_devices.json`.
   - Run frontend checks (`npm run lint`, `npm run build`) and backend checks (`ruff check`, `pytest`).

4. **Stage and commit your changes**
   ```bash
   git add .
   git commit -m "feat(scope): concise description of change"
   ```

5. **Push your branch to GitHub**
   ```bash
   git push -u origin feature/module-name
   ```

6. **Pull Request → Review → Merge**
   - Open a Pull Request targeting `develop` (or `main` for release/hotfix PRs).
   - Ensure all GitHub Actions CI checks pass.
   - Request at least **one peer review** (mandatory for `main`).
   - Resolve review comments and merge via Pull Request.

## Security & Data Hygiene Checklist

Before pushing or opening a PR, verify:
- [ ] No `.env` files, passwords, API keys, or SNMP community/auth credentials are staged.
- [ ] No real airport IP maps, floor plans, or device inventories are included.
- [ ] All monitoring endpoints and pollers remain **strictly read-only**.
- [ ] No destructive Git operations (`git push --force` on shared branches, history rewrites) were used.
