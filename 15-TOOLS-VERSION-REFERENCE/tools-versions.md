# Tools and Versions Reference

## Purpose

This document provides a reference of the tools, platforms, and technologies used during the development of the API Security Observatory project.

The project was developed in a local Docker-based lab environment for educational and defensive cybersecurity purposes.

---

# Core Security Components

| Tool                         | Purpose                              |
| ---------------------------- | ------------------------------------ |
| Kong Gateway                 | API Gateway and Security Enforcement |
| Grafana                      | Security Monitoring Dashboard        |
| Loki                         | Centralized Log Storage              |
| Promtail                     | Log Collection Agent                 |
| Prometheus                   | Metrics Collection and Monitoring    |
| OWASP ZAP                    | Automated Security Validation        |
| Burp Suite Community Edition | Manual Security Testing              |
| Docker Desktop               | Container Runtime Platform           |
| Python Flask                 | Protected Backend API                |

---

# Application Components

## Flask API

Purpose:

* Backend API service
* Health endpoint
* Echo endpoint
* Security validation target

Endpoints:

```text
/health
/api/echo
```

---

# Security Gateway

## Kong Gateway

Purpose:

* API request routing
* API key authentication
* Rate limiting
* Attack detection
* Active request blocking

Implemented Controls:

* SQL Injection Detection
* Cross-Site Scripting Detection
* Path Traversal Detection
* JavaScript URI Detection
* Sensitive File Access Detection

---

# Observability Stack

## Grafana

Purpose:

* Security monitoring
* Dashboard visualization
* Alerting

Implemented Dashboards:

* Total API Requests
* Blocked Attacks
* Top Attack Types
* Top Source IPs
* Attack Trends
* Live Security Feed
* Threat Status

---

## Loki

Purpose:

* Centralized security event storage
* Kong log retention
* Security event search

---

## Promtail

Purpose:

* Container log collection
* Log forwarding to Loki

---

## Prometheus

Purpose:

* Metrics collection
* Kong metrics monitoring
* Dashboard metric source

---

# Security Validation Tools

## Burp Suite Community Edition

Purpose:

* Manual attack simulation
* Request manipulation
* Validation of blocking controls

Validated Scenarios:

* SQL Injection
* Cross-Site Scripting
* Path Traversal

---

## OWASP ZAP

Purpose:

* Automated security testing
* Spidering
* Passive scanning
* Active scanning

Project Usage:

* API security validation
* Verification of implemented controls

---

# Container Platform

## Docker Desktop

Purpose:

* Container orchestration
* Local security lab deployment

Deployed Containers:

* observatory-api
* observatory-kong
* observatory-grafana
* observatory-loki
* observatory-prometheus
* observatory-promtail

---

# Reporting Components

## Python Reporting Engine

Script:

```text
reports/generate_report.py
```

Purpose:

* Automated compliance reporting
* Attack analytics reporting
* Security evidence generation

Generated Outputs:

```text
security-report.txt
security-report.csv
```

---

# Authentication Controls

Implemented:

```text
API Key Authentication
```

Gateway Enforcement:

```text
Kong Key-Auth Plugin
```

Demo API Key:

```text
observatory-demo-key
```

---

# Resource Protection Controls

Implemented:

```text
Rate Limiting
```

Current Configuration:

```text
20 Requests Per Minute
```

Enforcement Platform:

```text
Kong Gateway
```

---

# Project Status

Core Platform Status:

```text
Operational
```

Monitoring Status:

```text
Operational
```

Alerting Status:

```text
Operational
```

Reporting Status:

```text
Operational
```

Validation Status:

```text
Operational
```

