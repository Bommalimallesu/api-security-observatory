# Demo Script

## Project

API Security Observatory

## Purpose

This demo script explains how to present the API Security Observatory project step by step.

The goal is to show the project as a local API security observability lab with Kong Gateway, Flask API, Prometheus, Grafana, Loki, Burp Suite, OWASP ZAP, active blocking, and evidence reporting.

This demo is designed for:

* GitHub project walkthrough
* Interview explanation
* Portfolio presentation
* Cybersecurity learning demonstration

---

## Demo Opening Statement

API Security Observatory is a local Docker-based API security monitoring and active blocking lab.

It demonstrates how an API gateway can enforce authentication, rate limiting, and payload blocking while logs and metrics are collected into Grafana, Prometheus, and Loki for SOC-style visibility.

This is not a production SOC platform. It is a portfolio-grade cybersecurity lab built to demonstrate practical API security engineering concepts.

---

## Demo Architecture Summary

The traffic flow is:

```text
User / curl / Burp / ZAP
        |
        v
Kong API Gateway
        |
        v
Flask API Service
```

The monitoring flow is:

```text
Kong + API logs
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

The metrics flow is:

```text
Kong metrics
        |
        v
Prometheus
        |
        v
Grafana
```

---

## Demo Step 1 - Start the Stack

Command:

```cmd
cd /d D:\api-security-observatory-

11-AUTOMATION-SCRIPTS\start-stack.cmd
```

Explain:

This starts the full Docker stack including the API, Kong Gateway, Grafana, Prometheus, Loki, and Promtail.

Expected result:

```text
observatory-api          Up
observatory-kong         Up / healthy
observatory-grafana      Up
observatory-loki         Up
observatory-prometheus   Up
observatory-promtail     Up
```

Expected health check:

```json
{"status":"healthy"}
```

---

## Demo Step 2 - Show API Key Enforcement

Command without API key:

```cmd
curl http://localhost:8000/health
```

Expected result:

```json
{
  "message":"No API key found in request"
}
```

Explain:

This proves Kong Gateway is enforcing API key authentication.

Command with API key:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected result:

```json
{"status":"healthy"}
```

Explain:

This proves authenticated API access works through Kong.

---

## Demo Step 3 - Show Active Blocking

SQL injection-style payload:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected result:

```json
{"message":"Request blocked by API Security Observatory"}
```

Path traversal payload:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Expected result:

```json
{"message":"Request blocked by API Security Observatory"}
```

XSS-style payload:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected result:

```json
{"message":"Request blocked by API Security Observatory"}
```

Explain:

These requests simulate common attack-style payloads. Kong detects and blocks them before they reach normal API processing.

---

## Demo Step 4 - Show Kong Blocker Logs

Command:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

Expected examples:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

Explain:

This proves the gateway not only blocked the request but also logged the security event for investigation.

---

## Demo Step 5 - Show Rate Limiting

Command:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

Expected result:

```text
API rate limit exceeded
```

Explain:

This proves Kong rate limiting is working and helps reduce unrestricted resource consumption.

---

## Demo Step 6 - Show Risk Score Endpoint

Command:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected result includes:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

Explain:

The risk-score endpoint demonstrates basic security classification logic for suspicious input.

If rate limiting appears, explain that the rate-limit control is currently active and wait or restart the stack before testing again.

---

## Demo Step 7 - Show Prometheus Metric

Command:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected result:

```text
kong_nginx_requests_total
```

Explain:

This proves Kong exposes request metrics that Prometheus can scrape and Grafana can visualize.

---

## Demo Step 8 - Show Grafana Dashboard

Open:

```text
http://localhost:3000
```

Show dashboard:

```text
API Security Observatory - Alert Center
```

Explain the dashboard panels:

* Blocked attack feed
* API traffic visibility
* Risk-score events
* Prometheus metric visibility
* Grafana alert rules
* Three-sigma anomaly panel if configured

Honest wording:

The Grafana dashboard demonstrates SOC-style API monitoring in a local lab.

---

## Demo Step 9 - Show Grafana Alert Rules

Evidence file:

```text
10-EVIDENCE-VAULT\grafana\grafana-alert-rules.json
```

Mention alert rules:

```text
CRITICAL - Active Attack Campaign
HIGH - API Traffic Spike
CRITICAL - Kong Gateway Down
API Traffic 3-Sigma Anomaly Detected
```

Explain:

The exported JSON proves alert rules were configured/exported.

Honest note:

Do not claim email delivery unless a real Grafana email alert was received.

---

## Demo Step 10 - Show Burp Suite Evidence

Evidence folder:

```text
10-EVIDENCE-VAULT\burp\
```

Explain:

Burp Suite was used for manual HTTP validation.

Validated items:

* Health check returned 200 OK
* UNION payload returned 403 blocked
* Path traversal payload returned 403 blocked
* Risk-score endpoint returned security classification output

---

## Demo Step 11 - Show OWASP ZAP Evidence

Evidence folder:

```text
10-EVIDENCE-VAULT\zap\
```

Explain:

OWASP ZAP was used to validate API behavior and review security findings.

Observed finding:

```text
Server Leaks Version Information via "Server" HTTP Response Header Field
```

Honest wording:

This is a low-severity hardening finding, not a critical exploit.

---

## Demo Step 12 - Show OWASP API Top 10 Evidence

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-owasp-api-top10-tests.cmd
```

Evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\owasp-api-top10-validation-results.txt
```

Explain:

This script safely validates selected OWASP API Top 10 controls and documents simulated categories.

Verified controls:

* API2 Broken Authentication
* API4 Unrestricted Resource Consumption
* Active blocking for UNION, path traversal, and XSS payloads

Simulated or documented:

* API1, API3, API5, API6, API7, API8, API9, API10

Honest wording:

This is safe local validation, not full production OWASP API Top 10 coverage.

---

## Demo Step 13 - Show Compliance Report

Run:

```cmd
11-AUTOMATION-SCRIPTS\generate-compliance-report.cmd
```

Generated files:

```text
09-COMPLIANCE-REPORTING\\security-report.txt
09-COMPLIANCE-REPORTING\\security-report.csv
```

Explain:

The compliance-style report summarizes validated controls and evidence for the local lab.

---

## Demo Step 14 - Show Evidence Vault

Open folder:

```text
10-EVIDENCE-VAULT\
```

Explain:

The evidence vault stores real proof from commands, logs, screenshots, and exported configurations.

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

---

## Demo Closing Statement

API Security Observatory demonstrates a full defensive API security workflow in a local Docker lab:

* API gateway enforcement
* API key authentication
* Rate limiting
* Active blocking
* Security logging
* Metrics collection
* Grafana monitoring
* Burp and ZAP validation
* OWASP API Top 10 safe testing
* Evidence collection
* Compliance-style reporting
* SOC-style runbooks

This project shows practical cybersecurity engineering ability while staying honest about its local lab scope and limitations.

---

## 60-Second Interview Version

API Security Observatory is a local Docker-based API security lab I built to demonstrate defensive API security engineering.

I used Kong Gateway in front of a Flask API to enforce API key authentication, rate limiting, and active blocking for payloads like UNION, path traversal, and XSS script tags.

I connected the stack to Prometheus, Loki, Promtail, and Grafana so security events and metrics could be monitored in a SOC-style dashboard. I also validated the controls using curl, Burp Suite, and OWASP ZAP.

The project includes an evidence vault, OWASP API Top 10 safe validation output, Grafana alert rule exports, compliance-style reports, and SOC investigation runbooks.

It is not a production SOC platform, but it demonstrates practical API security, detection engineering, observability, and security documentation skills.

