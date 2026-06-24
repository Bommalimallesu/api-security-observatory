# Project Overview

## Project Name

API Security Observatory

## Project Type

Cybersecurity portfolio project / local Docker-based defensive security lab.

## Short Description

API Security Observatory is a local API security monitoring and active blocking lab built to demonstrate practical cybersecurity engineering skills.

The project places Kong API Gateway in front of a Flask API and applies defensive controls such as API key authentication, rate limiting, and active blocking for suspicious payloads. Security logs and metrics are collected using Loki, Promtail, Prometheus, and Grafana to provide SOC-style visibility.

The project also includes validation evidence, OWASP API Top 10 safe testing, Burp Suite validation, OWASP ZAP validation, Grafana alert rules, SOC runbooks, automation scripts, and compliance-style reporting.

---

## Problem Statement

Modern applications expose APIs to users, services, mobile apps, and third-party integrations.

APIs are commonly attacked through:

* Broken authentication
* Missing or weak authorization
* Excessive requests
* Injection-style payloads
* Path traversal attempts
* Misconfiguration
* Poor monitoring
* Lack of evidence for security review

Many beginner projects only show API code, but they do not show how the API is protected, monitored, validated, and documented.

API Security Observatory solves this problem in a local lab by showing how API traffic can be controlled, logged, visualized, validated, and reported.

---

## Project Objective

The objective of this project is to build a practical defensive API security lab that can:

* Protect API routes using Kong Gateway
* Enforce API key authentication
* Apply rate limiting
* Block suspicious payloads before reaching the backend API
* Generate Kong blocker logs
* Expose metrics to Prometheus
* Visualize security activity in Grafana
* Collect logs using Promtail and Loki
* Validate controls using curl, Burp Suite, and OWASP ZAP
* Store evidence in a structured evidence vault
* Generate compliance-style reports
* Document SOC-style investigation procedures

---

## High-Level Architecture

```text
Client / Tester
     |
     v
Kong API Gateway
     |
     v
Flask API Service
```

Observability flow:

```text
Kong / API Logs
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
Kong Metrics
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
Reports and Documentation
```

---

## Core Technologies

| Technology     | Purpose                                                     |
| -------------- | ----------------------------------------------------------- |
| Docker Compose | Runs the full local lab stack                               |
| Flask          | Backend API service                                         |
| Kong Gateway   | API gateway, authentication, rate limiting, active blocking |
| Prometheus     | Metrics collection                                          |
| Grafana        | Dashboards, alert rules, visualization                      |
| Loki           | Log storage                                                 |
| Promtail       | Log collection                                              |
| Burp Suite     | Manual API security validation                              |
| OWASP ZAP      | API security validation                                     |
| curl           | Command-line testing                                        |
| Python         | Report generation and automation support                    |

---

## Main Security Features

## 1. API Key Authentication

Kong Gateway enforces API key authentication.

Required header:

```text
apikey: observatory-demo-key
```

Valid request:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

Missing API key response:

```json
{
  "message":"No API key found in request"
}
```

---

## 2. Rate Limiting

Kong rate limiting protects the API from excessive repeated requests.

Expected rate limit response:

```json
{
  "message":"API rate limit exceeded"
}
```

This demonstrates safe validation for unrestricted resource consumption.

---

## 3. Active Blocking

Kong blocks suspicious payloads before forwarding traffic to the backend API.

Verified blocked payloads:

```text
UNION
../../etc/passwd
<script>alert(1)</script>
```

Expected blocked response:

```json
{"message":"Request blocked by API Security Observatory"}
```

Kong blocker logs include examples such as:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

---

## 4. Risk Score Endpoint

The Flask API includes a risk-score endpoint used for suspicious input classification.

Example:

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

## 5. Observability Dashboard

Grafana is used to visualize logs, metrics, blocked attacks, and alert rules.

Grafana URL:

```text
http://localhost:3000
```

The dashboard supports:

* Blocked attack visibility
* Kong request metrics
* Loki log review
* API traffic analysis
* Alert rule review
* 3-sigma anomaly detection demonstration

---

## 6. Metrics Collection

Kong exposes Prometheus metrics through:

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

---

## 7. Security Validation

Validation was performed using:

* curl
* Burp Suite
* OWASP ZAP
* Custom OWASP API Top 10 validation script

Validation covers:

