# OWASP ZAP Validation Notes

## Project

API Security Observatory

## Tool Used

```text
OWASP ZAP 2.17.0
```

## Target

```text
http://localhost:8000
```

## Authentication Header

```text
apikey: observatory-demo-key
```

---

## Purpose

OWASP ZAP was used to validate the API Security Observatory local Docker lab through Kong Gateway.

The purpose of this validation was to confirm:

* Normal API request behavior
* Authenticated API access
* Blocked malicious payload behavior
* Risk-score endpoint behavior
* ZAP security alert findings

---

## Validated Requests

| Test                        | URL                                                 | Result          |
| --------------------------- | --------------------------------------------------- | --------------- |
| Health Check                | `http://localhost:8000/health`                      | `200 OK`        |
| SQL Injection-style Payload | `http://localhost:8000/api/echo?q=UNION`            | `403 Forbidden` |
| Path Traversal Payload      | `http://localhost:8000/api/echo?q=../../etc/passwd` | `403 Forbidden` |
| Risk Score Test             | `http://localhost:8000/api/risk-score?q=whoami`     | `200 OK`        |

---

## Verified Health Check Result

The authenticated health check request returned:

```json
{"status":"healthy"}
```

This confirms that OWASP ZAP could reach the protected API through Kong Gateway when the correct API key header was provided.

---

## Verified Active Blocking Result

The tested malicious payloads were blocked by Kong Gateway.

Tested payloads:

```text
UNION
../../etc/passwd
```

Expected blocked response:

```json
{"message":"Request blocked by API Security Observatory"}
```

This confirms that the API Security Observatory active blocking logic rejected tested attack-style requests.

---

## Verified Risk Score Result

The risk-score endpoint was tested using:

```text
/api/risk-score?q=whoami
```

The verified result included:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

This confirms that the project risk engine classified suspicious command-style input.

---

## ZAP Alert Finding

OWASP ZAP identified the following alert:

```text
Server Leaks Version Information via "Server" HTTP Response Header Field
```

Observed affected endpoints included:

```text
GET http://localhost:8000/api/echo
GET http://localhost:8000/api/risk-score
GET http://localhost:8000/health
```

This is treated as an information disclosure / security hardening finding.

---

## Evidence Files

The following ZAP evidence files are stored in this folder:

```text
10-EVIDENCE-VAULT\zap\zap-health-check-result.png
10-EVIDENCE-VAULT\zap\zap-union-blocked-result.png
10-EVIDENCE-VAULT\zap\zap-path-traversal-blocked-result.png
10-EVIDENCE-VAULT\zap\zap-risk-score-whoami-result.png
10-EVIDENCE-VAULT\zap\zap-alerts-summary.png
10-EVIDENCE-VAULT\zap\zap-security-header-findings.png
10-EVIDENCE-VAULT\zap\zap-validation-notes.md
```

---

## Security Interpretation

The ZAP finding does not prove a critical exploit.

It indicates that response headers may reveal server or framework information. In a production system, this should be reduced where possible because version disclosure can help attackers fingerprint the technology stack.

---

## Honest Validation Note

This OWASP ZAP validation was performed only against the local Docker lab.

This is not a production penetration test.

The screenshots in this folder should be real screenshots captured from OWASP ZAP during validation.

Do not claim that OWASP ZAP proved complete API security. It only validated the tested routes, payloads, and observed alert findings.

