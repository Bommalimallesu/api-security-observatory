# OWASP API Top 10 Verification

## 1. Purpose

This document records the verification of OWASP API Security Top 10 detection coverage in the **API Security Observatory** project.

The purpose of this file is to provide clear evidence that each OWASP API Top 10 category was tested using controlled API requests against the local lab environment.

---

## 2. Verification Scope

The verification was performed against the local API gateway endpoint:

```text
http://localhost:8000
```

All requests were sent through Kong Gateway using the configured API key:

```http
apikey: observatory-demo-key
```

The verified endpoint was:

```text
/api/risk-score
```

This endpoint returns:

```text
risk_score
risk_level
reasons
owasp_categories
timestamp
```

---

## 3. Test Environment

| Component    | Status                                   |
| ------------ | ---------------------------------------- |
| Kong Gateway | Running                                  |
| Flask API    | Running                                  |
| Prometheus   | Running                                  |
| Loki         | Running                                  |
| Promtail     | Running                                  |
| Grafana      | Running                                  |
| Burp Suite   | Used for manual validation               |
| OWASP ZAP    | Used for manual and automated validation |

---

## 4. Verification Command Format

Each test followed this pattern:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?<payload>"
```

Expected result:

```text
The response must include the correct OWASP API category inside owasp_categories.
```

---

## 5. OWASP API Top 10 Verification Table

| OWASP API Category                                   | Test Payload                              | Expected Category | Status   |
| ---------------------------------------------------- | ----------------------------------------- | ----------------- | -------- |
| API1 Broken Object Level Authorization               | `user_id=1002`                            | API1              | Verified |
| API2 Broken Authentication                           | `token=abc123`                            | API2              | Verified |
| API3 Broken Object Property Level Authorization      | `role=admin`                              | API3              | Verified |
| API4 Unrestricted Resource Consumption               | `limit=10000`                             | API4              | Verified |
| API5 Broken Function Level Authorization             | `action=delete`                           | API5              | Verified |
| API6 Unrestricted Access to Sensitive Business Flows | `coupon=FREE100`                          | API6              | Verified |
| API7 Server Side Request Forgery                     | `url=http://127.0.0.1/admin`              | API7              | Verified |
| API8 Security Misconfiguration                       | `debug=true`                              | API8              | Verified |
| API9 Improper Inventory Management                   | `api_version=v1`                          | API9              | Verified |
| API10 Unsafe Consumption of APIs                     | `webhook_url=http://example.com/callback` | API10             | Verified |

---

## 6. API1 Verification

### Test Objective

Detect object identifier access patterns that may indicate Broken Object Level Authorization.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?user_id=1002"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API1: Broken Object Level Authorization"
  ],
  "risk_score": 20,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 7. API2 Verification

### Test Objective

Detect authentication-related exposure patterns such as tokens or credentials.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?token=abc123"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API2: Broken Authentication"
  ],
  "risk_score": 20,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 8. API3 Verification

### Test Objective

Detect sensitive property manipulation attempts such as role or privilege changes.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?role=admin"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API3: Broken Object Property Level Authorization"
  ],
  "risk_score": 25,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 9. API4 Verification

### Test Objective

Detect resource abuse indicators such as excessive limit or large request behavior.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?limit=10000"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API4: Unrestricted Resource Consumption"
  ],
  "risk_score": 25,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 10. API5 Verification

### Test Objective

Detect access to privileged or administrative actions.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?action=delete"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API5: Broken Function Level Authorization"
  ],
  "risk_score": 25,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

### Note

A previous false positive also mapped this payload to API8 because the word `delete` was treated as a SQL injection keyword. This was corrected by tightening the SQL injection detection pattern from broad keyword matching to more specific SQL syntax patterns such as:

```text
delete from
drop table
union select
select ... from
```

---

## 11. API6 Verification

### Test Objective

Detect sensitive business flow abuse indicators such as coupon, checkout, OTP, wallet, or password reset abuse.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?coupon=FREE100"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API6: Unrestricted Access to Sensitive Business Flows"
  ],
  "risk_score": 25,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 12. API7 Verification

