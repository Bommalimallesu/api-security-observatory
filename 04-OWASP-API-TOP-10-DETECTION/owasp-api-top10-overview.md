# OWASP API Top 10 Detection Overview

## 1. Purpose

This document explains how the **API Security Observatory** detects and maps suspicious API requests to the **OWASP API Security Top 10** categories.

The goal of this module is to show how API traffic can be analyzed, scored, categorized, monitored, and visualized using a blue-team security engineering approach.

---

## 2. Project Context

Modern applications expose APIs to users, mobile apps, third-party integrations, internal services, and automation tools.

APIs are commonly targeted because they often expose:

* User data
* Business workflows
* Authentication tokens
* Object identifiers
* Admin functions
* Internal service integrations
* Backend system behavior

The **API Security Observatory** was built to monitor API traffic and detect suspicious patterns that align with OWASP API Security Top 10 risks.

---

## 3. Detection Scope

This project focuses on detecting API attack indicators using:

* API request path
* Query string
* Request body
* HTTP method
* Request headers
* Authentication context
* Gateway behavior
* Risk scoring output
* Structured JSON logs

The system does not claim to replace a production WAF, API security platform, or SIEM. It is an educational and portfolio-grade security observability project designed to demonstrate industry-style detection workflows.

---

## 4. OWASP API Security Top 10 Categories Covered

The risk engine maps suspicious API behavior to the following OWASP API Security Top 10 categories:

| Category | Name                                            | Detection Focus                                                                 |
| -------- | ----------------------------------------------- | ------------------------------------------------------------------------------- |
| API1     | Broken Object Level Authorization               | Object ID access patterns such as `user_id`, `account_id`, `/users/1002`        |
| API2     | Broken Authentication                           | Token, credential, password, API key, or missing authentication context         |
| API3     | Broken Object Property Level Authorization      | Sensitive property manipulation such as `role=admin` or `is_admin=true`         |
| API4     | Unrestricted Resource Consumption               | Excessive limits, large requests, bulk exports, large payloads                  |
| API5     | Broken Function Level Authorization             | Access to privileged actions such as `action=delete`, `/admin`, `/internal`     |
| API6     | Unrestricted Access to Sensitive Business Flows | Abuse of coupons, OTP attempts, checkout, wallet transfer, password reset flows |
| API7     | Server Side Request Forgery                     | URLs pointing to localhost, metadata services, callbacks, redirects, webhooks   |
| API8     | Security Misconfiguration                       | SQLi, XSS, command injection, debug exposure, unsafe configuration patterns     |
| API9     | Improper Inventory Management                   | Old API versions, debug endpoints, deprecated routes, OpenAPI/Swagger exposure  |
| API10    | Unsafe Consumption of APIs                      | External API callbacks, webhook URLs, provider URLs, partner API integrations   |

---

## 5. Main Detection Component

The primary detection component is:

```text
02-API-SERVICE\risk_engine.py
```

This file contains the API risk scoring logic.

The risk engine analyzes incoming API requests and returns:

```json
{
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

---

## 6. Risk Scoring Output

Each request receives a numeric score from:

```text
0 to 100
```

Risk levels are classified as:

| Score Range | Risk Level |
| ----------: | ---------- |
|        0-29 | LOW        |
|       30-59 | MEDIUM     |
|       60-79 | HIGH       |
|      80-100 | CRITICAL   |

This scoring helps analysts quickly understand the severity of an API request.

---

## 7. Example Detection Flow

Example suspicious request:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

The request is processed as follows:

```text
Client request
     v
Kong API Gateway
     v
Authentication check
     v
Flask API service
     v
Risk engine analysis
     v
Structured JSON log
     v
Promtail
     v
Loki
     v
