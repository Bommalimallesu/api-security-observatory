# Project Progress and Modifications

## Project Name

API Security Observatory

## Purpose

API Security Observatory is a local Docker-based cybersecurity portfolio project built to demonstrate API security monitoring, active blocking, observability, alerting, and evidence collection.

The project focuses on defensive blue-team security concepts such as:

* API gateway protection
* API key enforcement
* Active request blocking
* Rate limiting
* OWASP API Top 10 safe validation
* Prometheus metrics
* Grafana dashboards
* Loki log visibility
* Burp Suite validation
* OWASP ZAP validation
* Compliance-style reporting
* Evidence vault organization

This project is not a production security platform. It is a local educational lab designed for learning, GitHub demonstration, and interview explanation.

---

## High-Level Architecture

```text
Client / Browser / Burp / ZAP / curl
        |
        v
Kong API Gateway
        |
        v
Flask API Service
```

Observability components:

```text
Kong / API logs
        |
        v
Promtail
        |
        v
Loki
        |
        v
Grafana
```

Metrics flow:

```text
Kong metrics endpoint
        |
        v
Prometheus
        |
        v
Grafana
```

---

## Main Docker Services

The final lab stack includes:

| Service                  | Purpose                                                     |
| ------------------------ | ----------------------------------------------------------- |
| `observatory-api`        | Flask backend API                                           |
| `observatory-kong`       | API gateway, authentication, rate limiting, active blocking |
| `observatory-grafana`    | Dashboards and alert rules                                  |
| `observatory-loki`       | Log storage                                                 |
| `observatory-prometheus` | Metrics storage                                             |
| `observatory-promtail`   | Log collection agent                                        |

---

## Verified Working Endpoints

| Endpoint                                        | Purpose                       | Verified Result                     |
| ----------------------------------------------- | ----------------------------- | ----------------------------------- |
| `http://localhost:8000/health`                  | API health check through Kong | `{"status":"healthy"}` with API key |
| `http://localhost:8000/api/echo`                | Echo test endpoint            | Returns request details             |
| `http://localhost:8000/api/risk-score?q=whoami` | Risk-score validation         | Medium risk / API8-style result     |
| `http://localhost:8001/metrics`                 | Kong metrics endpoint         | Exposes `kong_nginx_requests_total` |

---

## Authentication Modification

API key authentication was enforced through Kong.

Required header:

```text
apikey: observatory-demo-key
```

Verified behavior:

| Test                    | Result                                     |
| ----------------------- | ------------------------------------------ |
| Request with API key    | Allowed                                    |
| Request without API key | Blocked with `No API key found in request` |

---

## Active Blocking Modification

Kong Gateway was configured with active blocking logic to detect and block suspicious request payloads.

Verified blocked payloads:

| Payload                     | Classification              | Result  |
| --------------------------- | --------------------------- | ------- |
| `UNION`                     | SQL injection-style payload | Blocked |
| `../../etc/passwd`          | Path traversal payload      | Blocked |
| `<script>alert(1)</script>` | XSS-style payload           | Blocked |

Expected blocked response:

```json
{"message":"Request blocked by API Security Observatory"}
```

Verified Kong blocker log examples:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

---

## Rate Limiting Modification

Kong rate limiting was added to control repeated API requests.

Verified behavior:

* Initial requests returned healthy responses.
* After repeated requests, Kong returned:

```json
{
  "message":"API rate limit exceeded"
}
```

This validates API4-style unrestricted resource consumption protection in the local lab.

---

## Risk Score Engine Modification

The Flask API includes a risk-score endpoint for security classification.

Example tested payload:

```text
whoami
```

Observed result during validation:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

This demonstrates simple API risk scoring for suspicious command-style input.

---

## Security Header Hardening

Security headers were added to API responses for better hardening.

Headers added:

```text
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store
Pragma: no-cache
```

OWASP ZAP still detected a server/version information disclosure finding:

```text
Server Leaks Version Information via "Server" HTTP Response Header Field
```

This is documented as a low-severity hardening finding, not a critical exploit.

---

## Grafana and Observability Progress

Grafana was configured for SOC-style API monitoring.

Completed observability items:

* Loki data source connected
* Prometheus metrics available
* Kong metrics exposed
* Dashboard created
* Blocked attack feed shown
* Alert rules exported
* Three-sigma anomaly panel documented/configured

Verified metric:

```text
kong_nginx_requests_total
```

Alert rules exported include:

```text
CRITICAL - Active Attack Campaign
HIGH - API Traffic Spike
CRITICAL - Kong Gateway Down
API Traffic 3-Sigma Anomaly Detected
```

