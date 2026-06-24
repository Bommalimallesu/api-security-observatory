# Limitations and Future Work

## Project

API Security Observatory

## Purpose

This document explains the current limitations of the API Security Observatory project and the possible future improvements.

The goal is to be honest and professional. This project is a strong local cybersecurity portfolio lab, but it is not a production enterprise security platform.

---

## Current Project Scope

API Security Observatory is a local Docker-based API security lab.

It demonstrates:

* API key enforcement
* Kong Gateway routing
* Active blocking of selected attack-style payloads
* Rate limiting
* Basic risk scoring
* Prometheus metrics
* Grafana dashboarding
* Loki log visibility
* Burp Suite validation
* OWASP ZAP validation
* OWASP API Top 10 safe validation
* Evidence collection
* Compliance-style reporting
* SOC-style runbooks

---

## Honest Project Classification

This project should be described as:

```text
Portfolio-grade local API security observability and active blocking lab.
```

It should not be described as:

```text
Production enterprise SOC platform.
```

It demonstrates practical security engineering concepts, but it does not replace production security controls, formal penetration testing, or enterprise compliance audits.

---

## Current Limitations

## 1. Local Lab Only

The project runs locally using Docker.

Current environment:

```text
Local Windows host
Docker Desktop
Localhost endpoints
```

Limitation:

This does not represent a real production cloud or enterprise network environment.

Future improvement:

Deploy the stack to a cloud lab environment such as AWS, Azure, or GCP with proper security controls.

---

## 2. Static API Key Authentication

The project uses a demo API key:

```text
observatory-demo-key
```

Limitation:

This is useful for lab validation but not suitable for production identity management.

Future improvement:

Add:

* JWT validation
* OAuth2 / OIDC integration
* Key rotation
* Per-client API keys
* Access logging by client identity

---

## 3. Simple Active Blocking Logic

The active blocking logic detects selected patterns such as:

```text
UNION
../../etc/passwd
<script>alert(1)</script>
```

Limitation:

The detection logic is pattern-based and does not cover all possible attack variations.

Future improvement:

Add:

* More payload normalization
* Regex-based detection
* WAF-style rule sets
* OWASP CRS-style rules
* False-positive tuning
* Detection rule testing pipeline

---

## 4. Limited OWASP API Top 10 Coverage

Verified controls include:

* API2 Broken Authentication
* API4 Unrestricted Resource Consumption
* Active blocking for selected payloads

Other OWASP API Top 10 categories are simulated or documented.

Limitation:

The project does not fully exploit or validate all OWASP API Top 10 categories in depth.

Future improvement:

Build safe test endpoints for:

* API1 Broken Object Level Authorization
* API3 Broken Object Property Level Authorization
* API5 Broken Function Level Authorization
* API6 Sensitive Business Flows
* API7 Server Side Request Forgery
* API9 Improper Inventory Management
* API10 Unsafe Consumption of APIs

---

## 5. Basic Risk Scoring

The risk-score endpoint demonstrates simple classification logic.

Example:

```text
whoami -> API8 / MEDIUM / risk_score 35
```

Limitation:

The risk scoring is rule-based and does not use real behavioral analytics or machine learning.

Future improvement:

Add:

* Weighted scoring rules
* Historical request baselines
* User/client behavior profiling
* Risk trend charts
* More OWASP category mappings

---

## 6. Grafana Alerting Is Local

Grafana alert rules were configured and exported.

Real exported rules include:

```text
CRITICAL - Active Attack Campaign
HIGH - API Traffic Spike
CRITICAL - Kong Gateway Down
API Traffic 3-Sigma Anomaly Detected
```

Limitation:

Alert rule export proves configuration, but it does not prove production-grade alert delivery.

Future improvement:

Add verified alert delivery using:

* Email
* Slack
* Microsoft Teams
* Webhooks
* PagerDuty-style incident routing

Honest note:

Email alerting should only be marked verified if a real email alert was received.

---

## 7. 3-Sigma Anomaly Detection Is Demonstrational

