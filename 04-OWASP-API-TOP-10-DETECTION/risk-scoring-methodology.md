# API Risk Scoring Methodology

## 1. Purpose

This document explains the risk scoring methodology used by the **API Security Observatory**.

The risk scoring engine analyzes each API request and assigns a numeric risk score from **0 to 100**. The score helps security analysts understand whether a request is normal, suspicious, high-risk, or critical.

---

## 2. Risk Scoring Objective

The objective of the scoring model is to:

* Inspect API requests for suspicious indicators
* Map suspicious patterns to OWASP API Security Top 10 categories
* Produce a simple numeric risk score
* Generate analyst-readable detection reasons
* Support Grafana dashboard visualization
* Produce structured evidence for compliance and reporting

The score is not meant to be a production-grade machine learning model. It is a transparent, rule-based scoring engine designed for educational security monitoring and portfolio demonstration.

---

## 3. Main Implementation File

The scoring logic is implemented in:

```text
02-API-SERVICE\risk_engine.py
```

The Flask API imports the scoring function from this file:

```python
from risk_engine import calculate_api_risk
```

The function name is:

```python
calculate_api_risk()
```

---

## 4. Input Data Used for Scoring

The risk engine evaluates the following request data:

| Input                  | Purpose                                                 |
| ---------------------- | ------------------------------------------------------- |
| HTTP method            | Determines baseline method risk                         |
| Request path           | Detects sensitive or privileged paths                   |
| Query string           | Detects suspicious API parameters and attack indicators |
| Request body           | Detects payload-based abuse indicators                  |
| Request headers        | Detects authentication context                          |
| Kong forwarded headers | Confirms authenticated gateway context                  |

---

## 5. Function Input Parameters

The scoring function accepts:

```python
calculate_api_risk(
    method=request.method,
    path=request.path,
    query_string=query_string,
    body=body,
    headers=dict(request.headers)
)
```

These inputs allow the engine to analyze the complete API request context.

---

## 6. Risk Score Range

Every request receives a score between:

```text
0 and 100
```

The score is capped at 100 to keep the output consistent.

```python
risk_score = min(risk_score, 100)
```

---

## 7. Risk Level Classification

The numeric score is converted into a risk level.

| Score Range | Risk Level | Meaning                                             |
| ----------: | ---------- | --------------------------------------------------- |
|        0-29 | LOW        | Normal or low-risk request                          |
|       30-59 | MEDIUM     | Suspicious request requiring review                 |
|       60-79 | HIGH       | Strong attack indicators present                    |
|      80-100 | CRITICAL   | Multiple serious indicators or severe abuse pattern |

---

## 8. Baseline HTTP Method Scoring

The engine starts by assigning baseline risk based on HTTP method.

| HTTP Method   | Score Impact | Reason                             |
| ------------- | -----------: | ---------------------------------- |
| GET           |           +5 | Normal read-style request baseline |
| POST          |          +10 | State-changing method              |
| PUT           |          +10 | State-changing method              |
| PATCH         |          +10 | State-changing method              |
| DELETE        |          +20 | High-risk destructive method       |
| Other methods |          +15 | Uncommon HTTP method               |

Example reason:

```text
Normal GET request baseline risk
```

---

## 9. Authentication Context Scoring

The engine checks whether the request contains authentication context.

Because Kong may consume or transform the API key before forwarding the request, the engine checks both direct API key headers and Kong identity headers.

Accepted authentication context indicators:

```text
apikey
x-api-key
x-consumer-id
x-consumer-username
x-credential-identifier
x-consumer-custom-id
```

If authentication context is present:

```text
Authenticated request context present
```

If authentication context is missing:

```text
Missing authentication context
```

Missing authentication context increases risk and maps to:

```text
API2: Broken Authentication
```

---

## 10. OWASP API Top 10 Mapping Logic

The risk engine maps suspicious behavior to OWASP API Security Top 10 categories.

