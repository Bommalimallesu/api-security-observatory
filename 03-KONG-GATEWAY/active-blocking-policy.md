# Active Blocking Policy

## 1. Purpose

This document explains the active blocking policy implemented in the API Security Observatory project using Kong API Gateway.

The purpose of active blocking is to stop clearly suspicious API requests at the gateway layer before they reach the backend Flask API service.

This supports the defensive workflow of the project:

```text
Prevent -> Detect -> Observe -> Alert -> Validate -> Report
```

Active blocking belongs mainly to the Prevent stage.

---

## 2. Policy Status

| Control                                       | Status          |
| --------------------------------------------- | --------------- |
| Gateway-side active blocking                  | Verified        |
| Blocking implemented in Kong                  | Verified        |
| Malicious payloads blocked before backend API | Verified        |
| SQL injection-style payload blocking          | Verified        |
| XSS-style payload blocking                    | Verified        |
| Path traversal blocking                       | Verified        |
| Sensitive file access blocking                | Verified        |
| Command execution indicator blocking          | Verified        |
| Command download indicator blocking           | Verified        |
| Production-grade WAF replacement              | Not implemented |
| Machine-learning behavioral blocking          | Not implemented |

---

## 3. Where Blocking Happens

Active blocking is enforced at the Kong Gateway layer.

Request flow:

```text
Client / curl / Burp Suite / OWASP ZAP
        |
        v
Kong API Gateway :8000
        |
        v
Active Blocking Logic
        |
        v
Flask API Service :5000
```

If a request matches one of the configured suspicious patterns, Kong returns a blocking response and the request is not allowed to continue to the Flask API.

---

## 4. Gateway Access Points

All external test traffic is sent to Kong:

```text
http://localhost:8000
```

The backend Flask API runs internally inside Docker and is reached through Kong.

Public health check path:

```text
/health
```

Protected API path:

```text
/api
```

Current behavior:

| Path      | Authentication Required | Purpose                                    |
| --------- | ----------------------: | ------------------------------------------ |
| `/health` |                      No | Basic service health validation            |
| `/api`    |                     Yes | Protected API traffic and security testing |

---

## 5. Authentication Behavior

The protected API path requires an API key.

Expected unauthenticated API request:

```cmd
curl http://localhost:8000/api/echo
```

Expected response:

```json
{
  "message": "No API key found in request"
}
```

Expected authenticated API request:

```cmd
curl "http://localhost:8000/api/echo?apikey=observatory-demo-key&q=hello"
```

Expected result:

```text
Request reaches the Flask API and receives a LOW risk response.
```

The Kong key-auth plugin is configured with:

```yaml
hide_credentials: true
```

This means Kong removes the API key before forwarding the request to the backend API. This prevents the backend application from seeing or logging the API key.

---

## 6. Blocking Logic Summary

The active blocking logic inspects the request query string for selected high-risk attack indicators.

Current blocked indicators include:

```text
union
<script>
javascript:
../
/etc/passwd
whoami
curl
wget
cmd.exe
powershell
bash -c
```

Important note:

```text
This is pattern-based lab blocking. It is not a full production WAF.
```

The policy is designed to demonstrate gateway-side defensive control in a local cybersecurity lab.

---

## 7. Blocked Attack Categories

The current active blocking policy covers the following lab-level attack categories:

| Attack Type                        | Example Indicator | Status      |
| ---------------------------------- | ----------------- | ----------- |
| SQL injection-style payload        | `UNION`           | Verified    |
| Cross-site scripting-style payload | `<script>`        | Verified    |
| JavaScript URI abuse               | `javascript:`     | Verified    |
| Path traversal                     | `../`             | Verified    |
| Linux sensitive file access        | `/etc/passwd`     | Verified    |
| Command execution indicator        | `whoami`          | Verified    |
| External download tool indicator   | `curl`, `wget`    | Verified    |
| Windows command shell indicator    | `cmd.exe`         | Implemented |
| PowerShell execution indicator     | `powershell`      | Implemented |
| Linux shell execution indicator    | `bash -c`         | Implemented |

---

## 8. Verified Blocking Tests

### 8.1 Health Check

Test command:

```cmd
curl http://localhost:8000/health
```

Observed response:

```json
{"status":"healthy"}
```

Status:

```text
Verified
```

---

### 8.2 Protected API Without API Key

Test command:

```cmd
curl http://localhost:8000/api/echo
```

Observed response:

```json
{
  "message": "No API key found in request"
}
```

Status:

```text
Verified
```

---

### 8.3 Protected API With API Key

Test command:

```cmd
curl "http://localhost:8000/api/echo?apikey=observatory-demo-key&q=hello"
```

Observed result:

```text
Request successfully reaches the Flask API.
Risk level remains LOW for normal traffic.
```

Status:

```text
Verified
```

---

### 8.4 SQL Injection-Style Payload

Test command:

```cmd
curl "http://localhost:8000/api/echo?q=UNION"
```

Observed response:

```json
{
  "detected_attack": "SQL injection keyword UNION",
  "message": "Request blocked by API Security Observatory"
}
```

