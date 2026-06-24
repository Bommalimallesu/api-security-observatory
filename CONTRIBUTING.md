# Contributing Guide

## Project

API Security Observatory

## Purpose

Thank you for your interest in contributing to API Security Observatory.

This project is a local Docker-based API security observability and active blocking lab. It is designed for cybersecurity learning, portfolio demonstration, and defensive security validation.

The project focuses on:

* API security
* Kong Gateway protection
* API key enforcement
* Rate limiting
* Active blocking
* OWASP API Top 10 safe validation
* Prometheus metrics
* Grafana dashboards
* Loki logs
* Burp Suite validation
* OWASP ZAP validation
* Evidence collection
* Compliance-style reporting
* SOC-style runbooks

This is not a production SOC platform.

---

## Contribution Scope

Contributions should support defensive cybersecurity learning and local lab improvement.

Good contribution areas include:

* Documentation improvements
* Setup guide improvements
* Troubleshooting updates
* Safer validation scripts
* Better Grafana dashboard panels
* Better alert rule documentation
* Improved evidence collection scripts
* More realistic but safe test cases
* More clear architecture diagrams
* Improved runbooks
* Safer OWASP API Top 10 validation coverage

---

## Defensive-Only Rule

This project is strictly for defensive, educational, and local lab use.

Do not contribute:

* Real exploit code for unauthorized targets
* Malware
* Credential theft logic
* Persistence logic
* Evasion logic
* Public target scanning automation
* Destructive payloads
* Instructions for attacking real systems

All testing should remain limited to:

```text
http://localhost
```

or another explicitly authorized local lab environment.

---

## Local Development Setup

Clone or open the project folder:

```cmd
cd /d D:\api-security-observatory-
```

Start the stack:

```cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
```

Or manually:

```cmd
docker compose up -d
```

Check container status:

```cmd
docker compose ps
```

Expected services:

```text
observatory-api
observatory-kong
observatory-grafana
observatory-loki
observatory-prometheus
observatory-promtail
```

---

## Health Check

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

---

## Validation Before Submitting Changes

Before submitting changes, run these checks.

### 1. API Health Check

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected:

```json
{"status":"healthy"}
```

### 2. Missing API Key Check

```cmd
curl http://localhost:8000/health
```

Expected:

```json
{
  "message":"No API key found in request"
}
```

### 3. Active Blocking Check

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

### 4. Kong Blocker Log Check

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

Expected examples:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

### 5. Prometheus Metric Check

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected metric:

```text
kong_nginx_requests_total
```

---

## Documentation Standards

When updating documentation:

* Be honest about what is verified.
* Do not exaggerate the project as production-ready.
* Use clear commands.
* Mention exact file paths.
* Keep explanations beginner-friendly.
* Separate verified controls from simulated or documented controls.
* Do not claim email alert delivery unless a real email alert was received.
* Do not claim full OWASP API Top 10 production coverage.

Recommended wording:

```text
Portfolio-grade local API security observability and active blocking lab.
```

Avoid wording like:

```text
Production enterprise SOC platform.
```

---

## Evidence Standards

Evidence should be stored in:

```text
10-EVIDENCE-VAULT\
```

Evidence should be real.

Acceptable evidence:

* Command output files
* Docker status files
* API response files
* Kong blocker logs
* Burp screenshots
* OWASP ZAP screenshots
* Grafana screenshots
* Prometheus metric proof
* Grafana alert rule exports
* Compliance report outputs

Do not add fake screenshots or fake command outputs.

---

## Script Standards

Automation scripts are stored in:

```text
11-AUTOMATION-SCRIPTS\
```

Script guidelines:

* Use safe localhost-only tests.
* Use clear section headers.
* Avoid destructive actions.
* Save evidence into the correct evidence folder when needed.
* Use `curl -s` when cleaner output is required.
* Include honest notes for simulated validations.

Example safe target:

```text
http://localhost:8000
```

---

## Grafana and Alerting Contributions

Grafana contributions may include:

* Improved dashboard panels
* Better Loki queries
* Better Prometheus queries
* Alert rule documentation
* Alert rule exports
* Screenshot guidance

Honest alerting rule:

```text
Grafana alert rules were configured and exported.
```

Only say this if true:

```text
Email alert delivery was verified.
```

Email delivery should only be marked verified if a real Grafana email alert was received.

---

## OWASP API Top 10 Contributions

OWASP API Top 10 contributions must remain safe.

Verified controls currently include:

* API2 Broken Authentication
* API4 Unrestricted Resource Consumption
* Active blocking for UNION, path traversal, and XSS-style payloads

Other categories may be simulated or documented unless safe local test endpoints are added.

Do not claim full production-grade OWASP API Top 10 coverage.

---

## Branch Naming

Recommended branch names:

```text
docs/update-setup-guide
docs/add-runbook
feature/add-safe-test-case
fix/update-kong-config
evidence/update-validation-output
grafana/update-dashboard
```

---

## Commit Message Style

Use clear commit messages.

Examples:

```text
docs: update setup guide
docs: add incident triage runbook
fix: correct OWASP validation script output
feat: add safe rate limit test script
evidence: add Grafana alert rule export
```

---

## Pull Request Checklist

Before submitting a pull request, confirm:

* The Docker stack starts successfully.
* API health check works.
* Missing API key is blocked.
* Active blocking still works.
* Kong blocker logs are visible.
* Documentation is honest and accurate.
* Evidence files are real.
* No offensive or unsafe content is added.
* No secrets are committed.
* No private tokens or passwords are committed.

---

## Files Not to Commit

Do not commit:

* Real secrets
* Private API keys
* Passwords
* Personal tokens
* Local machine credentials
* Unrelated cache files
* Temporary system files
* Fake screenshots
* Large unnecessary Docker artifacts

Use `.gitignore` to exclude unnecessary files.

---

## Security Disclosure

This project is a local lab. If you find a security issue in the project configuration or documentation, document it clearly and safely.

Do not test against systems you do not own or do not have permission to test.

---

## Code of Conduct

Be respectful and professional.

Contributions should help make the project:

* Safer
* Clearer
* More accurate
* Easier to run
* Easier to explain
* More useful for cybersecurity learning

---

## Final Note

API Security Observatory is intended to demonstrate practical defensive security engineering.

Good contributions should improve the lab while keeping it honest, safe, and educational.