| Category | Detection Logic                                                              |
| -------- | ---------------------------------------------------------------------------- |
| API1     | Object identifier patterns such as `user_id`, `account_id`, `/users/1002`    |
| API2     | Token, password, credential, or missing authentication context               |
| API3     | Sensitive property manipulation such as `role=admin`                         |
| API4     | Excessive limits, large request body, bulk export behavior                   |
| API5     | Privileged functions such as `action=delete`, `/admin`, `/internal`          |
| API6     | Sensitive business flow abuse such as coupon, OTP, checkout, wallet transfer |
| API7     | SSRF indicators such as localhost, metadata endpoint, callback URL           |
| API8     | Injection, debug exposure, command execution, misconfiguration patterns      |
| API9     | Deprecated APIs, old versions, undocumented or debug inventory exposure      |
| API10    | Unsafe external API consumption indicators such as webhook/provider URLs     |

---

## 11. API1 Scoring: Broken Object Level Authorization

The engine detects object identifier access patterns.

Examples:

```text
user_id=1002
account_id=5001
customer_id=200
tenant_id=10
/users/1002
/accounts/5001
```

Score impact:

```text
+15
```

Mapped category:

```text
API1: Broken Object Level Authorization
```

Detection reason:

```text
Object identifier access pattern detected
```

---

## 12. API2 Scoring: Broken Authentication

The engine detects authentication-related exposure patterns.

Examples:

```text
token=abc123
jwt=sample
password=test
access_token=value
refresh_token=value
api_key=value
```

Score impact:

```text
+15
```

If authentication context is missing:

```text
+20
```

Mapped category:

```text
API2: Broken Authentication
```

Detection reason examples:

```text
Authentication token or credential exposure pattern detected
Missing authentication context
```

---

## 13. API3 Scoring: Broken Object Property Level Authorization

The engine detects sensitive object property manipulation.

Examples:

```text
role=admin
is_admin=true
admin=true
permission=admin
access_level=admin
is_verified=true
approved=true
```

Score impact:

```text
+20
```

Mapped category:

```text
API3: Broken Object Property Level Authorization
```

Detection reason:

```text
Sensitive object property manipulation pattern detected
```

---

## 14. API4 Scoring: Unrestricted Resource Consumption

The engine detects excessive resource usage indicators.

Examples:

```text
limit=10000
page_size=10000
per_page=10000
download=true
export=true
bulk=true
include_all=true
```

Score impact:

```text
+20
```

Large query strings:

```text
+15
```

Large request bodies:

```text
+15
```

Mapped category:

```text
API4: Unrestricted Resource Consumption
```

Detection reason:

```text
Potential unrestricted resource consumption pattern detected
```

---

## 15. API5 Scoring: Broken Function Level Authorization

The engine detects privileged or administrative function access attempts.

Examples:

```text
/admin
/internal
/manage
/debug
/config
/settings
action=delete
action=disable
action=promote
action=make_admin
```

Score impact:

```text
+20
```

Mapped category:

```text
API5: Broken Function Level Authorization
```

Detection reason:

```text
Privileged function access pattern detected
```

---

## 16. API6 Scoring: Unrestricted Access to Sensitive Business Flows

The engine detects sensitive business flow abuse indicators.

Examples:

```text
coupon=FREE100
discount=100
otp=000000
reset_password=true
wallet_transfer=true
redeem=true
checkout=true
```

Score impact:

```text
+20
```

Mapped category:

```text
API6: Unrestricted Access to Sensitive Business Flows
```

Detection reason:

```text
Sensitive business flow abuse pattern detected
```

---

## 17. API7 Scoring: Server Side Request Forgery

The engine detects SSRF indicators.

Examples:

```text
url=http://127.0.0.1/admin
callback=http://localhost
webhook=http://internal-service
169.254.169.254
metadata.google.internal
file://
gopher://
```

Score impact:

```text
+25
```

Mapped category:

```text
API7: Server Side Request Forgery
```

Detection reason:

```text
Server-side request forgery indicator detected
```

---

## 18. API8 Scoring: Security Misconfiguration and Injection Indicators

The engine detects several security misconfiguration and injection-style indicators.

### SQL Injection Indicators

Examples:

```text
union select
select ... from
drop table
delete from
update ... set
or 1=1
information_schema
```

### Cross-Site Scripting Indicators

Examples:

```text
<script>
javascript:
onerror=
onload=
document.cookie
```

### Command Injection Indicators

Examples:

```text
whoami
cat
curl
wget
powershell
cmd.exe
/bin/sh
/bin/bash
```

### Misconfiguration Indicators

Examples:

```text
debug=true
verbose=true
trace=true
stacktrace=true
.env
phpinfo
actuator
```

