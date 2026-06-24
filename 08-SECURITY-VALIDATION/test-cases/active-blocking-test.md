# Active Blocking Test

## 1. Test Case Name

```text
Kong Active Blocking Validation
```

---

## 2. Purpose

This test verifies that Kong Gateway blocks suspicious API payloads before they are processed normally by the backend Flask API.

The active blocking logic is designed to detect and reject selected malicious payload patterns during request processing.

---

## 3. Test Scope

| Field                   | Value                              |
| ----------------------- | ---------------------------------- |
| Test Type               | Gateway active blocking validation |
| Gateway                 | Kong API Gateway                   |
| Backend                 | Flask API                          |
| Endpoint                | `/api/echo`                        |
| Method                  | GET                                |
| Authentication Required | Yes                                |
| API Key Header          | `apikey: observatory-demo-key`     |
| Expected Control        | Block suspicious payloads          |

---

## 4. Tested Payload Categories

The project validation confirmed blocking behavior for tested payloads such as:

```text
UNION
../../etc/passwd
<script>alert(1)</script>
```

These payloads represent SQL injection-style, path traversal-style, and XSS-style testing patterns.

---

## 5. SQL Injection-Style Blocking Test

### Command

```cmd
cd /d D:\api-security-observatory-

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

### Verified Response

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Test Result

```text
PASS
```

### Explanation

This confirms that the tested `UNION` payload was blocked by the gateway active blocking logic.

---

## 6. Path Traversal Blocking Test

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

### Verified Response

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Test Result

```text
PASS
```

### Explanation

This confirms that the tested path traversal-style payload was blocked by the gateway before normal API processing.

---

## 7. XSS-Style Blocking Test

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

### Expected Response

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Test Result

```text
PASS
```

### Explanation

This confirms that the tested script-tag payload is handled as a blocked request by the active blocking logic.

---

## 8. Expected Gateway Behavior

For blocked payloads, the gateway should return:

```text
HTTP 403-style blocking behavior
```

Expected body:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

---

## 9. Expected Log Evidence

The Kong logs should contain blocker evidence for blocked payloads.

Example log patterns:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

Command to check Kong logs:

```cmd
docker logs observatory-kong --tail 100
```

---

## 10. What This Confirms

This test confirms that:

```text
Kong is inspecting incoming requests.
Suspicious payloads are blocked before normal backend processing.
The backend API is protected by a gateway-level blocking layer.
Blocked requests generate observable security events.
The project can demonstrate active defensive API security behavior.
```

---

## 11. Failure Conditions

This test fails if:

```text
A blocked payload reaches the backend normally.
The response returns /api/echo output instead of the blocked message.
Kong does not generate blocker logs.
The API key is missing and authentication blocks the request before active blocking can be tested.
The route is not matched.
The Docker stack is not running.
```

---

## 12. Troubleshooting Commands

Check running containers:

```cmd
docker compose ps
```

Check Kong logs:

```cmd
docker logs observatory-kong --tail 100
```

Check API logs:

```cmd
docker logs observatory-api --tail 50
```

Restart Kong:

```cmd
docker compose restart kong
```

Restart full stack:

```cmd
docker compose up -d
```

---

## 13. Evidence to Capture

Recommended evidence files:

```text
10-EVIDENCE-VAULT\active-blocking\union-blocked-output.txt
10-EVIDENCE-VAULT\active-blocking\path-traversal-blocked-output.txt
10-EVIDENCE-VAULT\active-blocking\xss-blocked-output.txt
10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

Recommended screenshots:

```text
07-GRAFANA-DASHBOARDS\screenshots\blocked-attack-feed.png
10-EVIDENCE-VAULT\active-blocking\blocked-attack-validation.png
```

---

## 14. Related Dashboard Evidence

Blocked attack activity is expected to appear in Grafana/Loki-based dashboards when logs are ingested correctly.

Related dashboard screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\blocked-attack-feed.png
```

Related alert rule:

```text
07-GRAFANA-DASHBOARDS\alert-rules\active-attack-campaign-alert.md
```

---

## 15. False Positive Considerations

The active blocking logic can trigger during controlled lab testing.

Examples:

```text
Burp Suite validation
OWASP ZAP validation
Curl payload testing
Manual attack simulation
Dashboard demo activity
```

In this project, these events are expected when intentionally validating the security controls.

---

## 16. Honest Limitations

This active blocking test validates only the specific payload patterns tested in the local lab.

Limitations:

```text
This does not prove protection against every SQL injection technique.
This does not prove protection against every XSS payload.
This does not prove protection against every path traversal variation.
Payload matching is pattern-based.
The test is local-lab validation, not production WAF certification.
Additional payload coverage would be required for production hardening.
```

---

## 17. Professional Summary

The active blocking test confirms that the API Security Observatory can block selected suspicious API payloads at the Kong Gateway layer.

This demonstrates an active defensive control where malicious-looking requests are rejected before they are processed normally by the backend API service.