Grafana dashboard
```

Expected detection result:

```text
risk_score: 35
risk_level: MEDIUM
reason: Command injection indicator detected
owasp_category: API8 Security Misconfiguration
```

---

## 8. Verified OWASP API Top 10 Test Payloads

The following payloads were used to verify OWASP API Top 10 detection coverage:

| OWASP Category | Test Payload                              | Verified Result                            |
| -------------- | ----------------------------------------- | ------------------------------------------ |
| API1           | `user_id=1002`                            | Broken Object Level Authorization          |
| API2           | `token=abc123`                            | Broken Authentication                      |
| API3           | `role=admin`                              | Broken Object Property Level Authorization |
| API4           | `limit=10000`                             | Unrestricted Resource Consumption          |
| API5           | `action=delete`                           | Broken Function Level Authorization        |
| API6           | `coupon=FREE100`                          | Sensitive Business Flow Abuse              |
| API7           | `url=http://127.0.0.1/admin`              | Server Side Request Forgery                |
| API8           | `debug=true`                              | Security Misconfiguration                  |
| API9           | `api_version=v1`                          | Improper Inventory Management              |
| API10          | `webhook_url=http://example.com/callback` | Unsafe Consumption of APIs                 |

All categories were verified successfully during project testing.

---

## 9. Gateway and Detection Relationship

Kong Gateway and the API risk engine perform different security roles.

| Component    | Role                                                  |
| ------------ | ----------------------------------------------------- |
| Kong Gateway | Blocks known malicious payloads before backend access |
| Flask API    | Receives allowed requests                             |
| Risk Engine  | Scores and categorizes API request risk               |
| Loki         | Stores structured logs                                |
| Grafana      | Visualizes security events                            |
| Prometheus   | Tracks gateway metrics                                |
| Burp Suite   | Manual validation                                     |
| OWASP ZAP    | Automated and manual validation                       |

This separation makes the project closer to a real-world layered API security architecture.

---

## 10. Active Blocking vs Risk Scoring

The project uses two complementary detection approaches.

### Active Blocking

Some high-confidence malicious payloads are blocked directly by Kong.

Examples:

```text
UNION
<script>
../../etc/passwd
cat /etc/passwd
```

These requests return:

```json
{"message":"Request blocked by API Security Observatory"}
```

### Risk Scoring

Other suspicious requests are allowed through but scored and logged.

Example:

```text
/api/risk-score?q=whoami
```

This returns:

```text
risk_score: 35
risk_level: MEDIUM
owasp_category: API8 Security Misconfiguration
```

This design demonstrates both prevention and detection.

---

## 11. Logging and Visibility

Risk events are printed as structured JSON logs from the Flask API.

Example Loki query:

```logql
{container="observatory-api"} |= "api_risk_score"
```

OWASP category mapping query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "owasp_categories" | json
```

Blocked attack query:

```logql
{service_name="observatory-kong", stream="stderr"} |= "[BLOCKER]"
```

These queries support the Grafana dashboard panels.

---

## 12. Dashboard Coverage

The OWASP API Top 10 detection module is represented in Grafana through panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Blocked Attack Feed
* Top Attack Payloads
* 3-Sigma API Traffic Anomaly Detection
* 3-Sigma Anomaly Alert Status

These panels help analysts observe API security posture in near real time.

---

## 13. Validation Tools Used

The detection coverage was validated using:

* curl
* Burp Suite Community
* OWASP ZAP
* Docker logs
* Loki queries
* Grafana dashboards
* Prometheus metrics

This confirms that the project was not only written but also tested end-to-end.

---

## 14. Honest Limitations

This detection module uses pattern-based logic and controlled test payloads.

Known limitations:

* It does not replace a production-grade API security platform.
* It does not perform deep behavioral user profiling.
* It does not validate real user authorization against a database.
* It does not include OAuth2, JWT, or mTLS yet.
* Some payloads may create false positives or false negatives.
* Detection rules are designed for educational lab validation.

These limitations are acceptable for this project stage and are documented for transparency.

---

## 15. Production Improvement Roadmap

Future improvements may include:

* OAuth2 or JWT authentication
* Role-based authorization checks
* Redis-backed distributed rate limiting
* Machine-learning-assisted anomaly detection
* SIEM integration
* Kubernetes deployment
* API schema validation
* OpenAPI specification enforcement
* More advanced false-positive tuning
* Dedicated security event taxonomy

---

## 16. Professional Summary

The OWASP API Top 10 detection module demonstrates how API traffic can be inspected, scored, mapped, logged, and visualized using a layered security architecture.

This module shows practical skills in:

* API security
* Detection engineering
* Gateway security
* Security monitoring
* OWASP API Top 10 awareness
* Log analytics
* Dashboard-driven investigation
* Security validation with Burp Suite and OWASP ZAP

This makes the API Security Observatory a strong industry-inspired cybersecurity portfolio project.

