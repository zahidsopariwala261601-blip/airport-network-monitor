# Security Policy

## Core Security Principles

1. **Read-Only Monitoring Only**
   - All network polling (SNMP, telemetry collectors, API endpoints) must remain strictly **read-only**.
   - Never implement or trigger configuration writes (`SNMP SET`, SSH config pushes, or state-mutating device commands).

2. **Zero Secrets in Git**
   - Never commit `.env`, `.pem`, `.key`, passwords, API tokens, or SNMP credentials.
   - Use `.env.example` with placeholder values only.

3. **No Sensitive Airport Data**
   - Never upload actual airport network inventories, floor plans, VLAN maps, or production IP addresses without explicit written authorization from the project owner.
   - Use RFC 5737 documentation/test IP ranges (e.g., `192.0.2.0/24`) and dummy devices in `storage/sample_devices.json`.

4. **No Production Side Effects**
   - Do not connect local development environments or CI/CD pipelines to live airport databases or production networks.
   - Automated deployments to airport production infrastructure are disabled by policy.

## Reporting a Vulnerability

If you discover a security vulnerability, exposed secret, or accidental sensitive data commit:
1. **Do not** open a public issue or share details in unencrypted channels.
2. Notify the project administrators immediately.
3. Rotate any potentially exposed credentials before cleaning or remediating.