Score impact varies from:

```text
+20 to +30
```

Mapped category:

```text
API8: Security Misconfiguration
```

Detection reason examples:

```text
SQL injection indicator detected
Cross-site scripting indicator detected
Command injection indicator detected
Security misconfiguration exposure pattern detected
```

---

## 19. API9 Scoring: Improper Inventory Management

The engine detects old, deprecated, debug, or undocumented API exposure indicators.

Examples:

```text
api_version=v1
version=v0
/v1/
/old
/legacy
/deprecated
/swagger
/openapi.json
/api-docs
internal=true
```

Score impact:

```text
+15
```

Mapped category:

```text
API9: Improper Inventory Management
```

Detection reason:

```text
Deprecated, debug, or undocumented API inventory pattern detected
```

---

## 20. API10 Scoring: Unsafe Consumption of APIs

The engine detects unsafe external API consumption indicators.

Examples:

```text
webhook_url=http://example.com/callback
callback_url=http://example.com
external_url=http://example.com
provider_url=http://example.com
partner_api=value
remote_api=value
```

Score impact:

```text
+15
```

Mapped category:

```text
API10: Unsafe Consumption of APIs
```

Detection reason:

```text
Unsafe external API consumption pattern detected
```

---

## 21. Example Normal Request

Command:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/api/echo
```

Expected output:

```json
{
  "risk": {
    "risk_score": 5,
    "risk_level": "LOW",
    "reasons": [
      "Normal GET request baseline risk",
      "Authenticated request context present"
    ],
    "owasp_categories": []
  }
}
```

Interpretation:

```text
This is a low-risk authenticated request.
```

---

## 22. Example Suspicious Request

Command:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected output:

```json
{
  "owasp_categories": [
    "API8: Security Misconfiguration"
  ],
  "risk_score": 35,
  "risk_level": "MEDIUM",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Command injection indicator detected"
  ]
}
```

Interpretation:

```text
The request contains a command injection indicator and should be reviewed by an analyst.
```

---

## 23. False Positive Handling

During testing, the payload:

```text
action=delete
```

initially matched both:

```text
API5: Broken Function Level Authorization
API8: Security Misconfiguration
```

Reason:

The earlier SQL detection logic treated the word `delete` as a generic SQL injection indicator.

Fix:

The SQL detection logic was tightened to detect SQL-style syntax such as:

```text
delete from
drop table
union select
select ... from
update ... set
```

Final verified result:

```text
action=delete -> API5 only
```

This improves detection quality and reduces false positives.

---

## 24. Logging Integration

Every scored request is logged as structured JSON.

Example log:

```json
{
  "event_type": "api_risk_score",
  "source": "api-security-observatory",
  "method": "GET",
  "path": "/api/risk-score",
  "query_string": "q=whoami",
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

These logs are collected by Promtail, stored in Loki, and visualized in Grafana.

---

## 25. Grafana Dashboard Usage

The risk scoring output supports dashboard panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads
* Blocked Attack Feed
* 3-Sigma Anomaly Detection

This allows the project to demonstrate both API security detection and security observability.

---

## 26. Honest Limitations

This scoring model is rule-based and pattern-driven.

It does not include:

* Real user authorization database checks
* Machine learning behavior profiling
* Production IAM integration
* OAuth2/JWT validation
* Full API schema validation
* Context-aware business transaction analysis
* Distributed reputation scoring

These limitations are known and acceptable for this local educational security observability project.

---

## 27. Future Improvements

Future scoring improvements may include:

* Weighted scoring per endpoint criticality
* User identity and role context
* Historical baseline comparison
* API schema-aware validation
* JWT claim inspection
* Redis-backed behavior tracking
* SIEM correlation rules
* ML-assisted anomaly scoring
* Dedicated false-positive suppression rules

---

## 28. Professional Summary

The API risk scoring methodology provides a transparent and explainable way to classify API request risk.

It demonstrates practical skills in:

* API security monitoring
* OWASP API Top 10 mapping
* Detection engineering
* Structured security logging
* Risk-based prioritization
* Gateway-integrated observability
* Analyst-friendly event generation

This methodology is suitable for an industry-inspired cybersecurity portfolio project and clearly shows how API risk can be detected, scored, logged, and visualized.

