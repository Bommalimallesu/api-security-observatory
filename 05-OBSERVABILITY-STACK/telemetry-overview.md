# Telemetry Overview

## 1. Purpose

This document explains the telemetry architecture used in the **API Security Observatory** project.

Telemetry is the process of collecting, forwarding, storing, querying, and visualizing system activity. In this project, telemetry is used to monitor API traffic, gateway activity, blocked attacks, risk-scored API requests, and anomaly signals.

---

## 2. Telemetry Objective

The telemetry layer is designed to provide visibility into:

* API gateway traffic
* API request volume
* Blocked attack attempts
* API risk scoring events
* OWASP API Top 10 detection events
* Rate limiting behavior
* Kong gateway metrics
* Flask API logs
* Security dashboard panels
* 3-Sigma anomaly detection

The goal is to make API security events visible to a SOC analyst or security engineer.

---

## 3. Telemetry Stack Components

The observability stack uses the following components:

| Component      | Purpose                                            |
| -------------- | -------------------------------------------------- |
| Kong Gateway   | Receives API traffic and applies gateway controls  |
| Flask API      | Processes allowed requests and generates risk logs |
| Prometheus     | Collects numerical metrics from Kong               |
| Loki           | Stores container and application logs              |
| Promtail       | Collects Docker logs and forwards them to Loki     |
| Grafana        | Visualizes metrics, logs, dashboards, and alerts   |
| Docker Compose | Runs all services in a local lab environment       |

---

## 4. High-Level Telemetry Flow

```text
Client / Security Tool
        |
        v
Kong API Gateway
        |
        |-- Gateway logs
        |-- Prometheus metrics
        |
        v
Flask API Service
        |
        |-- Structured JSON risk logs
        |
        v
Docker Container Logs
        |
        v
Promtail
        |
        v
Loki
        |
        v
Grafana Dashboards
```

Prometheus also scrapes Kong metrics separately:

```text
Kong Metrics Endpoint
        |
        v
Prometheus
        |
        v
Grafana Dashboards
```

---

## 5. Metric Telemetry

Metric telemetry is collected by Prometheus.

Kong exposes Prometheus metrics at:

```text
http://localhost:8001/metrics
```

Verified metric:

```promql
kong_nginx_requests_total
```

This metric is used to monitor API request activity through Kong Gateway.

---

## 6. Log Telemetry

Log telemetry is collected from Docker containers using Promtail.

Promtail collects logs from services such as:

```text
observatory-api
observatory-kong
observatory-grafana
observatory-loki
observatory-prometheus
observatory-promtail
```

Promtail forwards these logs to Loki.

Grafana then queries Loki to display security events.

---

## 7. Security Event Sources

The project generates security-relevant telemetry from two main sources.

### Kong Gateway

Kong generates logs for:

* API key authentication failures
* Rate limiting behavior
* Active blocking events
* Gateway request handling
* Upstream proxy activity

Example blocked attack log:

```text
[BLOCKER] UNION detected
```

### Flask API

The Flask API generates structured JSON logs for risk-scored requests.

Example event type:

```text
api_risk_score
```

---

## 8. Structured Risk Event Example

The Flask API prints structured JSON logs like this:

```json
{
  "event_type": "api_risk_score",
  "source": "api-security-observatory",
  "method": "GET",
  "path": "/api/risk-score",
  "query_string": "q=whoami",
  "risk_score": 35,
  "risk_level": "MEDIUM",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Command injection indicator detected"
  ],
  "owasp_categories": [
    "API8: Security Misconfiguration"
  ],
  "timestamp": "2026-06-21T03:43:31.843475+00:00"
}
```

These events allow Grafana to display API security activity in a structured way.

---

## 9. Loki Queries Used

### Blocked Attack Feed

```logql
{service_name="observatory-kong", stream="stderr"} |= "[BLOCKER]"
```

Purpose:

```text
Displays requests blocked by Kong active blocking policy.
```

### API Risk Events

```logql
{container="observatory-api"} |= "api_risk_score"
```

Purpose:

```text
Displays all API requests scored by the risk engine.
```

### OWASP API Top 10 Mapping

```logql
{container="observatory-api"} |= "api_risk_score" |= "owasp_categories" | json
```

Purpose:

