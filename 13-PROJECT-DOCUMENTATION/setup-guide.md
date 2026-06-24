# Setup Guide

## Project

API Security Observatory

## Purpose

This guide explains how to set up and run the API Security Observatory local Docker lab.

The project is designed for cybersecurity learning, portfolio demonstration, and interview explanation.

It is not a production deployment guide.

---

## Prerequisites

Before running this project, install:

* Docker Desktop
* Git
* VS Code
* Windows Command Prompt or PowerShell
* Burp Suite Community Edition
* OWASP ZAP
* Web browser

Recommended system:

```text
CPU: Intel i5 or better
RAM: 8 GB minimum, 12 GB or more recommended
Storage: 20 GB free minimum
OS: Windows with Docker Desktop / WSL2
```

---

## Project Location

The project is stored at:

```text
D:\api-security-observatory-
```

All commands in this guide assume this path.

---

## Step 1 - Open Command Prompt

Open **Command Prompt**.

Go to the project folder:

```cmd
cd /d D:\api-security-observatory-
```

---

## Step 2 - Check Docker

Run:

```cmd
docker --version
docker compose version
```

Expected:

```text
Docker is installed
Docker Compose is available
```

If Docker is not running, open Docker Desktop first.

---

## Step 3 - Start the Project Stack

Run:

```cmd
docker compose up -d
```

Or use the automation script:

```cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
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

---

## Step 4 - Check Container Status

Run:

```cmd
docker compose ps
```

Expected status:

```text
Up
```

Kong should show:

```text
Up ... healthy
```

---

## Step 5 - Verify API Health

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

---

## Step 6 - Verify Missing API Key Is Blocked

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

This confirms API key enforcement through Kong Gateway.

---

## Step 7 - Verify Echo Endpoint

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/api/echo
```

Expected result:

```text
The API returns request details.
```

---

## Step 8 - Verify Active Blocking

### SQL Injection-style payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

### Path traversal payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

### XSS-style payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## Step 9 - Verify Kong Blocker Logs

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

---

## Step 10 - Verify Risk Score Endpoint

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected known lab result:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

If the response says `API rate limit exceeded`, wait for the rate limit window to reset or restart the stack.

---

## Step 11 - Verify Rate Limiting

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

Expected result:

```text
Some requests return healthy.
Later requests return API rate limit exceeded.
```

This confirms rate limiting is working.

---

## Step 12 - Verify Prometheus Metrics

Run:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected metric:

```text
kong_nginx_requests_total
```

This proves Kong exposes metrics that Prometheus and Grafana can use.

---

## Step 13 - Open Grafana

Open browser:

```text
http://localhost:3000
```

Dashboard:

```text
API Security Observatory - Alert Center
```

Review:

* Blocked attack feed
* API traffic metrics
* Risk-score events
* Alert rules
* Three-sigma anomaly panel if configured

---

## Step 14 - Open Prometheus

Open browser:

```text
http://localhost:9090
```

Query:

```text
kong_nginx_requests_total
```

This confirms Prometheus can read Kong metrics.

---

## Step 15 - Open Loki Health Endpoint

Run:

```cmd
curl http://localhost:3100/ready
```

Expected:

```text
ready
```

---

## Step 16 - Generate OWASP API Top 10 Evidence

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-owasp-api-top10-tests.cmd
```

Evidence output:

```text
10-EVIDENCE-VAULT\owasp-api-top10\owasp-api-top10-validation-results.txt
```

Honest note:

This script performs safe local validation. It does not prove full production OWASP API Top 10 coverage.

---

## Step 17 - Generate Compliance Report

Run:

```cmd
11-AUTOMATION-SCRIPTS\generate-compliance-report.cmd
```

Generated reports:

```text
09-COMPLIANCE-REPORTING\\security-report.txt
09-COMPLIANCE-REPORTING\\security-report.csv
```

---

## Step 18 - Evidence Vault

Evidence is stored in:

```text
10-EVIDENCE-VAULT\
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

---

## Step 19 - Stop the Stack

Run:

```cmd
11-AUTOMATION-SCRIPTS\stop-stack.cmd
```

Or manually:

```cmd
docker compose down
```

---

## Step 20 - Rebuild API After Code Changes

If `app.py`, `risk_engine.py`, or the API Dockerfile changes, run:

```cmd
11-AUTOMATION-SCRIPTS\rebuild-api.cmd
```

---

## Common Service URLs

| Component            | URL                     |
| -------------------- | ----------------------- |
| Kong Gateway         | `http://localhost:8000` |
| Kong Admin / Metrics | `http://localhost:8001` |
| Grafana              | `http://localhost:3000` |
| Prometheus           | `http://localhost:9090` |
| Loki                 | `http://localhost:3100` |

---

## Honest Limitation

This setup guide is for a local Docker-based cybersecurity lab.

It is not a production deployment guide.

The project demonstrates API security engineering, observability, and validation concepts in a controlled environment.

