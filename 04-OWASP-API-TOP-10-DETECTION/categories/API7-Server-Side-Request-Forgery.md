# API7: Server Side Request Forgery

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Server Side Request Forgery**, commonly known as **SSRF**.

SSRF occurs when an attacker abuses an API or backend server into making requests to internal, restricted, or unintended systems.

---

## 2. Security Meaning

Server Side Request Forgery is dangerous because the attacker does not directly access the internal system. Instead, the attacker tricks the server into making the request on their behalf.

This can expose:

* Internal admin panels
* Localhost services
* Cloud metadata endpoints
* Internal APIs
* Private network services
* File handlers
* Unintended external destinations

Example suspicious payload:

```text
url=http://127.0.0.1/admin
```

If a backend API fetches this URL without validation, the server may access internal services that the attacker cannot normally reach.

---

## 3. Example Risk Scenario

Example request:

```text
/api/risk-score?url=http://127.0.0.1/admin
```

This may indicate that a user is trying to force the backend to request a localhost resource.

Another example:

```text
/api/fetch?url=http://169.254.169.254/latest/meta-data/
```

In cloud environments, this could expose instance metadata if protections are missing.

---

## 4. Project Detection Scope

In this project, API7 detection is implemented as a **risk indicator**.

The risk engine detects SSRF-style indicators in:

* Query string
* Request body
* Request path

The project does not actually fetch external URLs. It detects suspicious URL patterns and records them as API security events.

---

## 5. Detection Logic

The risk engine checks for SSRF indicators such as:

```text
url=
callback=
callback_url=
redirect=
redirect_url=
webhook=
webhook_url=
next=
return_url=
```

It also checks for dangerous destinations and schemes such as:

```text
127.0.0.1
localhost
0.0.0.0
169.254.169.254
metadata.google.internal
internal
file://
gopher://
dict://
ftp://
```

When these patterns are detected, the request is mapped to:

```text
API7: Server Side Request Forgery
```

---

## 6. Scoring Behavior

When an SSRF indicator is detected, the risk engine adds:

```text
+25 risk points
```

Detection reason:

```text
Server-side request forgery indicator detected
```

Because SSRF can expose internal systems, it is scored higher than many basic keyword detections.

---

## 7. Verification Command

Use this command to verify API7 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?url=http://127.0.0.1/admin"
```

---

## 8. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API7: Server Side Request Forgery"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Server-side request forgery indicator detected"
  ],
  "risk_level": "MEDIUM",
  "risk_score": 30
}
```

Status:

```text
Verified
```

---

## 9. Why This Matters

SSRF can allow attackers to access systems that are normally not exposed to the internet.

Possible impact includes:

* Internal service discovery
* Cloud metadata theft
* Access to localhost admin services
* Internal API abuse
* Port scanning from the server side
* Credential exposure
* Network boundary bypass
* Access to restricted backend resources

This makes SSRF a high-value API security risk.

---

## 10. How This Project Handles It

The API Security Observatory handles API7 using the following flow:

```text
Client sends URL-based request
        v
Kong Gateway checks API key
        v
Flask API receives allowed request
        v
Risk engine detects SSRF indicator
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores event
        v
Grafana displays API7 event
```

---

## 11. Example Detection Event

Example API7 output:

```json
{
  "risk_score": 30,
  "risk_level": "MEDIUM",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Server-side request forgery indicator detected"
  ],
  "owasp_categories": [
    "API7: Server Side Request Forgery"
  ]
}
```

This indicates that the request contains a URL or internal destination pattern that should be reviewed.

---

## 12. Dashboard Visibility

API7 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API7"
```

---

## 13. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api7-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api7-ssrf-detection.png
```

Suggested evidence should include:

* Test command
* API response
* Risk score
* Risk level
* OWASP category
* Timestamp
* Grafana dashboard screenshot if available

---

## 14. Relationship With API10

API7 and API10 can look similar because both may involve URLs.

| Category | Focus                                                             | Example                                   |
| -------- | ----------------------------------------------------------------- | ----------------------------------------- |
| API7     | Server-side request forgery to internal or dangerous destinations | `url=http://127.0.0.1/admin`              |
| API10    | Unsafe external API consumption or third-party integration risk   | `webhook_url=http://example.com/callback` |

API7 focuses on abusing the server to access internal or restricted resources.

API10 focuses on unsafe dependency on external or third-party APIs.

---

## 15. Honest Limitation

This project detects SSRF indicators, but it does not perform real URL fetching or network egress enforcement.

It does not currently include:

* DNS resolution checks
* IP allowlist enforcement
* Cloud metadata blocking at network level
* URL parser normalization
* Redirect-following protection
* Egress firewall rules
* Real backend fetch behavior

This project demonstrates SSRF detection visibility, not full SSRF prevention.

---

## 16. Production Improvement

For production maturity, SSRF protection should include:

* Strict URL allowlists
* Block private IP ranges
* Block localhost and metadata IPs
* Disable dangerous URL schemes
* Validate DNS resolution results
* Re-check IP after redirects
* Use outbound proxy controls
* Enforce egress firewall rules
* Block access to cloud metadata services
* Log and alert on suspicious outbound request attempts

---

## 17. Professional Summary

API7 detection in this project identifies SSRF-style request patterns such as localhost URLs, internal destinations, metadata endpoints, and dangerous URL schemes.

The implementation demonstrates awareness of SSRF risk and shows how suspicious URL-based API input can be scored, logged, and visualized.

This supports the API Security Observatory's objective of detecting OWASP API Top 10 risks using a practical, layered, and industry-inspired security monitoring approach.

