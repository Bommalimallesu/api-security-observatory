# Security Disclaimer

## Project

API Security Observatory

## Purpose of This Disclaimer

API Security Observatory is a local defensive cybersecurity lab created for learning, portfolio demonstration, and safe security validation.

This project must only be used in environments where you have permission to test.

---

## Educational and Defensive Use Only

This project is intended for:

* Cybersecurity learning
* API security education
* Blue-team skill development
* Defensive security engineering practice
* Local Docker lab validation
* Portfolio demonstration
* SOC-style monitoring practice
* Evidence collection practice
* Compliance-style reporting practice

This project is not intended for unauthorized testing, exploitation, disruption, or attacks against real systems.

---

## Authorized Lab Scope

All testing in this project should be limited to the local lab environment.

Approved local targets include:

```text
http://localhost:8000
http://localhost:8001
http://localhost:3000
http://localhost:9090
http://localhost:3100
```

The project should not be used against:

* Public websites
* Company APIs
* Third-party systems
* Cloud services without written permission
* Networks you do not own
* Systems where you do not have explicit authorization

---

## No Unauthorized Testing

Do not use this project to test systems unless you have clear authorization.

Unauthorized testing may be illegal and harmful.

Do not use this project for:

* Unauthorized scanning
* Unauthorized vulnerability testing
* Exploitation
* Service disruption
* Credential attacks
* Malware activity
* Data theft
* Bypassing access controls
* Attacking public APIs

---

## Safe Validation Boundary

The validation scripts and payloads in this project are designed for safe local testing only.

Examples of safe local validation include:

```text
UNION
../../etc/passwd
<script>alert(1)</script>
```

These are used only to confirm that the local Kong Gateway blocks suspicious input.

They must not be used against systems without permission.

---

## Project Scope

API Security Observatory demonstrates:

* API key enforcement
* Rate limiting
* Active blocking
* API risk scoring
* Log collection
* Metrics collection
* Grafana dashboards
* Grafana alert rules
* Burp Suite validation
* OWASP ZAP validation
* OWASP API Top 10 safe validation
* Evidence collection
* Compliance-style reporting

The project is a local lab and does not claim to be a production-grade security platform.

---

## Not a Production SOC Platform

This project should be described as:

```text
Portfolio-grade local API security observability and active blocking lab.
```

It should not be described as:

```text
Production enterprise SOC platform.
```

This project does not replace:

* A production WAF
* A production SIEM
* A production SOC
* A full API security platform
* A full enterprise monitoring system
* A full incident response program

---

## OWASP API Top 10 Disclaimer

This project includes safe OWASP API Top 10 validation.

Verified local controls include:

* API2 Broken Authentication
* API4 Unrestricted Resource Consumption
* Active blocking for selected suspicious payloads

Other OWASP API Top 10 categories may be simulated or documented unless safe local endpoints are specifically implemented.

This project does not claim complete production-grade OWASP API Top 10 coverage.

---

## Tool Usage Disclaimer

This project may use tools such as:

* curl
* Burp Suite Community Edition
* OWASP ZAP
* Docker
* Kong Gateway
* Grafana
* Prometheus
* Loki
* Promtail

These tools must be used responsibly and only within authorized environments.

Burp Suite and OWASP ZAP should be used only against:

```text
localhost
```

or other systems where you have explicit permission.

---

## Evidence Disclaimer

Evidence stored in this project is intended to prove local lab validation only.

Evidence may include:

* Docker command output
* API response output
* Kong blocker logs
* Prometheus metric output
* Grafana screenshots
* Burp Suite screenshots
* OWASP ZAP screenshots
* Validation script output
* Compliance-style reports

Evidence from this project should not be presented as proof of production security unless the project is actually deployed and tested in a properly authorized production-like environment.

---

## Alerting Disclaimer

Grafana alert rules may be configured and exported.

However, alert delivery should only be claimed as verified if a real alert notification was received.

Do not claim email alert delivery unless an actual Grafana email alert was successfully received and documented.

---

## Data and Privacy Disclaimer

Do not store sensitive data in this repository.

Do not commit:

* Passwords
* Private API keys
* Personal access tokens
* Cloud credentials
* Real customer data
* Private company logs
* Personal information
* Confidential screenshots
* Production secrets

Use `.gitignore` and `.env.example` properly.

---

## Responsible Usage

Anyone using this project is responsible for ensuring that their testing is legal, ethical, and authorized.

Before running any security validation, confirm:

* You own the system, or
* You have explicit written permission to test the system, and
* The test will not harm users, data, services, or infrastructure.

---

## No Warranty

This project is provided as-is.

There is no guarantee that:

* The project blocks all attacks
* The detection logic catches all threats
* The dashboards are complete
* The alert rules are documented for local lab validation, but they are not production-ready.
* The OWASP API Top 10 coverage is complete
* The configuration is suitable for enterprise deployment

Use this project as a learning and demonstration lab.

---

## Final Safety Statement

API Security Observatory is a defensive local lab.

Use it to learn, build, validate, document, and demonstrate API security concepts safely.

Do not use it to attack, disrupt, scan, exploit, or test systems without permission.

