# API2: Broken Authentication

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Broken Authentication**.

Broken Authentication occurs when an API fails to properly verify the identity of the requester, exposes authentication tokens, accepts weak authentication patterns, or allows access without proper authentication context.

---

## 2. Security Meaning

Authentication is the process of verifying who is making the request.

In API systems, authentication commonly uses:

* API keys
* Bearer tokens
* JWT tokens
* OAuth2 access tokens
* Session identifiers
* mTLS certificates
* Identity provider tokens

Broken Authentication can lead to unauthorized API access, token abuse, account takeover, or privilege misuse.

---

## 3. Project Authentication Design

In this project, API authentication is enforced by **Kong Gateway** using API key authentication.

Valid API key header:

```http
apikey: observatory-demo-key
```

All protected API requests must pass through Kong before reaching the Flask API.

---

## 4. Authentication Flow

```text
Client / Tester / Security Tool
        |
        v
Kong API Gateway
        |
        |-- Checks API key
        |-- Blocks missing or invalid key
        |
        v
Flask API Service
        |
        v
Risk Engine
```

If the API key is missing, Kong blocks the request.

If the API key is valid, Kong forwards the request to the Flask API.

---

## 5. Detection Scope

The risk engine detects authentication-related indicators in:

* Query string
* Request body
* Request headers
* Kong-forwarded authentication context

The goal is to identify possible authentication weaknesses, credential exposure, or missing authentication context.

---

## 6. Authentication Indicators Checked

The risk engine checks for authentication-related exposure patterns such as:

```text
token=
jwt=
bearer
authorization:
password=
passwd=
credential=
sessionid=
session_id=
access_token=
refresh_token=
api_key=
```

If these appear in the request data, the request is mapped to:

```text
API2: Broken Authentication
```

---

## 7. Authentication Context Headers

Because Kong may consume or transform the original API key before forwarding the request, the risk engine checks both direct API key headers and Kong consumer headers.

Accepted authentication context indicators:

```text
apikey
x-api-key
x-consumer-id
x-consumer-username
x-credential-identifier
x-consumer-custom-id
```

This prevents the risk engine from falsely marking valid Kong-authenticated requests as unauthenticated.

---

## 8. Scoring Behavior

If an authentication token or credential exposure pattern is detected, the engine adds:

```text
+15 risk points
```

If authentication context is missing, the engine adds:

```text
+20 risk points
```

Detection reasons may include:

```text
Authentication token or credential exposure pattern detected
Missing authentication context
Authenticated request context present
```

---

## 9. Verification Command

Use this command to verify API2 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?token=abc123"
```

---

## 10. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API2: Broken Authentication"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authentication token or credential exposure pattern detected",
    "Authenticated request context present"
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

## 11. Missing API Key Verification

A request without an API key was also tested.

Command:

```cmd
curl http://localhost:8000/health
```

Expected response:

```json
{
  "message": "No API key found in request"
}
```

This confirms that Kong Gateway blocks unauthenticated requests before they reach the Flask API.

---

## 12. Valid API Key Verification

Command:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

This confirms that authenticated traffic is allowed through Kong.

---

## 13. Why This Matters

Broken Authentication is dangerous because APIs often expose sensitive data and business functions.

Authentication weaknesses can allow attackers to:

* Access protected endpoints
* Reuse leaked tokens
* Abuse weak API keys
* Perform account takeover
* Bypass identity validation
* Call APIs as another user
* Automate unauthorized requests

This is why authentication enforcement and authentication-related detection are important in API security.

---

## 14. How This Project Handles It

The API Security Observatory handles API2 in two ways:

| Layer        | Behavior                                      |
| ------------ | --------------------------------------------- |
| Kong Gateway | Enforces API key authentication               |
| Risk Engine  | Detects credential or token exposure patterns |
| Flask API    | Logs authenticated request context            |
| Loki         | Stores authentication-related risk events     |
| Grafana      | Displays authentication-related detections    |

This provides both prevention and visibility.

---

## 15. Gateway Evidence

When a request is successfully authenticated through Kong, response headers show that the request passed through Kong.

Example indicators:

```text
Via: kong/3.9.2
X-Kong-Request-Id: present
X-RateLimit-Limit-Minute: 20
X-RateLimit-Remaining-Minute: present
```

These confirm that Kong Gateway handled the request.

---

## 16. Dashboard Visibility

API2 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API2"
```

---

## 17. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api2-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api2-broken-authentication-detection.png
```

Suggested evidence should include:

* Test command
* API response
* Risk score
* OWASP category
* Authentication success proof
* Authentication failure proof
* Timestamp

---

## 18. Honest Limitation

This project uses Kong API key authentication for local lab validation.

It does not currently implement:

* OAuth2
* JWT validation
* mTLS
* Identity provider integration
* User role validation
* Session revocation
* Token expiry validation
* Multi-user authentication workflows

This is acceptable for the current educational project scope, but it should be documented honestly.

---

## 19. Production Improvement

For production maturity, authentication should be enhanced with:

* OAuth2 or OpenID Connect
* JWT validation
* Token expiry checks
* Role-based access control
* Per-user identity context
* mTLS for service-to-service APIs
* Secret rotation
* API key vault integration
* Detection of repeated authentication failures
* SIEM alerts for authentication abuse

---

## 20. Professional Summary

API2 detection in this project verifies that authentication is enforced at the gateway layer and that authentication-related exposure indicators are detected by the risk engine.

This demonstrates practical understanding of API authentication controls, gateway enforcement, and authentication-related risk visibility.

The implementation is suitable for an industry-inspired API security monitoring project and supports the overall objective of detecting OWASP API Top 10 risks.