Honest note: exported alert rules prove alert configuration. They do not prove email alert delivery unless a real email alert was received.

---

## Burp Suite Validation Progress

Burp Suite was used for manual HTTP validation.

Verified tests:

| Test                        | Result             |
| --------------------------- | ------------------ |
| Health check with API key   | 200 OK             |
| `UNION` payload             | 403 blocked        |
| Path traversal payload      | 403 blocked        |
| Risk-score `whoami` payload | Medium risk output |

Screenshots were stored in:

```text
10-EVIDENCE-VAULT\burp\
```

---

## OWASP ZAP Validation Progress

OWASP ZAP was used to validate API behavior and observe security findings.

Verified tests:

| Test                           | Result      |
| ------------------------------ | ----------- |
| Health check                   | 200 OK      |
| SQL injection-style payload    | 403 blocked |
| Path traversal payload         | 403 blocked |
| Risk score test                | 200 OK      |
| Server header disclosure alert | Observed    |

Screenshots and notes were stored in:

```text
10-EVIDENCE-VAULT\zap\
```

---

## OWASP API Top 10 Validation Progress

A safe validation script was created for OWASP API Top 10 coverage.

Verified controls:

* API2 Broken Authentication
* API4 Unrestricted Resource Consumption
* Active blocking for UNION, path traversal, and XSS-style payloads

Simulated or documented controls:

* API1 Broken Object Level Authorization
* API3 Broken Object Property Level Authorization
* API5 Broken Function Level Authorization
* API6 Sensitive Business Flows
* API7 Server Side Request Forgery
* API8 Security Misconfiguration
* API9 Improper Inventory Management
* API10 Unsafe Consumption of APIs

Evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\owasp-api-top10-validation-results.txt
```

Honest note: this validation does not prove full production-grade OWASP API Top 10 coverage.

---

## Compliance Reporting Progress

A compliance-style report generator was created inside the `reports` folder.

Generated files:

```text
09-COMPLIANCE-REPORTING\\security-report.txt
09-COMPLIANCE-REPORTING\\security-report.csv
```

Automation script:

```text
11-AUTOMATION-SCRIPTS\generate-compliance-report.cmd
```

The report summarizes validated controls and evidence status for the local lab.

---

## Evidence Vault Progress

The evidence vault was created to store proof from tools and commands.

Main evidence folder:

```text
10-EVIDENCE-VAULT\
```

Evidence categories:

```text
docker
api
active-blocking
owasp-api-top10
burp
zap
grafana
```

Evidence includes:

* Docker status
* API responses
* Kong blocker logs
* OWASP validation output
* Burp screenshots
* ZAP screenshots
* Grafana screenshots
* Prometheus metric proof
* Grafana alert rule export

---

## Automation Scripts Progress

Automation scripts were created under:

```text
11-AUTOMATION-SCRIPTS\
```

Scripts include:

```text
start-stack.cmd
stop-stack.cmd
rebuild-api.cmd
run-owasp-api-top10-tests.cmd
run-rate-limit-test.cmd
generate-compliance-report.cmd
```

These scripts support repeatable project operation and evidence generation.

---

## Operations Runbooks Progress

Operational runbooks were created under:

```text
12-OPERATIONS-RUNBOOKS\
```

Runbooks include:

```text
soc-analyst-runbook.md
incident-triage-runbook.md
blocked-attack-investigation.md
anomaly-alert-investigation.md
```

These explain how to operate the lab like a SOC analyst.

---

## Current Final Status

| Area                             | Status                            |
| -------------------------------- | --------------------------------- |
| Docker stack                     | Completed                         |
| Kong Gateway routing             | Completed                         |
| API key enforcement              | Completed                         |
| Active blocking                  | Completed                         |
| Rate limiting                    | Completed                         |
| Risk-score endpoint              | Completed                         |
| Prometheus metrics               | Completed                         |
| Grafana dashboard                | Completed                         |
| Grafana alert rules              | Completed/exported                |
| Burp validation                  | Completed                         |
| OWASP ZAP validation             | Completed                         |
| OWASP API Top 10 safe validation | Completed with honest limitations |
| Compliance report generation     | Completed                         |
| Evidence vault                   | Completed                         |
| Operations runbooks              | Completed                         |

---

## Honest Project Limitation

This project is a local Docker-based API security observability lab.

It should be described as:

```text
Portfolio-grade local API security observability and active blocking lab.
```

It should not be described as:

```text
Production enterprise SOC platform.
```

The project demonstrates practical security engineering thinking, but it does not replace production security controls, formal penetration testing, or enterprise compliance audits.

