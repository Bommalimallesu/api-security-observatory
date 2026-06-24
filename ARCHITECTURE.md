# Architecture

## Project Name

API Security Observatory

## Purpose

API Security Observatory is a local Docker-based API security monitoring and active blocking lab.

The project demonstrates how an API gateway can protect backend APIs, enforce authentication, apply rate limiting, block suspicious payloads, collect logs and metrics, visualize security activity, and preserve evidence for reporting.

This is a local cybersecurity portfolio lab. It is not a production enterprise SOC platform.

---

## High-Level Architecture

```text
Client / curl / Browser / Burp / OWASP ZAP
        |
        v
Kong API Gateway
        |
        v
Flask API Service
```

Observability flow:

```text
Kong + API Container Logs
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
Kong Metrics Endpoint
        |
        v
Prometheus
        |
        v
Grafana
```

Evidence flow:

```text
curl / Burp / ZAP / Grafana / Docker Logs
        |
        v
10-EVIDENCE-VAULT
        |
        v
Compliance Reports / Documentation
```

---

## Main Components

| Component      | Container / Location     | Purpose                                                     |
| -------------- | ------------------------ | ----------------------------------------------------------- |
| Flask API      | `observatory-api`        | Backend API service                                         |
| Kong Gateway   | `observatory-kong`       | API gateway, authentication, rate limiting, active blocking |
| Grafana        | `observatory-grafana`    | Dashboard, alert rules, visualization                       |
| Loki           | `observatory-loki`       | Log storage                                                 |
| Prometheus     | `observatory-prometheus` | Metrics collection                                          |
| Promtail       | `observatory-promtail`   | Log collection agent                                        |
| Evidence Vault | `10-EVIDENCE-VAULT`      | Stores validation proof                                     |
| Reports        | `reports`                | Compliance-style reporting output                           |

---

## Service URLs

| Service              | URL                     | Purpose                          |
| -------------------- | ----------------------- | -------------------------------- |
| Kong Gateway         | `http://localhost:8000` | Public API entry point           |
| Kong Admin / Metrics | `http://localhost:8001` | Admin API and Prometheus metrics |
| Grafana              | `http://localhost:3000` | Dashboards and alert rules       |
| Prometheus           | `http://localhost:9090` | Metrics backend                  |
| Loki                 | `http://localhost:3100` | Log backend                      |

---

## Request Flow

A user, tester, Burp Suite, OWASP ZAP, or curl sends a request to Kong Gateway.

```text
Client
  |
  v
Kong Gateway
  |
  v
Security checks
  |
  +--> Allowed request --> Flask API
  |
  +--> Blocked request --> JSON block response + Kong log
```

Kong performs these checks before forwarding traffic:

* API key validation
* Rate limiting
* Active blocking policy
* Route matching
* Metrics exposure
* Security logging

---

## API Key Authentication

The API requires this header:

```text
apikey: observatory-demo-key
```

Valid authenticated request:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

Request without API key:

```cmd
curl http://localhost:8000/health
```

Expected response:

```json
{
  "message":"No API key found in request"
}
```

This validates the API2 Broken Authentication control in the local lab.

---

## Active Blocking Architecture

Kong Gateway contains active blocking logic that inspects request payloads and query strings.

Verified blocked payloads:

| Payload                     | Classification              | Expected Result |
| --------------------------- | --------------------------- | --------------- |
| `UNION`                     | SQL injection-style payload | Blocked         |
| `../../etc/passwd`          | Path traversal payload      | Blocked         |
| `<script>alert(1)</script>` | XSS-style payload           | Blocked         |

Expected blocked response:

```json
{"message":"Request blocked by API Security Observatory"}
```

Example validation command:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Kong log evidence:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

---

## Rate Limiting Architecture

Kong rate limiting is used to prevent repeated excessive API requests.

Expected behavior:

* First requests are allowed.
* After repeated requests, Kong returns a rate limit response.

Expected rate limit response:

```json
{
  "message":"API rate limit exceeded"
}
```

Rate limit test script:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

This validates API4 Unrestricted Resource Consumption protection in the local lab.

---

## Flask API Architecture

The Flask API provides simple endpoints used for validation.

| Endpoint          | Purpose                                                   |
| ----------------- | --------------------------------------------------------- |
| `/health`         | Health check endpoint                                     |
| `/api/echo`       | Echo endpoint used for request testing                    |
| `/api/risk-score` | Risk scoring endpoint for suspicious input classification |

Example risk-score request:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Known lab result:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

---

## Observability Architecture

