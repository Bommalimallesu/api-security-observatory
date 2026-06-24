# API8: Security Misconfiguration

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Security Misconfiguration**.

Security Misconfiguration occurs when an API, gateway, server, framework, or supporting infrastructure is deployed with insecure settings, exposed debug behavior, missing security headers, unsafe defaults, or weak hardening.

---

## 2. Security Meaning

Security Misconfiguration is a broad API security risk.

It can include:

* Debug mode exposure
* Verbose error messages
* Stack traces
* Missing security headers
* Exposed configuration files
* Unsafe server defaults
* Exposed admin routes
* Exposed framework endpoints
* Weak gateway policy configuration
* Injection-style payload exposure
* Unnecessary service information leakage

In real-world environments, misconfiguration often becomes an entry point for attackers.

---

## 3. Project Detection Scope

In this project, API8 detection is implemented as a **risk indicator**.

The risk engine detects security misconfiguration and injection-style indicators in:

* Query string
* Request body
* Request path
* Request headers

The project also uses OWASP ZAP to identify common hardening issues such as missing security headers or server information exposure.

---

## 4. Detection Logic

The risk engine checks for misconfiguration indicators such as:

```text
debug=true
debug=1
verbose=true
trace=true
stacktrace=true
stack_trace=true
.env
config
phpinfo
actuator
server-status
```

When these patterns are detected, the request may be mapped to:

```text
API8: Security Misconfiguration
```

---

## 5. Injection-Style Indicators

In this project, injection-style indicators are also mapped to API8 because they represent unsafe input handling or exposed application behavior.

### SQL Injection Indicators

```text
union select
select from
drop table
delete from
update set
or 1=1
information_schema
```

### Cross-Site Scripting Indicators

```text
<script>
javascript:
onerror=
onload=
document.cookie
```

### Command Injection Indicators

```text
whoami
cat /etc/passwd
cmd.exe
powershell
/bin/sh
/bin/bash
curl
wget
```

---

## 6. Scoring Behavior

Security misconfiguration and injection-style indicators add risk points depending on severity.

| Indicator Type                 | Score Impact |
| ------------------------------ | -----------: |
| Debug or verbose exposure      |          +20 |
| SQL injection indicator        |          +30 |
| XSS indicator                  |          +25 |
| Command injection indicator    |          +30 |
| Sensitive file/config exposure |          +25 |

Detection reasons may include:

```text
Security misconfiguration exposure pattern detected
SQL injection indicator detected
Cross-site scripting indicator detected
Command injection indicator detected
Sensitive file or configuration exposure pattern detected
```

---

## 7. Verification Command: Debug Exposure

Use this command to verify API8 detection using a debug-style payload:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?debug=true"
```

---

## 8. Verified Result: Debug Exposure

The project returned:

```json
{
  "owasp_categories": [
    "API8: Security Misconfiguration",
    "API9: Improper Inventory Management"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Security misconfiguration exposure pattern detected",
    "Deprecated, debug, or undocumented API inventory pattern detected"
  ],
  "risk_level": "MEDIUM",
  "risk_score": 40
}
```

Status:

```text
Verified
```

### Note

The payload `debug=true` can reasonably map to both API8 and API9.

| Category | Reason                                                                                |
| -------- | ------------------------------------------------------------------------------------- |
| API8     | Debug exposure is a security configuration weakness                                   |
| API9     | Debug exposure can also represent improper API inventory or exposed internal behavior |

---

## 9. Verification Command: Command Injection Indicator

Use this command to verify command injection indicator detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

---

## 10. Verified Result: Command Injection Indicator

The project returned:

```json
{
  "owasp_categories": [
    "API8: Security Misconfiguration"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Command injection indicator detected"
  ],
  "risk_level": "MEDIUM",
  "risk_score": 35
}
```

Status:

```text
Verified
```

---

## 11. Active Blocking for High-Confidence Payloads

Some API8-related payloads are blocked directly at the Kong Gateway layer.

Examples:

```text
UNION
<script>
javascript:
../../
cat /etc/passwd
curl
wget
```

These are handled by the active blocking policy before they reach the Flask API.

---

## 12. Active Blocking Verification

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

Expected status:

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

Expected status:

```text
403 Forbidden
```

---

## 13. OWASP ZAP Findings

OWASP ZAP validation identified common hardening issues during testing.

Observed findings included:

```text
Server leaks version information through the Server header
X-Content-Type-Options header missing
```

The project then added security headers in the Flask API response layer.

Configured headers:

```text
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store
Pragma: no-cache
```

This documents the improvement cycle from scan finding to mitigation.

---

## 14. Why This Matters

Security misconfiguration is dangerous because it can expose internal behavior, weaken security controls, or provide attackers with useful information.

Possible impact includes:

* Information disclosure
* Easier vulnerability discovery
* Debug endpoint exposure
* Configuration file exposure
* Reduced browser-side protection
* Weak API hardening
* Unsafe error handling
* Increased attack surface

---

## 15. How This Project Handles It

The API Security Observatory handles API8 using the following layered approach:

```text
Client sends suspicious request
        v
Kong Gateway applies authentication
        v
Kong blocks high-confidence malicious payloads
        v
Flask API receives allowed requests
        v
Risk engine detects misconfiguration or injection indicators
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores events
        v
Grafana displays API8 detections
```

---

## 16. Dashboard Visibility

API8 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Blocked Attack Feed
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API8"
```

Blocked attack query:

```logql
{service_name="observatory-kong", stream="stderr"} |= "[BLOCKER]"
```

---

## 17. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api8-proof.txt
```

Recommended screenshots:

```text
10-EVIDENCE-VAULT\screenshots\api8-security-misconfiguration.png
10-EVIDENCE-VAULT\screenshots\zap-security-header-finding.png
10-EVIDENCE-VAULT\screenshots\blocked-sqli-payload.png
```

Suggested evidence should include:

* Debug test command
* Command injection indicator command
* API response
* Risk score
* OWASP category
* ZAP finding screenshot
* Security header verification
* Grafana dashboard screenshot if available

---

## 18. Honest Limitation

This project detects common misconfiguration and injection-style indicators, but it does not provide full production hardening.

It does not currently include:

* Full WAF rule management
* Complete secure header policy for every environment
* TLS termination hardening
* Secret management through a vault
* Production IAM integration
* Runtime application self-protection
* Full vulnerability management lifecycle
* Complete server banner removal from every layer

This project demonstrates detection, validation, and partial hardening in a local lab environment.

---

## 19. Production Improvement

For production maturity, API8 protection should include:

* Disable debug mode everywhere
* Remove unnecessary server version exposure
* Enforce secure headers at gateway and application layers
* Use TLS with strong configuration
* Store secrets in a vault
* Remove unused endpoints
* Harden container images
* Add dependency scanning
* Add image vulnerability scanning
* Add SAST and DAST in CI/CD
* Add centralized misconfiguration alerts
* Apply least-privilege service configuration

---

## 20. Professional Summary

API8 detection in this project identifies security misconfiguration indicators, debug exposure patterns, injection-style payloads, and hardening issues found during OWASP ZAP validation.

The implementation demonstrates a practical security improvement workflow:

```text
Detect -> Validate -> Log -> Visualize -> Improve -> Document
```

This supports the API Security Observatory's objective of building an industry-inspired API security monitoring and validation project with clear evidence of security controls and limitations.

