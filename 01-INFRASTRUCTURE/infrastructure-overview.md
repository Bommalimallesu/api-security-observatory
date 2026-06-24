# Infrastructure Overview

## Project Name

**API Security Observatory**

## Purpose of the Infrastructure

The infrastructure for this project was built to support an educational blue-team API security monitoring platform. The goal of the infrastructure is to run an API gateway, backend API service, telemetry pipeline, metrics collection, log aggregation, dashboards, alerting, and reporting components inside a local Docker-based lab environment.

This infrastructure supports the following security functions:

* API traffic routing through Kong Gateway
* API key authentication
* API rate limiting
* Active blocking of malicious API payloads
* Backend API request handling through Flask
* API risk scoring
* OWASP API Top 10 detection mapping
* Structured JSON security logging
* Container log collection
* Centralized log storage
* Metrics collection
* Grafana dashboard visualization
* 3-Sigma anomaly detection using Prometheus metrics
* Compliance-style report generation
* Burp Suite and OWASP ZAP validation

---

## Deployment Model

The project was deployed using **Docker Compose** on a Windows host system.

The infrastructure runs locally and exposes services through localhost ports.

This project was not deployed to Kubernetes, Minikube, AWS, Azure, or any public cloud environment. Those are future improvement options, not part of the current completed implementation.

---

## Host Environment

The project was built and tested on a Windows system using Docker Desktop.

Verified local project path:

```text
D:\api-security-observatory-
```

The working Docker Compose stack runs from this project directory.

---

## Core Infrastructure Components

The infrastructure contains the following running services:

| Service Name             | Component         | Purpose                                                                                 |
| ------------------------ | ----------------- | --------------------------------------------------------------------------------------- |
| `observatory-api`        | Flask API service | Backend API, health endpoint, echo endpoint, risk scoring endpoint, JSON security logs  |
| `observatory-kong`       | Kong API Gateway  | API routing, API key authentication, rate limiting, active blocking, Prometheus metrics |
| `observatory-grafana`    | Grafana           | Security dashboards, alert rules, anomaly status panels                                 |
| `observatory-loki`       | Loki              | Centralized log storage                                                                 |
| `observatory-promtail`   | Promtail          | Collects Docker container logs and sends them to Loki                                   |
| `observatory-prometheus` | Prometheus        | Scrapes Kong metrics and supports 3-Sigma anomaly detection                             |

---

## Service Port Mapping

| Component            |      Local Port | Purpose                                                                    |
| -------------------- | --------------: | -------------------------------------------------------------------------- |
| Kong Proxy           |          `8000` | Main API gateway endpoint used by clients, curl, Burp Suite, and OWASP ZAP |
| Kong Admin / Metrics |          `8001` | Kong admin/metrics endpoint used for Prometheus scraping                   |
| Grafana              |          `3000` | Security dashboards and alerting UI                                        |
| Loki                 |          `3100` | Log storage API                                                            |
| Prometheus           |          `9090` | Metrics query UI                                                           |
| Flask API            | Internal `5000` | Backend API container port, reached through Kong                           |

The backend Flask API is not directly exposed as the main external entry point. Normal API traffic flows through Kong Gateway on port `8000`.

---

## High-Level Request Flow

The API request flow is:

```text
Client / Tester / Burp / ZAP
        v
Kong API Gateway :8000
        v
Authentication / Rate Limiting / Active Blocking
        v
Flask API Service :5000
        v
Risk Scoring Engine
        v
Structured JSON Logs
```

Kong performs gateway-level security controls before requests reach the Flask API.

---

## Telemetry Flow

The telemetry flow is:

```text
Docker Container Logs
        v
Promtail
        v
Loki
        v
Grafana
```

This allows blocked attacks, risk scoring events, and API activity to be searched and visualized in Grafana.

---

## Metrics Flow

The metrics flow is:

```text
Kong Metrics Endpoint :8001/metrics
        v
Prometheus
        v
Grafana
        v
3-Sigma Anomaly Detection Panel
```

