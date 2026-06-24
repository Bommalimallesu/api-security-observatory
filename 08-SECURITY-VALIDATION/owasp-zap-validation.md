# OWASP ZAP Validation

## 1. Purpose

This document records the API Security Observatory validation performed using **OWASP ZAP**.

OWASP ZAP was used to test API behavior, inspect HTTP responses, validate blocked payload behavior, and identify security hardening findings.

This document includes only the validation activities actually performed in the local lab.

---

## 2. Tool Used

```text
Tool: OWASP ZAP
Purpose: API security validation
Testing Environment: Local Docker lab
Target Gateway: http://localhost:8000
```

---

## 3. Validation Scope

OWASP ZAP validation covered:

```text
Normal API request behavior
Blocked malicious payload behavior
Risk-score endpoint behavior
Security header observations
Automated scan findings
```

---

## 4. Environment

```text
Project Path: D:\api-security-observatory-
Kong Gateway URL: http://localhost:8000
API Key Header: apikey: observatory-demo-key
Backend API: Flask API behind Kong
```

---

## 5. Validation Principle

The ZAP validation followed this flow:

```text
Send request through ZAP -> Observe response -> Confirm gateway/API behavior -> Record finding or evidence
```

ZAP was not used to attack a public system. It was used only against the local project environment.

---

## 6. Health Check Validation

### Target

```text
http://localhost:8000/health
```

### Required Header

```text
apikey: observatory-demo-key
```

### Verified Behavior

The authenticated health check returned a successful response.

Expected response:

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

This confirmed that ZAP could reach the protected API through Kong when the correct API key was supplied.

---

## 7. Normal API Echo Validation

### Target

```text
http://localhost:8000/api/echo
```

### Required Header

```text
apikey: observatory-demo-key
```

### Verified Behavior

The normal API echo request responded successfully.

Expected behavior:

```text
The API returned request details without triggering active blocking.
```

### Result

```text
PASS
```

---

## 8. SQL Injection-Style Blocking Validation

### Target

```text
http://localhost:8000/api/echo?q=UNION
```

### Required Header

```text
apikey: observatory-demo-key
```

### Verified Behavior

The payload was blocked by the gateway.

Expected response:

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

This confirmed that the tested SQL injection-style payload was blocked before normal backend processing.

---

## 9. Path Traversal Blocking Validation

### Target

```text
http://localhost:8000/api/echo?q=../../etc/passwd
```

### Required Header

```text
apikey: observatory-demo-key
```

### Verified Behavior

The path traversal-style payload was blocked.

Expected response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Result

```text
PASS
```

---

## 10. Risk Score Endpoint Validation

### Target

```text
http://localhost:8000/api/risk-score?q=whoami
```

### Required Header

```text
apikey: observatory-demo-key
```

### Verified Behavior

The endpoint returned a medium-risk result for suspicious command-style input.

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

---

## 11. Automated Scan Findings

OWASP ZAP identified hardening-related findings during validation.

Verified findings included:

```text
Server header/version disclosure
Missing X-Content-Type-Options header
```

These findings were useful because they showed that the API response layer needed security header hardening.

---

## 12. Security Header Hardening

After ZAP identified missing security header behavior, security headers were added to the Flask API response layer.

Headers added included:

```text
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store
Pragma: no-cache
```

This improved the API's HTTP response hardening posture.

---

## 13. Evidence to Capture

Recommended screenshots:

```text
10-EVIDENCE-VAULT\zap\zap-health-check-result.png
10-EVIDENCE-VAULT\zap\zap-union-blocked-result.png
10-EVIDENCE-VAULT\zap\zap-path-traversal-blocked-result.png
10-EVIDENCE-VAULT\zap\zap-alerts-summary.png
10-EVIDENCE-VAULT\zap\zap-security-header-findings.png
```

Recommended notes file:

```text
10-EVIDENCE-VAULT\zap\zap-validation-notes.md
```

---

## 14. ZAP Validation Summary

| Test Case                  | Expected Behavior             | Result |
| -------------------------- | ----------------------------- | ------ |
| Authenticated health check | API returns healthy response  | PASS   |
| Normal echo endpoint       | API responds normally         | PASS   |
| `UNION` payload            | Gateway blocks request        | PASS   |
| Path traversal payload     | Gateway blocks request        | PASS   |
| `whoami` risk-score test   | API returns medium risk       | PASS   |
| Security header review     | Hardening findings identified | PASS   |

---

## 15. False Positive Considerations

ZAP findings must be reviewed manually.

Some findings may be hardening recommendations rather than confirmed exploitable vulnerabilities.

In this project, the confirmed ZAP observations were treated as security-hardening opportunities, not as proof of exploitation.

---

## 16. Honest Limitations

The OWASP ZAP validation was performed in a local lab environment.

Limitations:

```text
ZAP validation does not prove the API is secure against all attacks.
ZAP automated scanning may miss logic flaws.
ZAP findings require manual review.
The tested environment is local Docker, not production.
Only selected endpoints and payloads were validated.
Authentication was handled using the configured demo API key.
```

---

## 17. Professional Summary

OWASP ZAP validation confirmed that the API Security Observatory responds correctly to normal API requests, blocks tested malicious payloads through Kong Gateway, returns risk-score output for suspicious input, and exposes useful security-hardening observations.

This validation supports the project's goal of demonstrating practical API security testing and blue-team evidence collection in a controlled local lab.

