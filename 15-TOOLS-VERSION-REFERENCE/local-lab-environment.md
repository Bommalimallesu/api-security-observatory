# Local Lab Environment

## Purpose

This document describes the local development and testing environment used to build, validate, and demonstrate the API Security Observatory project.

The environment was designed as a self-contained security lab running on a personal workstation using Docker containers.

---

# Environment Overview

Project Name:

```text
API Security Observatory
```

Environment Type:

```text
Local Docker-Based Security Lab
```

Deployment Model:

```text
Single Host Deployment
```

Primary Objective:

```text
API Security Monitoring
Attack Detection
Active Request Blocking
SOC Visibility
Compliance Reporting
```

---

# Host System

Operating System:

```text
Microsoft Windows 10/11
```

Development Environment:

```text
Visual Studio Code
```

Command Line:

```text
Windows Command Prompt
```

Container Platform:

```text
Docker Desktop
```

Virtualization Backend:

```text
WSL2
```

---

# Project Directory Structure

Project Root:

```text
D:\api-security-observatory
```

Primary Working Directories:

```text
api/
kong/
grafana/
loki/
prometheus/
promtail/
reports/
docs/
```

---

# Network Architecture

Traffic Flow:

```text
User / Attacker
        |
        v
Kong Gateway :8000
        |
        v
Flask API :5000
```

Observability Flow:

```text
Kong Logs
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

Alerting Flow:

```text
Grafana
      |
      v
SMTP Email Notifications
```

Reporting Flow:

```text
Kong Security Logs
          |
          v
generate_report.py
          |
          v
TXT / CSV Reports
```

---

# Containerized Services

## observatory-api

Purpose:

```text
Protected Backend API
```

Technology:

```text
Python Flask
```

Internal Port:

```text
5000
```

Endpoints:

```text
/health
/api/echo
```

---

## observatory-kong

Purpose:

```text
API Gateway
Security Enforcement
Authentication
Rate Limiting
Attack Detection
```

Public Port:

```text
8000
```

Implemented Controls:

```text
API Key Authentication
Rate Limiting
SQL Injection Detection
XSS Detection
Path Traversal Detection
JavaScript URI Detection
Sensitive File Access Detection
```

---

## observatory-loki

Purpose:

```text
Centralized Log Storage
```

Port:

```text
3100
```

---

## observatory-promtail

Purpose:

```text
Log Collection Agent
```

Responsibilities:

```text
Collect Docker Logs
Forward Logs to Loki
```

---

## observatory-prometheus

Purpose:

```text
Metrics Collection
```

Responsibilities:

```text
Kong Metrics Monitoring
Platform Metrics Collection
```

---

## observatory-grafana

Purpose:

```text
Dashboard Visualization
Alerting
Monitoring
```

Port:

```text
3000
```

---

# Security Validation Environment

## Burp Suite Community Edition

Purpose:

```text
Manual Security Validation
```

Used For:

```text
SQL Injection Testing
XSS Testing
Path Traversal Testing
```

---

## OWASP ZAP

Purpose:

```text
Automated Security Validation
```

Used For:

```text
Spider Scans
Passive Scans
Active Scans
```

Validation Scope:

```text
API Security Controls
Gateway Security Controls
```

---

# Authentication Configuration

Method:

```text
API Key Authentication
```

Gateway Plugin:

```text
Kong Key-Auth Plugin
```

Demo Credential:

```text
observatory-demo-key
```

Example Request:

```bash
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

---

# Rate Limiting Configuration

Control:

```text
Request Rate Limiting
```

Threshold:

```text
20 Requests Per Minute
```

Enforcement:

```text
Kong Gateway
```

Response When Exceeded:

```json
{
  "message":"API rate limit exceeded"
}
```

---

# Monitoring Dashboards

Implemented Panels:

```text
Total API Requests
Blocked Attacks
Top Attack Types
Top Source IPs
Attack Trend
Threat Status
Live Security Feed
Critical Attack Count
```

---

# Reporting Environment

Script:

```text
reports/generate_report.py
```

Generated Files:

```text
security-report.txt
security-report.csv
```

Generated Information:

```text
Attack Counts
Risk Level
Compliance Evidence
Recent Security Events
```

---

# Security Controls Verified

Verified Through:

```text
curl
Burp Suite
OWASP ZAP
```

Verified Controls:

```text
API Key Authentication
Rate Limiting
SQL Injection Blocking
XSS Blocking
Path Traversal Blocking
JavaScript URI Blocking
Sensitive File Access Blocking
Centralized Logging
Dashboard Visibility
Compliance Reporting
```

---

# Lab Status

Environment Status:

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

Security Validation Status:

```text
Operational
```