Prometheus scrapes Kong metrics and Grafana uses those metrics to calculate request traffic trends and anomaly thresholds.

The verified Kong metric used for anomaly detection is:

```promql
kong_nginx_requests_total
```

---

## Security Controls Implemented in Infrastructure

### 1. Kong Gateway Routing

Kong routes traffic from:

```text
http://localhost:8000
```

to the backend Flask API service.

Verified endpoint:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected successful response:

```json
{"status":"healthy"}
```

---

### 2. API Key Authentication

Kong API key authentication is enabled.

Verified behavior:

| Request                    | Result  |
| -------------------------- | ------- |
| Request without API key    | Blocked |
| Request with valid API key | Allowed |

Verified failure test:

```cmd
curl http://localhost:8000/health
```

Observed result:

```json
{
  "message":"No API key found in request"
}
```

Verified success test:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Observed result:

```json
{"status":"healthy"}
```

---

### 3. Rate Limiting

Kong rate limiting is enabled.

Repeated requests to `/health` eventually return:

```json
{
  "message":"API rate limit exceeded"
}
```

This confirms the API gateway can limit request volume and reduce abuse.

---

### 4. Active Blocking

Kong active blocking is implemented using gateway-side logic.

The gateway blocks suspicious API payloads before they reach the Flask API.

Verified blocked payload examples:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Observed blocked response:

```json
{"message":"Request blocked by API Security Observatory"}
```

Kong logs confirmed blocker events such as:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
```

---

### 5. Backend API Service

The Flask API provides the following endpoints:

| Endpoint          | Purpose                                          |
| ----------------- | ------------------------------------------------ |
| `/`               | Root service check                               |
| `/health`         | Health check                                     |
| `/api/echo`       | Echo request details and include risk score      |
| `/api/risk-score` | Return API risk score and OWASP category mapping |
| `/metrics`        | Basic JSON development metrics                   |

---

### 6. API Risk Scoring

The backend includes a custom risk scoring engine in:

```text
api/risk_engine.py
```

The risk engine scores API requests from `0` to `100` and returns:

* `risk_score`
* `risk_level`
* `reasons`
* `owasp_categories`
* `timestamp`

Example verified risk test:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Observed result included:

```json
{
  "risk_score": 35,
  "risk_level": "MEDIUM",
  "owasp_categories": ["API8: Security Misconfiguration"]
}
```

---

### 7. OWASP API Top 10 Detection Support

The infrastructure supports API risk detection mapped to the OWASP API Top 10.

The following categories were verified using controlled local test payloads:

| OWASP API Category                                   | Verified |
| ---------------------------------------------------- | -------: |
| API1 Broken Object Level Authorization               |      Yes |
| API2 Broken Authentication                           |      Yes |
| API3 Broken Object Property Level Authorization      |      Yes |
| API4 Unrestricted Resource Consumption               |      Yes |
| API5 Broken Function Level Authorization             |      Yes |
| API6 Unrestricted Access to Sensitive Business Flows |      Yes |
| API7 Server Side Request Forgery                     |      Yes |
| API8 Security Misconfiguration                       |      Yes |
| API9 Improper Inventory Management                   |      Yes |
| API10 Unsafe Consumption of APIs                     |      Yes |

---

### 8. Security Headers

The Flask API was updated to add basic security headers to responses.

Implemented headers:

```text
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store
Pragma: no-cache
```

This hardening was added after OWASP ZAP identified missing security headers.

---

## Observability Stack

### Loki

Loki stores logs received from Promtail.

Verified readiness:

```cmd
curl http://localhost:3100/ready
```

Final observed result:

```text
ready
```

During startup, Loki may briefly return:

```text
Ingester not ready: waiting for 15s after being ready
```

This is normal during initial startup.

---

### Promtail

Promtail collects Docker logs from project containers and forwards them to Loki.

The project uses Promtail to collect logs from:

* Flask API container
* Kong container
* Grafana container
* Loki container
* Prometheus container
* Promtail container

Promtail logs showed Docker targets being added successfully.

Some older Promtail warnings were observed during container restarts. These were related to old/dead containers and did not prevent current log collection.

---

### Prometheus

Prometheus collects metrics from Kong.

Verified metric:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Observed metric:

```text
kong_nginx_requests_total
```

This metric is used for API traffic monitoring and 3-Sigma anomaly detection.

---

### Grafana

Grafana is used for dashboards and alerting.

Implemented dashboard areas include:

* Blocked Attack Feed
* Top Attack Payloads
* API Risk Events Live
* OWASP API Top 10 Risk Mapping
* True 3-Sigma API Traffic Anomaly Detection
* 3-Sigma Anomaly Alert Status

---

## 3-Sigma Anomaly Detection

A 3-Sigma anomaly detection panel was implemented in Grafana using Prometheus metrics.

Current request rate query:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

3-Sigma threshold query:

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

Anomaly score query:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
-
(
  avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
  +
  3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
)
```

