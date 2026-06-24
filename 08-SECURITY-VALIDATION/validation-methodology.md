# Security Validation Methodology

## 1. Purpose

This document explains the validation methodology used for the **API Security Observatory** project.

The goal is to show how the project was tested honestly using commands, browser-based security tools, API requests, gateway responses, metrics, logs, dashboards, and alerting evidence.

This document only describes validation activities performed in the local Docker lab.

---

## 2. Project Validation Scope

The validation covered the following areas:

| Area                     | Validation Focus                                                 |
| ------------------------ | ---------------------------------------------------------------- |
| API Service              | Confirm backend API routes respond correctly                     |
| Kong Gateway             | Confirm API routing, authentication, rate limiting, and blocking |
| Active Blocking          | Confirm malicious payloads are blocked before reaching the API   |
| OWASP API Top 10 Mapping | Confirm risk-scoring behavior for suspicious API input           |
| Prometheus               | Confirm Kong metrics are available                               |
| Grafana                  | Confirm dashboard and alerting visibility                        |
| Burp Suite               | Confirm manual HTTP security testing                             |
| OWASP ZAP                | Confirm automated/manual security validation                     |
| Compliance Report        | Confirm security report generation                               |

---

## 3. Local Lab Environment

The project was validated in a local Docker-based lab environment.

```text
Project Path: D:\api-security-observatory-
Kong Gateway: http://localhost:8000
Kong Admin / Metrics: http://localhost:8001
Grafana: http://localhost:3000
Prometheus: http://localhost:9090
Loki: http://localhost:3100
```

---

## 4. Validation Principle

The validation approach follows this flow:

```text
Send controlled request -> Observe gateway response -> Check logs/metrics -> Capture evidence
```

This ensures each security control is tested in a practical way.

---

## 5. Verified API Key

The API key used during testing was:

```text
observatory-demo-key
```

Authenticated requests used this header:

```text
apikey: observatory-demo-key
```

---

## 6. Functional API Validation

The `/health` endpoint was used to confirm that the API was reachable through Kong.

Command:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Verified response:

```json
{
  "status": "healthy"
}
```

This confirms that Kong successfully routes authenticated traffic to the backend API service.

---

## 7. Authentication Validation

Authentication was tested by sending a request without the API key.

Command:

```cmd
curl http://localhost:8000/health
```

Verified behavior:

```text
No API key found in request
```

This confirms that unauthenticated traffic is blocked by the gateway.

---

## 8. Rate Limiting Validation

Rate limiting was tested by sending repeated authenticated requests.

Command used:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Verified behavior:

```text
API rate limit exceeded
```

This confirms that Kong rate limiting is active in the project.

---

## 9. Active Blocking Validation

Active blocking was validated by sending suspicious payloads through Kong.

SQL injection-style payload:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Verified response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

Path traversal-style payload:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Verified response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

This confirms that the gateway blocks suspicious payloads before they are processed normally by the backend API.

---

## 10. OWASP API Top 10 Risk Validation

The risk-score endpoint was used to test suspicious input classification.

Command:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Verified result included:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

This validates the project's risk-scoring logic for suspicious API input.

---

## 11. Prometheus Validation

Prometheus was validated by checking Kong metrics.

Command:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Verified metric:

```text
kong_nginx_requests_total
```

Prometheus also showed the metric:

```text
kong_nginx_requests_total{instance="kong:8001", job="kong", node_id="cf30b244-c438-4558-9902-7e25a7de93cc", subsystem="http"}
```

This confirms that Kong metrics are available for dashboarding and alerting.

---

## 12. Grafana Validation

Grafana was used to visualize and alert on project telemetry.

Verified Grafana areas include:

```text
Dashboards
Alert rules
Notification configuration
Prometheus data source
```

Grafana alert rules were created/exported for:

```text
CRITICAL - Active Attack Campaign
HIGH - API Traffic Spike
CRITICAL - Kong Gateway Down
API Traffic 3-Sigma Anomaly Detected
```

Exported alert rules are stored at:

```text
07-GRAFANA-DASHBOARDS\exports\grafana-alert-rules.json
```

---

## 13. Burp Suite Validation

Burp Suite was used for manual HTTP request validation.

Validated behavior included:

```text
Authenticated /health request returned 200 OK.
UNION payload was blocked with 403 behavior.
Path traversal payload was blocked.
Risk-score route returned MEDIUM risk for whoami-style command indicator.
```

Burp Suite confirmed request and response behavior at the HTTP level.

---

## 14. OWASP ZAP Validation

OWASP ZAP was used for additional API security validation.

Validated observations included:

```text
Normal API endpoints responded successfully.
Blocked payloads were rejected by the gateway.
ZAP identified server header/version disclosure.
ZAP identified missing X-Content-Type-Options before hardening.
```

Security headers were later added to the Flask API response layer as part of project hardening.

---

## 15. Compliance Report Validation

The compliance reporting script was tested.

Command:

```cmd
python 09-COMPLIANCE-REPORTING\\generate_report.py
```

Generated report files:

```text
09-COMPLIANCE-REPORTING\\security-report.txt
09-COMPLIANCE-REPORTING\\security-report.csv
```

In the repository, compliance reporting files are organized under:

```text
09-COMPLIANCE-REPORTING\
```

---

## 16. Evidence Collection Method

Each validation activity should be supported by evidence.

Recommended evidence types:

```text
Command output
HTTP response
Burp Suite screenshot
OWASP ZAP screenshot
Grafana screenshot
Prometheus query result
Loki log result
Generated report file
```

Evidence should be stored under:

```text
10-EVIDENCE-VAULT\
```

---

## 17. What Was Actually Validated

The following project capabilities were validated:

```text
Kong routes authenticated requests to the Flask API.
Kong blocks unauthenticated requests.
Kong rate limiting works.
Kong active blocking works for tested payloads.
The API risk-score endpoint classifies suspicious input.
Prometheus exposes Kong request metrics.
Grafana dashboards and alert rules were configured.
Burp Suite was used for manual validation.
OWASP ZAP was used for security validation.
Compliance report generation works.
```

---

## 18. Honest Limitations

This validation was performed in a local lab.

Limitations:

```text
This is not a production deployment.
This does not prove protection against every attack.
This does not include real Internet-scale traffic.
This does not include enterprise SIEM integration.
This does not include Kubernetes deployment.
This does not include OAuth2 or JWT authentication.
Alert notification delivery should be marked verified only after successful test notification evidence is captured.
```

---

## 19. Professional Summary

The API Security Observatory validation methodology confirms that the project was tested across API functionality, gateway security controls, active blocking, risk scoring, metrics, dashboards, alerting, and compliance reporting.

The validation is suitable for a cybersecurity portfolio project because it demonstrates practical blue-team security engineering in a controlled local Docker environment.

