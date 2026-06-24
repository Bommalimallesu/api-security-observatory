# SOC Analyst Runbook

## Project

API Security Observatory

## Purpose

This runbook explains how a SOC analyst should monitor, validate, and investigate security activity inside the API Security Observatory local Docker lab.

The project is a portfolio-grade API security monitoring lab. It is not a production SOC platform.

---

## Analyst Responsibilities

The SOC analyst is responsible for:

* Checking whether the Docker stack is running
* Confirming the API is reachable through Kong Gateway
* Reviewing blocked attack events
* Reviewing Grafana dashboards
* Checking Loki logs for security events
* Reviewing Prometheus metrics
* Validating alert rules
* Collecting evidence for reports

---

## Main Service URLs

| Component            | URL                     | Purpose                           |
| -------------------- | ----------------------- | --------------------------------- |
| Kong Gateway         | `http://localhost:8000` | Public API entry point            |
| Kong Admin / Metrics | `http://localhost:8001` | Kong admin and Prometheus metrics |
| Grafana              | `http://localhost:3000` | Dashboards and alerts             |
| Prometheus           | `http://localhost:9090` | Metrics backend                   |
| Loki                 | `http://localhost:3100` | Log backend                       |

---

## Required API Header

Most protected API requests require this header:

```text
apikey: observatory-demo-key
```

Example:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

---

## Daily SOC Checks

### 1. Check Docker Stack

Run:

```cmd
cd /d D:\api-security-observatory-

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

Expected status:

```text
Up
```

Kong should show:

```text
Up ... healthy
```

---

### 2. Check API Health

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected:

```json
{"status":"healthy"}
```

If this fails, check:

```cmd
docker compose ps
docker logs observatory-api --tail 50
docker logs observatory-kong --tail 50
```

---

### 3. Check Authentication Control

Run:

```cmd
curl http://localhost:8000/health
```

Expected:

```json
{
  "message":"No API key found in request"
}
```

This confirms API key enforcement through Kong.

---

### 4. Check Active Blocking

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

### 5. Check Kong Blocker Logs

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

### 6. Check Prometheus Metric Exposure

Run:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected metric:

```text
kong_nginx_requests_total
```

This confirms Kong exposes request metrics for Prometheus and Grafana.

---

### 7. Check Grafana Dashboard

Open:

```text
http://localhost:3000
```

Review the dashboard:

```text
API Security Observatory - Alert Center
```

Check for:

* Blocked attack feed
* API traffic metrics
* Risk-score events
* Alert rule panels
* Three-sigma anomaly panel if configured

---

## Evidence Collection

Evidence should be stored in:

```text
10-EVIDENCE-VAULT\
```

Important evidence folders:

```text
10-EVIDENCE-VAULT\docker\
10-EVIDENCE-VAULT\api\
10-EVIDENCE-VAULT\active-blocking\
10-EVIDENCE-VAULT\owasp-api-top10\
10-EVIDENCE-VAULT\burp\
10-EVIDENCE-VAULT\zap\
10-EVIDENCE-VAULT\grafana\
```

---

## Useful Automation Scripts

Automation scripts are stored in:

```text
11-AUTOMATION-SCRIPTS\
```

Useful scripts:

```text
start-stack.cmd
stop-stack.cmd
rebuild-api.cmd
run-rate-limit-test.cmd
run-owasp-api-top10-tests.cmd
generate-compliance-report.cmd
```

---

## Common SOC Findings

| Finding                        | Evidence Source     | Severity |
| ------------------------------ | ------------------- | -------- |
| Missing API key blocked        | Kong/API response   | Medium   |
| Rate limit exceeded            | API response / Kong | Medium   |
| UNION payload blocked          | Kong blocker log    | High     |
| Path traversal payload blocked | Kong blocker log    | High     |
| XSS script tag blocked         | Kong blocker log    | High     |
| Server header disclosure       | OWASP ZAP           | Low      |

---

## Escalation Guidance

Escalate if:

* Kong is down
* API health check fails
* Authentication is bypassed
* Blocked attack volume increases suddenly
* Grafana shows repeated attack patterns
* Prometheus metrics stop updating
* Loki logs stop appearing
* Alert rules fail to evaluate

---

## Honest Limitation

This runbook is for a local Docker-based cybersecurity lab.

It does not represent a full enterprise SOC process.

It is designed for learning, portfolio demonstration, and interview explanation.