### Test Objective

Detect Server Side Request Forgery indicators such as localhost, internal IPs, metadata endpoints, and external callback URLs.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?url=http://127.0.0.1/admin"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API7: Server Side Request Forgery"
  ],
  "risk_score": 30,
  "risk_level": "MEDIUM"
}
```

### Status

```text
Verified
```

---

## 13. API8 Verification

### Test Objective

Detect security misconfiguration and injection-style indicators.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?debug=true"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API8: Security Misconfiguration",
    "API9: Improper Inventory Management"
  ],
  "risk_score": 40,
  "risk_level": "MEDIUM"
}
```

### Status

```text
Verified
```

### Note

The payload `debug=true` can reasonably map to both API8 and API9 because debug exposure is both a configuration weakness and an inventory/exposure concern.

---

## 14. API9 Verification

### Test Objective

Detect old, deprecated, debug, or versioned API inventory indicators.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?api_version=v1"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API9: Improper Inventory Management"
  ],
  "risk_score": 20,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 15. API10 Verification

### Test Objective

Detect unsafe external API consumption indicators such as webhook, callback, provider, integration, partner, or external API URLs.

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?webhook_url=http://example.com/callback"
```

### Verified Result

```json
{
  "owasp_categories": [
    "API10: Unsafe Consumption of APIs"
  ],
  "risk_score": 20,
  "risk_level": "LOW"
}
```

### Status

```text
Verified
```

---

## 16. Additional Injection Verification

### Command Injection Indicator

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Verified result:

```json
{
  "owasp_categories": [
    "API8: Security Misconfiguration"
  ],
  "risk_score": 35,
  "risk_level": "MEDIUM",
  "reasons": [
    "Command injection indicator detected"
  ]
}
```

---

## 17. Active Blocking Verification

Some high-confidence payloads are blocked directly by Kong before reaching the Flask API.

### SQL Injection-Style Payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

Expected HTTP status:

```text
403 Forbidden
```

### Path Traversal Payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Expected response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

Expected HTTP status:

```text
403 Forbidden
```

---

## 18. Validation Tools Used

This verification was completed using:

| Tool                 | Purpose                              |
| -------------------- | ------------------------------------ |
| curl                 | Command-line functional testing      |
| Burp Suite Community | Manual request validation            |
| OWASP ZAP            | Manual and automated scan validation |
| Docker logs          | Backend and gateway log verification |
| Loki                 | Centralized log search               |
| Grafana              | Dashboard validation                 |
| Prometheus           | Gateway metric validation            |

---

## 19. Evidence Locations

Recommended evidence storage:

```text
10-EVIDENCE-VAULT/owasp-api-top10/
10-EVIDENCE-VAULT/burp/
10-EVIDENCE-VAULT/zap/
10-EVIDENCE-VAULT/grafana/
```

Recommended proof files:

```text
api1-proof.txt
api2-proof.txt
api3-proof.txt
api4-proof.txt
api5-proof.txt
api6-proof.txt
api7-proof.txt
api8-proof.txt
api9-proof.txt
api10-proof.txt
```

---

## 20. Honest Limitations

This verification confirms that the current project detects controlled OWASP API Top 10-style indicators.

It does not prove:

* Real authorization enforcement against a production identity system
* Real business workflow abuse detection using transaction history
* Complete prevention of all API attacks
* Production-grade API security posture
* Complete WAF replacement capability

The project is best described as an **industry-inspired API security monitoring and detection lab**.

---

## 21. Final Verification Summary

All OWASP API Top 10 categories were successfully mapped and verified in the API Security Observatory.

```text
API1  Verified
API2  Verified
API3  Verified
API4  Verified
API5  Verified
API6  Verified
API7  Verified
API8  Verified
API9  Verified
API10 Verified
```

This confirms that the project meets the required deliverable of OWASP API Top 10 risk detection and API risk scoring.

