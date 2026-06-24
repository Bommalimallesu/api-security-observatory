# Burp Suite Validation

## 1. Purpose

This document records the API Security Observatory validation performed using **Burp Suite Community Edition**.

Burp Suite was used to manually test API requests, inspect HTTP responses, and confirm gateway-level security behavior.

The validation focused on what was actually tested in the project:

* Authenticated health check request
* Active blocking behavior
* SQL injection-style payload blocking
* Path traversal payload blocking
* OWASP API Top 10 risk-score response
* HTTP status and response behavior

---

## 2. Tool Used

```text
Tool: Burp Suite Community Edition
Purpose: Manual API security testing
Testing Mode: Repeater-based HTTP request validation
Target Gateway: http://localhost:8000
```

---

## 3. Environment

The Burp Suite validation was performed against the local Docker lab.

```text
Project Path: D:\api-security-observatory-
Kong Gateway URL: http://localhost:8000
API Key Header: apikey: observatory-demo-key
```

---

## 4. Validation Principle

Burp Suite was used to manually send HTTP requests through Kong Gateway and observe the exact HTTP response.

Validation flow:

```text
Create request in Burp -> Send request through Kong -> Inspect status code and response body -> Record evidence
```

---

## 5. Important Request Format

When using Burp Repeater, the request must include a blank line after the headers.

Correct structure:

```http
GET /health HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key

```

The blank line at the end is important because it separates headers from the request body.

---

## 6. Health Check Validation

### Request

```http
GET /health HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key

```

### Verified Response

```json
{
  "status": "healthy"
}
```

### Result

```text
PASS
```

### Explanation

This confirmed that Burp Suite could successfully send authenticated requests through Kong Gateway to the Flask API backend.

---

## 7. SQL Injection-Style Blocking Validation

### Request

```http
GET /api/echo?q=UNION HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key

```

### Verified Behavior

The request was blocked by the gateway.

Verified response body:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Result

```text
PASS
```

### Explanation

This confirmed that the tested SQL injection-style keyword was blocked before normal backend processing.

---

## 8. Path Traversal Blocking Validation

### Request

```http
GET /api/echo?q=../../etc/passwd HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key

```

### Verified Behavior

The request was blocked by the gateway.

Verified response body:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Result

```text
PASS
```

### Explanation

This confirmed that the tested path traversal-style payload was blocked by the active blocking logic.

---

## 9. XSS-Style Blocking Validation

### Request

```http
GET /api/echo?q=<script>alert(1)</script> HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key

```

### Verified Behavior

The request was blocked by the gateway.

Expected blocked response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Result

```text
PASS
```

### Explanation

This confirmed that the tested script-tag payload was blocked by the gateway-level blocking logic.

---

## 10. Risk Score Validation

### Request

```http
GET /api/risk-score?q=whoami HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key

```

### Verified Result

The response showed medium risk behavior for suspicious command-style input.

Verified response included:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

### Result

```text
PASS
```

### Explanation

This confirmed that the API risk-score endpoint could classify suspicious API input and return a risk assessment.

---

## 11. HTTP Response Observations

Burp Suite was useful because it showed:

```text
HTTP method
Request path
Request headers
Response status
Response headers
Response body
Gateway behavior
Blocking behavior
```

This helped confirm that the security behavior was visible at the HTTP level, not only through logs.

---

## 12. Evidence to Capture

Recommended screenshots:

```text
10-EVIDENCE-VAULT\burp\burp-health-check-200.png
10-EVIDENCE-VAULT\burp\burp-union-blocked-403.png
10-EVIDENCE-VAULT\burp\burp-path-traversal-blocked-403.png
10-EVIDENCE-VAULT\burp\burp-risk-score-whoami.png
```

Recommended notes file:

```text
10-EVIDENCE-VAULT\burp\burp-validation-notes.md
```

---

## 13. Burp Validation Summary

| Test Case                       | Expected Behavior            | Result |
| ------------------------------- | ---------------------------- | ------ |
| Authenticated `/health` request | API returns healthy response | PASS   |
| `UNION` payload                 | Gateway blocks request       | PASS   |
| Path traversal payload          | Gateway blocks request       | PASS   |
| Script tag payload              | Gateway blocks request       | PASS   |
| `whoami` risk-score test        | API returns medium risk      | PASS   |

---

## 14. False Positive Considerations

Some Burp requests were intentionally malicious for lab validation.

These tests should not be interpreted as real external attacks when performed by the project owner during controlled testing.

Controlled testing examples:

```text
UNION
../../etc/passwd
<script>alert(1)</script>
whoami
```

---

## 15. Honest Limitations

Burp Suite validation was manual and focused on selected test cases.

Limitations:

```text
Burp Suite Community Edition does not provide the same automation depth as Burp Suite Professional.
This validation does not prove protection against every attack.
Only selected payloads were tested.
Testing was performed in a local Docker lab.
Manual validation depends on correct request formatting.
```

---

## 16. Professional Summary

Burp Suite validation confirmed that the API Security Observatory responds correctly to authenticated requests, blocks tested malicious payloads at the gateway layer, and exposes risk-scoring behavior for suspicious API input.

This provides practical HTTP-level security testing evidence for the project.