* API health check
* Missing API key blocking
* Active blocking
* Rate limiting
* Kong blocker logs
* Prometheus metrics
* ZAP finding review
* Burp request/response evidence

---

## OWASP API Top 10 Coverage

Verified in the local lab:

| OWASP Category                         | Status   |
| -------------------------------------- | -------- |
| API2 Broken Authentication             | Verified |
| API4 Unrestricted Resource Consumption | Verified |
| Active blocking test cases             | Verified |

Simulated or documented:

| OWASP Category                                  | Status                            |
| ----------------------------------------------- | --------------------------------- |
| API1 Broken Object Level Authorization          | Simulated / documented            |
| API3 Broken Object Property Level Authorization | Simulated / documented            |
| API5 Broken Function Level Authorization        | Simulated / documented            |
| API6 Sensitive Business Flows                   | Simulated / documented            |
| API7 Server Side Request Forgery                | Simulated / documented            |
| API8 Security Misconfiguration                  | Simulated / risk-score documented |
| API9 Improper Inventory Management              | Documented                        |
| API10 Unsafe Consumption of APIs                | Documented                        |

Honest note:

This project does not claim full production-grade OWASP API Top 10 coverage. It demonstrates safe local validation and documentation.

---

## Evidence Vault

Evidence is stored in:

```text
10-EVIDENCE-VAULT
```

Evidence includes:

* Docker status output
* API response output
* Kong blocker logs
* OWASP API Top 10 validation results
* Burp Suite screenshots
* OWASP ZAP screenshots
* Grafana screenshots
* Grafana alert rule exports
* Prometheus metric proof

---

## Automation Scripts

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

These scripts make the lab easier to run, validate, and demonstrate.

---

## Reports

Compliance-style reports are generated under:

```text
reports
```

Generated report files include:

```text
security-report.txt
security-report.csv
```

These reports summarize security validation results and provide review-friendly evidence.

---

## Project Folder Structure

```text
api-security-observatory/
+-- README.md
+-- PROJECT-OVERVIEW.md
+-- ARCHITECTURE.md
+-- QUICK-START-GUIDE.md
+-- SECURITY-DISCLAIMER.md
+-- CONTRIBUTING.md
+-- LICENSE
+-- docker-compose.yml
+-- .gitignore
+-- .env.example
+-- 01-INFRASTRUCTURE/
+-- 02-API-SERVICE/
+-- 03-KONG-GATEWAY/
+-- 04-OWASP-API-TOP-10-DETECTION/
+-- 05-OBSERVABILITY-STACK/
+-- 06-DETECTION-ENGINEERING/
+-- 07-GRAFANA-DASHBOARDS/
+-- 08-SECURITY-VALIDATION/
+-- 09-COMPLIANCE-REPORTING/
+-- 10-EVIDENCE-VAULT/
+-- 11-AUTOMATION-SCRIPTS/
+-- 12-OPERATIONS-RUNBOOKS/
+-- 13-PROJECT-DOCUMENTATION/
+-- 14-ARCHITECTURE-ASSETS/
+-- 15-TOOLS-VERSION-REFERENCE/
`-- 16-ROADMAP/
```

Note:

Some working automation scripts are currently located under:

```text
11-AUTOMATION-SCRIPTS
```

---

## What This Project Demonstrates

This project demonstrates practical skills in:

* API security
* Gateway security controls
* Authentication enforcement
* Rate limiting
* Active blocking
* Security logging
* Detection engineering basics
* Prometheus metrics
* Grafana dashboards
* Loki log review
* Burp Suite validation
* OWASP ZAP validation
* Evidence collection
* Compliance reporting
* SOC-style documentation
* Docker-based lab deployment

---

## What This Project Does Not Claim

This project does not claim to be:

* A production SOC platform
* A cloud-native enterprise deployment
* A full WAF replacement
* A full SIEM deployment
* A complete production OWASP API Top 10 solution
* A real-world attack platform

It is a safe local defensive cybersecurity lab.

---

## Best Interview Summary

API Security Observatory is a local Docker-based API security observability lab where I placed Kong Gateway in front of a Flask API to enforce API key authentication, rate limiting, and active blocking. I connected Prometheus, Loki, Promtail, and Grafana for metrics, logs, dashboards, and alert rules. I validated the controls using curl, Burp Suite, and OWASP ZAP, then organized evidence and generated compliance-style reports.

The project demonstrates practical blue-team skills, API security, detection engineering, observability, and security documentation.