Meaning:

```text
Anomaly score <= 0 = Normal
Anomaly score > 0  = Anomaly Detected
```

---

## Security Validation Tools

The infrastructure was validated with:

* curl
* Burp Suite Community
* OWASP ZAP

Verified Burp Suite tests:

* `/health` returned `200 OK`
* `/api/echo?q=UNION` returned `403 Forbidden`
* `/api/risk-score?q=whoami` returned risk score output

Verified OWASP ZAP tests:

* `/health` returned healthy response
* `/api/echo` returned normal risk output
* `/api/echo?q=UNION` returned `403 Forbidden`
* `/api/risk-score?q=whoami` returned medium risk result
* Automated scan produced findings that led to security header hardening

---

## Compliance Reporting

A compliance-style reporting script exists at:

```text
reports/generate_report.py
```

Verified generated reports:

```text
reports/security-report.txt
reports/security-report.csv
```

The report generator was successfully executed and produced TXT and CSV report files.

---

## Current Infrastructure Status

Based on the final verification outputs, the following were working:

| Component                    |  Status |
| ---------------------------- | ------: |
| Docker Compose stack         | Working |
| Kong Gateway                 | Working |
| Flask API                    | Working |
| API key authentication       | Working |
| Rate limiting                | Working |
| Active blocking              | Working |
| Prometheus metrics           | Working |
| Loki readiness               | Working |
| Promtail log collection      | Working |
| Grafana dashboards           | Working |
| API risk scoring             | Working |
| OWASP API Top 10 detection   | Working |
| Burp Suite validation        | Working |
| OWASP ZAP validation         | Working |
| Compliance report generation | Working |

---

## Known Limitations

This infrastructure is a local educational lab. It is not a production deployment.

Current limitations:

* Flask is running with the development server.
* Authentication uses API key authentication, not OAuth2, JWT, or mTLS.
* Detection logic is pattern-based and educational.
* The stack is deployed using Docker Compose, not Kubernetes.
* Reports are basic TXT/CSV evidence reports.
* The project does not include a real database, user management system, or production identity provider.

These limitations are documented honestly and should be presented as future improvement areas.

---

## Future Infrastructure Improvements

Planned or recommended future improvements:

* Replace Flask development server with Gunicorn or Waitress.
* Add OAuth2 or JWT-based authentication.
* Add Kubernetes or Minikube deployment option.
* Add centralized SIEM integration.
* Add persistent Grafana dashboard provisioning.
* Add stronger production-grade secret management.
* Add CI/CD security testing pipeline.
* Add improved report generation with richer evidence mapping.
* Add more advanced behavioral anomaly detection.

---

## Summary

The infrastructure successfully supports an API security observability platform with gateway protection, risk scoring, OWASP API Top 10 detection, centralized logging, metrics, dashboards, anomaly detection, security validation, and compliance reporting.

This infrastructure is suitable for an advanced cybersecurity portfolio project and demonstrates practical blue-team API security engineering concepts in a local Docker-based environment.

