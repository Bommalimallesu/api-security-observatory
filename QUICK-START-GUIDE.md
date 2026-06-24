# Quick Start Guide

## Project

API Security Observatory

## Purpose

This guide helps you quickly start, test, and validate the API Security Observatory local Docker lab.

The project demonstrates:

* Kong API Gateway protection
* Flask API backend
* API key authentication
* Rate limiting
* Active blocking
* Prometheus metrics
* Grafana dashboards
* Loki logs
* Burp Suite validation
* OWASP ZAP validation
* Evidence collection
* Compliance-style reporting

This is a local defensive cybersecurity lab, not a production SOC platform.

---

## 1. Prerequisites

Before starting, make sure these tools are installed:

* Docker Desktop
* Git
* VS Code or Notepad
* curl
* Burp Suite Community Edition
* OWASP ZAP

Docker Desktop must be running before starting the lab.

---

## 2. Project Location

Open Command Prompt and go to the project folder:

```cmd
cd /d D:\api-security-observatory-
```

Check files:

```cmd
dir
```

---

## 3. Start the Docker Stack

Use the automation script:

```cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
```

Or start manually:

```cmd
docker compose up -d
```

---

## 4. Check Running Containers

Run:

```cmd
docker compose ps
```

Expected containers:

```text
observatory-api
observatory-kong
observatory-grafana
observatory-loki
observatory-prometheus
observatory-promtail
```

All important containers should show `Up`.

---

## 5. Service URLs

| Service              | URL                     | Purpose                    |
| -------------------- | ----------------------- | -------------------------- |
| Kong Gateway         | `http://localhost:8000` | API entry point            |
| Kong Admin / Metrics | `http://localhost:8001` | Metrics and admin endpoint |
| Grafana              | `http://localhost:3000` | Dashboard and alert rules  |
| Prometheus           | `http://localhost:9090` | Metrics backend            |
| Loki                 | `http://localhost:3100` | Logs backend               |

---

## 6. Test API Health Check

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

This proves Kong is routing traffic to the Flask API.

---

## 7. Test Missing API Key Blocking

Run:

```cmd
curl http://localhost:8000/health
```

Expected response:

```json
{
  "message":"No API key found in request"
}
```

This validates API key enforcement.

---

## 8. Test Normal API Echo Request

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=hello"
```

Expected result:

```text
A normal JSON response from the API.
```

This confirms clean requests are allowed.

---

## 9. Test Active Blocking

### SQL Injection-Style Payload

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

### Path Traversal Payload

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

### XSS-Style Payload

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## 10. Check Kong Blocker Logs

Run:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

Expected examples:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

This proves Kong logged the blocked attack attempts.

---

## 11. Test Rate Limiting

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

Expected result:

```json
{
  "message":"API rate limit exceeded"
}
```

This validates API4 Unrestricted Resource Consumption protection in the local lab.

---

## 12. Test Risk Score Endpoint

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Known lab result:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

Note:

If rate limiting is active, wait a short time and try again.

---

## 13. Check Prometheus Metrics

Run:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected metric:

```text
kong_nginx_requests_total
```

This proves Kong exposes metrics for Prometheus and Grafana.

---

## 14. Open Grafana

Open browser:

```text
http://localhost:3000
```

Use Grafana to review:

* API security dashboard
* Blocked attack feed
* Kong logs
* Prometheus metrics
* Grafana alert rules
* 3-sigma anomaly panel

---

## 15. Open Prometheus

Open browser:

```text
http://localhost:9090
```

Search for:

```text
kong_nginx_requests_total
```

This confirms Prometheus can read Kong metrics.

---

## 16. Open Loki Readiness Endpoint

Run:

```cmd
curl http://localhost:3100/ready
```

Expected response:

```text
ready
```

This confirms Loki is running.

---

## 17. Run OWASP API Top 10 Safe Validation

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-owasp-api-top10-tests.cmd
```

This script validates safe local API security checks and documents verified vs simulated categories.

Evidence output should be saved under:

```text
10-EVIDENCE-VAULT\owasp-api-top10\
```

---

## 18. Generate Compliance Report

Run:

```cmd
11-AUTOMATION-SCRIPTS\generate-compliance-report.cmd
```

Expected report files:

```text
09-COMPLIANCE-REPORTING\\security-report.txt
09-COMPLIANCE-REPORTING\\security-report.csv
```

---

## 19. Evidence Locations

Main evidence folder:

```text
10-EVIDENCE-VAULT
```

Important evidence folders:

```text
10-EVIDENCE-VAULT\docker
10-EVIDENCE-VAULT\api
10-EVIDENCE-VAULT\active-blocking
10-EVIDENCE-VAULT\owasp-api-top10
10-EVIDENCE-VAULT\burp
10-EVIDENCE-VAULT\zap
10-EVIDENCE-VAULT\grafana
```

---

## 20. Stop the Lab

Use the automation script:

```cmd
11-AUTOMATION-SCRIPTS\stop-stack.cmd
```

Or stop manually:

```cmd
docker compose down
```

---

## 21. Rebuild API Service

If API code changes, run:

```cmd
11-AUTOMATION-SCRIPTS\rebuild-api.cmd
```

Or manually:

```cmd
docker compose up -d --build api
```

---

## 22. Quick Demo Order

Use this order during demo or interview:

```text
1. docker compose ps
2. health check with API key
3. health check without API key
4. active blocking test with UNION
5. check Kong BLOCKER logs
6. run rate limit test
7. show Prometheus metric
8. show Grafana dashboard
9. show evidence vault
10. show compliance report
```

---

## 23. Important Honest Notes

Do not claim this project is production-ready.

Correct description:

```text
Portfolio-grade local API security observability and active blocking lab.
```

Do not describe it as:

```text
Production enterprise SOC platform.
```

Grafana email alert delivery should only be claimed if a real email alert was received.

OWASP API Top 10 coverage should be described as safe local validation with verified and simulated/documented sections.

---

## 24. Troubleshooting

If containers are not running:

```cmd
docker compose ps
docker compose logs --tail 50
```

If Kong is not routing:

```cmd
docker logs observatory-kong --tail 100
```

If API is not healthy:

```cmd
docker logs observatory-api --tail 100
```

If Grafana does not open:

```cmd
docker logs observatory-grafana --tail 100
```

If Loki is not ready:

```cmd
curl http://localhost:3100/ready
```

If Prometheus metric is missing:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

---

## Final Quick Start Summary

To start and validate the project quickly:

```cmd
cd /d D:\api-security-observatory-
11-AUTOMATION-SCRIPTS\start-stack.cmd
docker compose ps
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected result:

* Containers are running
* API health check works
* Missing API key is blocked
* Suspicious payloads are blocked
* Kong blocker logs are visible
* Prometheus metrics are exposed
* Grafana dashboard can be opened