```text
Extracts OWASP category mapping from structured risk logs.
```

---

## 10. Prometheus Queries Used

### Kong Request Count

```promql
kong_nginx_requests_total
```

### One-Minute API Request Rate

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

### 3-Sigma Threshold

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Anomaly Alert Condition

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
>
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

---

## 11. Grafana Dashboard Usage

Grafana is used as the main observability interface.

Dashboard panels include:

* Blocked Attack Feed
* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Kong API Request Rate
* 3-Sigma API Traffic Threshold
* 3-Sigma Anomaly Alert Status
* Top Attack Payloads

These panels help demonstrate SOC-style API monitoring.

---

## 12. Verified Telemetry Behavior

The following telemetry behavior was verified during project testing:

| Verification                                   | Result   |
| ---------------------------------------------- | -------- |
| Kong routes traffic to Flask API               | Verified |
| Kong blocks malicious payloads                 | Verified |
| Kong rate limiting works                       | Verified |
| Kong exposes Prometheus metrics                | Verified |
| Prometheus detects `kong_nginx_requests_total` | Verified |
| Loki readiness reaches ready state             | Verified |
| Promtail forwards Docker logs to Loki          | Verified |
| Grafana displays API and Kong logs             | Verified |
| Grafana displays blocked attack feed           | Verified |
| Risk engine emits structured JSON logs         | Verified |

---

## 13. Telemetry Validation Commands

### Verify Kong Gateway

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

### Verify Kong Metrics

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected result:

```text
kong_nginx_requests_total
```

### Verify Loki Readiness

```cmd
curl http://localhost:3100/ready
```

Expected result:

```text
ready
```

### Generate Blocked Attack Telemetry

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## 14. Security Monitoring Value

The telemetry stack provides value because it allows security analysts to answer questions such as:

* Is the API reachable?
* Is Kong routing traffic correctly?
* Are attacks being blocked?
* Which payloads are being detected?
* Which OWASP API Top 10 categories are appearing?
* Is traffic volume abnormal?
* Did rate limiting trigger?
* Are risk-scored events being logged?
* Are dashboards showing live security activity?

This visibility is the core purpose of the API Security Observatory.

---

## 15. Evidence to Store

Recommended evidence locations:

```text
10-EVIDENCE-VAULT\grafana\
10-EVIDENCE-VAULT\api\
10-EVIDENCE-VAULT\active-blocking\
10-EVIDENCE-VAULT\docker\
```

Recommended evidence files:

```text
grafana-dashboard-overview.png
blocked-attack-feed.png
api-risk-events-live.png
prometheus-metrics-proof.txt
loki-ready-proof.txt
docker-compose-ps-proof.txt
```

---

## 16. Honest Limitations

This telemetry stack is built for a local Docker-based educational lab.

Known limitations:

* It is not a production SOC deployment.
* Logs are local to the Docker environment.
* No long-term log retention policy is configured.
* No SIEM integration is currently implemented.
* No external alert routing is currently configured.
* The 3-Sigma baseline depends on local test traffic volume.
* The Flask app uses simple structured logging, not a full logging framework.
* The environment does not include Kubernetes or distributed gateway nodes.

These limitations are documented honestly to avoid overstating the project.

---

## 17. Production Improvements

For production maturity, the telemetry layer could be improved with:

* Central SIEM integration
* Longer log retention
* Alert routing to email, Slack, Teams, or PagerDuty
* Per-route and per-consumer dashboards
* Distributed gateway metrics
* Kubernetes deployment
* Trace correlation using OpenTelemetry
* Authentication event dashboards
* Error-rate and latency SLO dashboards
* Automated incident response workflows
* Compliance evidence automation

---

## 18. Professional Summary

The telemetry layer is the foundation of the API Security Observatory.

It connects Kong Gateway, Flask API risk scoring, Prometheus metrics, Loki logs, Promtail collection, and Grafana dashboards into one observable security monitoring pipeline.

This demonstrates practical skills in:

* API security observability
* Log collection
* Metrics collection
* Grafana dashboards
* PromQL
* LogQL
* Detection engineering
* SOC-style monitoring
* Evidence-driven security validation

The telemetry architecture is industry-inspired and suitable for a cybersecurity portfolio project.

