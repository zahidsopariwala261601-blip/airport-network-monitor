## Summary
<!-- Describe what this PR changes and why. -->

## Branch & Type
- [ ] `feature/*`
- [ ] `bugfix/*`
- [ ] `hotfix/*`
- [ ] Documentation / CI update

## Security & Read-Only Checklist
- [ ] No `.env`, secrets, passwords, or SNMP credentials included
- [ ] No real airport network inventories, floor plans, or IP maps included
- [ ] Dummy/sample data used for tests and local fixtures
- [ ] All monitoring behavior remains strictly read-only

## Verification
- [ ] Frontend lint & build pass (`npm run lint && npm run build`)
- [ ] Backend lint & tests pass (`ruff check && pytest`)