Status:

```text
Verified
```

---

### 8.5 Command Execution Indicator

Test command:

```cmd
curl "http://localhost:8000/api/echo?q=whoami"
```

Observed response:

```json
{
  "detected_attack": "Command injection keyword whoami",
  "message": "Request blocked by API Security Observatory"
}
```

Status:

```text
Verified
```

---

### 8.6 Command Download Tool Indicator - curl

Test command:

```cmd
curl "http://localhost:8000/api/echo?q=curl%20http://evil.local"
```

Observed response:

```json
{
  "detected_attack": "Command injection download tool curl",
  "message": "Request blocked by API Security Observatory"
}
```

Status:

```text
Verified
```

---

### 8.7 Command Download Tool Indicator - wget

Test command:

```cmd
curl "http://localhost:8000/api/echo?q=wget%20http://evil.local"
```

Observed response:

```json
{
  "detected_attack": "Command injection download tool wget",
  "message": "Request blocked by API Security Observatory"
}
```

Status:

```text
Verified
```

---

## 9. Blocking Response

When a request is blocked, the gateway returns a JSON response similar to:

```json
{
  "detected_attack": "SQL injection keyword UNION",
  "message": "Request blocked by API Security Observatory"
}
```

The `message` field confirms that the request was denied by the defensive gateway policy.

The `detected_attack` field identifies the matched attack indicator and improves visibility for testing, logging, and reporting.

---

## 10. Kong Log Evidence

Blocked requests generate Kong log entries.

Example log messages:

```text
[BLOCKER] SQL injection keyword UNION detected
[BLOCKER] Command injection keyword whoami detected
[BLOCKER] Command injection download tool curl detected
[BLOCKER] Command injection download tool wget detected
```

These logs are collected through the observability stack:

```text
Kong Container Logs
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

---

## 11. Grafana Visibility

Blocked attacks can be viewed in Grafana using Loki.

Working LogQL query:

```logql
{service_name="observatory-kong", stream="stderr"} |= "[BLOCKER]"
```

This query supports the blocked attack visibility workflow in the Grafana dashboard.

Implemented dashboard panel:

```text
Blocked Attack Feed
```

Status:

```text
Verified
```

---

## 12. Security Value

The active blocking policy demonstrates an important API security principle:

```text
Block obvious malicious traffic as early as possible.
```

Instead of allowing attack-like requests to reach the application layer, Kong blocks them at the gateway.

This provides:

* Reduced backend exposure
* Centralized enforcement point
* Faster rejection of suspicious requests
* Cleaner backend application logs
* Gateway-level evidence for investigation
* Visibility into blocked attack attempts through Loki and Grafana

---

## 13. Relationship With Risk Scoring

The active blocking policy and the API risk scoring engine are separate but complementary controls.

| Component            | Purpose                                                                      |
| -------------------- | ---------------------------------------------------------------------------- |
| Kong active blocking | Blocks clearly malicious patterns before backend access                      |
| Flask risk engine    | Scores allowed requests and maps suspicious behavior to OWASP API categories |

Important distinction:

```text
Blocked requests may not reach the Flask risk scoring engine.
Allowed suspicious requests may still be scored and logged by the API service.
```

This design creates a layered defensive approach.

---

## 14. Current Limitations

This blocking policy is suitable for a local educational cybersecurity lab, but it is not a full enterprise WAF.

Current limitations:

* Blocking is based on simple pattern matching.
* It currently inspects selected query-string indicators.
* It does not perform full request normalization like a commercial WAF.
* It does not parse every request body format.
* It does not include advanced behavioral analytics.
* It does not include automatic rule tuning.
* It does not include threat intelligence feeds.
* It does not include full false-positive management.
* It does not replace production API security controls.

---

## 15. Not Implemented

The following should not be claimed as completed:

* Full production WAF
* Cloud-based API protection
* Machine-learning detection engine
* OAuth2/JWT/mTLS enforcement
* Dynamic threat intelligence integration
* Automatic remediation workflows
* Kubernetes ingress policy enforcement

---

## 16. Future Improvements

The following improvements can be added later:

* Move blocking patterns into a dedicated reusable policy file.
* Add more OWASP API Top 10 payload coverage.
* Add configurable block and monitor modes.
* Add severity labels for each blocked pattern.
* Add allowlist support to reduce false positives.
* Add gateway-level response header tuning.
* Add automated active blocking regression tests.
* Integrate active blocking tests with CI/CD validation.
* Add production-grade WAF or API security gateway controls.
* Add SIEM forwarding for blocked attack events.

---

## 17. Final Assessment

The Kong active blocking policy was successfully implemented and verified in the local Docker lab.

It demonstrates that the API Security Observatory can block selected high-risk attack indicators at the gateway layer before they reach the backend API.

Final status:

```text
Gateway-side active blocking: Verified
Kong log evidence: Verified
Grafana visibility: Verified
Production WAF replacement: Not implemented
Future production hardening: Future improvement
```

This is a strong and honest defensive control for a cybersecurity portfolio project.
