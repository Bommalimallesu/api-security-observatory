# API10: Unsafe Consumption of APIs

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Unsafe Consumption of APIs**.

Unsafe Consumption of APIs occurs when an application trusts, forwards, processes, or depends on external APIs, callbacks, webhooks, or third-party integrations without proper validation, security controls, and monitoring.

---

## 2. Security Meaning

Modern applications often connect with external services.

Examples include:

* Webhooks
* Callback URLs
* Third-party APIs
* Partner APIs
* Payment providers
* Notification providers
* Identity providers
* External data feeds
* SaaS integrations
* Remote API providers

If these external API interactions are not validated properly, attackers may abuse them to send malicious URLs, manipulate integrations, or cause unsafe backend behavior.

---

## 3. Example Risk Scenario

Example suspicious request:

```text
/api/risk-score?webhook_url=http://example.com/callback
```

This may indicate that a client is submitting an external webhook or callback URL.

Another example:

```text
/api/integrations?provider_url=http://untrusted.example/api
```

If the backend trusts this external URL without validation, it may introduce third-party API risk.

---

## 4. Project Detection Scope

In this project, API10 detection is implemented as a **risk indicator**.

The risk engine detects unsafe external API consumption indicators in:

* Query string
* Request body
* Request path

The project does not actually call external APIs. It identifies suspicious external integration patterns and logs them for analyst visibility.

---

## 5. Detection Logic

The risk engine checks for external API consumption indicators such as:

```text
webhook_url=
callback_url=
external_url=
provider_url=
partner_api=
third_party=
remote_api=
integration_url=
api_provider=
```

When one of these patterns is detected, the request is mapped to:

```text
API10: Unsafe Consumption of APIs
```

---

## 6. Scoring Behavior

When an unsafe external API consumption pattern is detected, the risk engine adds:

```text
+15 risk points
```

Detection reason:

```text
Unsafe external API consumption pattern detected
```

---

## 7. Verification Command

Use this command to verify API10 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?webhook_url=http://example.com/callback"
```

---

## 8. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API10: Unsafe Consumption of APIs"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Unsafe external API consumption pattern detected"
  ],
  "risk_level": "LOW",
  "risk_score": 20
}
```

Status:

```text
Verified
```

---

## 9. Why This Matters

Unsafe consumption of external APIs can create serious risks because the application may trust data, URLs, responses, or behavior from third-party systems.

Possible risks include:

* Trusting malicious webhook URLs
* Accepting unsafe callback destinations
* Processing untrusted third-party API responses
* Depending on poorly secured partner APIs
* Failing to validate external API data
* Exposing internal integration logic
* Allowing attackers to manipulate integration parameters
* Creating SSRF-like behavior through callback URLs
* Introducing supply-chain style API risk

---

## 10. How This Project Handles It

The API Security Observatory handles API10 using the following flow:

```text
Client sends external API integration parameter
        v
Kong Gateway checks API key
        v
Flask API receives allowed request
        v
Risk engine detects unsafe external API consumption pattern
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores event
        v
Grafana displays API10 event
```

---

## 11. Example Detection Event

Example API10 output:

```json
{
  "risk_score": 20,
  "risk_level": "LOW",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Unsafe external API consumption pattern detected"
  ],
  "owasp_categories": [
    "API10: Unsafe Consumption of APIs"
  ]
}
```

This confirms that the request was categorized under API10.

---

## 12. Relationship With API7

API7 and API10 may look similar because both can involve URLs.

| Category | Main Focus                                                              | Example                                   |
| -------- | ----------------------------------------------------------------------- | ----------------------------------------- |
| API7     | Server Side Request Forgery against internal or restricted destinations | `url=http://127.0.0.1/admin`              |
| API10    | Unsafe external API or third-party integration usage                    | `webhook_url=http://example.com/callback` |

API7 focuses on abusing the server to reach internal or dangerous destinations.

API10 focuses on unsafe trust in external APIs, callbacks, partners, providers, or integrations.

---

## 13. Dashboard Visibility

API10 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API10"
```

---

## 14. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api10-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api10-unsafe-api-consumption.png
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

## 15. Honest Limitation

This project detects external API consumption indicators, but it does not perform full third-party API security validation.

It does not currently include:

* Real outbound API calls
* Response schema validation
* Third-party API trust scoring
* External API allowlists
* Webhook signature validation
* Partner API authentication checks
* API supply-chain monitoring
* Runtime egress control
* Third-party response sanitization

This project demonstrates detection visibility, not full production-grade third-party API security governance.

---

## 16. Production Improvement

For production maturity, API10 protection should include:

* External API allowlists
* Webhook signature verification
* Callback URL validation
* Strict response schema validation
* Third-party API authentication validation
* Timeout and retry controls
* Response size limits
* Egress proxy enforcement
* Vendor and partner API risk review
* Monitoring for failed or suspicious third-party API calls
* Alerts for unexpected external API destinations

---

## 17. Professional Summary

API10 detection in this project identifies requests that contain external API consumption indicators such as webhook URLs, callback URLs, provider URLs, partner APIs, and remote integrations.

The implementation demonstrates awareness of third-party API risk and shows how unsafe external API consumption indicators can be scored, logged, and visualized.

This supports the API Security Observatory's objective of detecting OWASP API Top 10-style risks using a practical, layered, and industry-inspired security monitoring approach.