The observability stack provides visibility into logs, metrics, dashboards, and alerts.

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

Grafana is used to view:

* Blocked attack feed
* API traffic activity
* Loki logs
* Prometheus metrics
* Alert rules
* 3-sigma anomaly detection concept

---

## Metrics Architecture

Kong exposes Prometheus-compatible metrics on:

```text
http://localhost:8001/metrics
```

Verified metric:

```text
kong_nginx_requests_total
```

Validation command:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

This proves Kong exposes metrics that Prometheus and Grafana can use.

---

## Alerting Architecture

Grafana alert rules were configured and exported.

Real exported alert rules include:

```text
CRITICAL - Active Attack Campaign
HIGH - API Traffic Spike
CRITICAL - Kong Gateway Down
API Traffic 3-Sigma Anomaly Detected
```

Alert rule export evidence:

```text
10-EVIDENCE-VAULT\grafana\grafana-alert-rules.json
```

Honest note:

The alert rule export proves that alert rules were configured/exported. It does not prove email delivery unless a real Grafana alert email was received.

---

## Security Validation Architecture

Security validation was performed using:

* curl
* Burp Suite
* OWASP ZAP
* OWASP API Top 10 validation script

Validation evidence is stored in:

```text
10-EVIDENCE-VAULT
```

Key validation categories:

| Area                             | Status                               |
| -------------------------------- | ------------------------------------ |
| API key enforcement              | Verified                             |
| Rate limiting                    | Verified                             |
| Active blocking                  | Verified                             |
| Burp Suite manual validation     | Verified with screenshots if present |
| OWASP ZAP validation             | Verified with screenshots if present |
| OWASP API Top 10 safe validation | Completed with honest limitations    |

---

## Evidence Architecture

Evidence is organized under:

```text
10-EVIDENCE-VAULT
```

Main evidence folders:

```text
docker
api
active-blocking
owasp-api-top10
burp
zap
grafana
```

Evidence types include:

* Docker status output
* API response output
* Kong blocker logs
* Prometheus metric proof
* Grafana alert rule export
* Grafana screenshots
* Burp Suite screenshots
* OWASP ZAP screenshots
* OWASP API Top 10 validation output

---

## Automation Architecture

Automation scripts are stored in:

```text
11-AUTOMATION-SCRIPTS
```

Scripts include:

```text
start-stack.cmd
stop-stack.cmd
rebuild-api.cmd
run-rate-limit-test.cmd
run-owasp-api-top10-tests.cmd
generate-compliance-report.cmd
```

Purpose:

* Start the lab stack
* Stop the lab stack
* Rebuild the API service
* Run rate-limit validation
* Run OWASP API Top 10 safe validation
* Generate compliance-style reports

---

## Diagram Assets

Architecture diagrams are stored in:

```text
14-ARCHITECTURE-ASSETS
```

Recommended files:

```text
14-ARCHITECTURE-ASSETS\diagrams\architecture-overview.png
14-ARCHITECTURE-ASSETS\diagrams\request-flow.png
14-ARCHITECTURE-ASSETS\diagrams\observability-pipeline.png
14-ARCHITECTURE-ASSETS\diagrams\security-validation-flow.png
14-ARCHITECTURE-ASSETS\diagrams\evidence-flow.png
```

Editable Draw.io files may be stored in:

```text
14-ARCHITECTURE-ASSETS\drawio
```

---

## Architecture Strengths

The strongest verified parts of this architecture are:

* API traffic routed through Kong Gateway
* API key authentication enforced
* Rate limiting triggered
* Active blocking confirmed
* Kong blocker logs captured
* Prometheus metrics exposed
* Grafana dashboard and alert rule export created
* Burp Suite and OWASP ZAP validation performed
* Evidence vault organized
* Compliance report generated
* SOC-style runbooks documented

---

## Architecture Limitations

This project has clear limitations:

* Runs locally, not in production
* Uses static demo API key
* Active blocking is pattern-based
* OWASP API Top 10 validation is partial and safe
* Some evidence is collected manually through screenshots
* Grafana alert delivery is not proven unless real email delivery is verified
* 3-sigma anomaly detection is demonstrational
* No enterprise SIEM integration yet

---

## Honest Architecture Summary

API Security Observatory is a local Docker-based API security observability lab.

It demonstrates how gateway security controls, API validation, logging, metrics, dashboards, alerting configuration, evidence collection, and reporting can work together in a defensive cybersecurity project.

It should be described as:

```text
Portfolio-grade local API security observability and active blocking lab.
```

It should not be described as:

```text
Production enterprise SOC platform.
```