The project includes a 3-sigma anomaly detection concept.

Limitation:

The anomaly detection is a local demonstration and not a fully tuned production statistical detection system.

Future improvement:

Add:

* Longer baseline windows
* Real traffic datasets
* Noise filtering
* Per-endpoint anomaly detection
* Separate normal and attack traffic profiles
* Alert evaluation history

---

## 8. ZAP and Burp Validation Are Manual

Burp Suite and OWASP ZAP were used for manual validation.

Limitation:

Manual validation is useful for evidence but does not provide fully automated security testing.

Future improvement:

Add:

* Automated ZAP baseline scan
* CI/CD security validation
* Scheduled security tests
* Automated report export
* GitHub Actions integration

---

## 9. Evidence Is Manually Collected

The evidence vault contains command outputs, logs, screenshots, and exported JSON files.

Limitation:

Some evidence is collected manually through screenshots.

Future improvement:

Automate evidence collection using scripts for:

* Docker status
* API test results
* Kong blocker logs
* Prometheus metric proof
* OWASP validation output
* Compliance report generation

---

## 10. Compliance Report Is Lab-Style

The compliance report summarizes validation status for the local lab.

Limitation:

It is not an official audit report.

Future improvement:

Map controls to frameworks such as:

* OWASP API Security Top 10
* NIST Cybersecurity Framework
* ISO 27001 control themes
* SOC 2 security criteria

---

## 11. No Real User or Business Data

The project does not process real users, real customer records, or production data.

Limitation:

This is safer for learning but does not show real-world data governance problems.

Future improvement:

Add synthetic test data and safe mock business workflows.

---

## 12. No Enterprise SIEM Integration Yet

The project uses Grafana, Loki, and Prometheus for visibility.

Limitation:

It is not integrated with a traditional enterprise SIEM.

Future improvement:

Add integrations with:

* Splunk
* Elastic Stack
* Microsoft Sentinel
* OpenSearch
* Wazuh

---

## Future Work Roadmap

## Phase 1 - Improve Detection Logic

Planned improvements:

* Add more attack patterns
* Normalize encoded payloads
* Add false-positive checks
* Create detection rule test cases
* Improve Lua blocking logic

---

## Phase 2 - Improve API Security Controls

Planned improvements:

* Add JWT authentication
* Add role-based access control
* Add request schema validation
* Add per-endpoint policy controls
* Add API inventory tracking

---

## Phase 3 - Improve Observability

Planned improvements:

* Add better Grafana panels
* Add per-endpoint request tracking
* Add status-code dashboards
* Add source IP dashboards
* Improve Loki log queries

---

## Phase 4 - Improve Alerting

Planned improvements:

* Verify real email alert delivery
* Add Slack or webhook alerting
* Add alert escalation logic
* Add alert suppression rules
* Add alert runbook links

---

## Phase 5 - Improve Automation

Planned improvements:

* Add GitHub Actions
* Add automated ZAP scan
* Add automated OWASP validation
* Add evidence collection scripts
* Add report generation pipeline

---

## Phase 6 - Improve Documentation

Planned improvements:

* Add architecture diagrams
* Add screenshots
* Add demo video script
* Add interview Q&A
* Add recruiter-friendly README section

---

## Final Honest Summary

API Security Observatory is a practical local cybersecurity project that demonstrates API security monitoring, gateway enforcement, active blocking, metrics, dashboards, alerting configuration, and evidence collection.

Its strongest verified areas are:

* API key enforcement
* Rate limiting
* Active blocking
* Kong blocker logs
* Prometheus metric exposure
* Grafana dashboard and alert rule export
* Burp and ZAP validation evidence
* Compliance-style reporting
* SOC runbooks

Its main limitations are:

* Local lab only
* Pattern-based blocking
* Manual screenshot evidence
* Partial OWASP API Top 10 validation
* Demonstrational anomaly detection
* No verified production alert delivery

This honest positioning makes the project credible for GitHub, interviews, and cybersecurity portfolio review.

