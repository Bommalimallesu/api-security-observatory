# API Endpoints

## 1. Purpose

This document describes the API endpoints implemented in the **API Security Observatory** backend service.

The API service is a Flask-based backend running inside Docker. It is not exposed directly to the host as a public API service. Instead, requests are routed through **Kong API Gateway**, which provides gateway-level controls such as:

* API key authentication
* Rate limiting
* Active blocking
* Prometheus metrics exposure
* Centralized API traffic entry point

The main access point for testing the API is:

```text
http://localhost:8000
```

---

## 2. API Service Context

The backend API service runs internally on:

```text
api:5000
```

The user should access it through Kong Gateway:

```text
localhost:8000
```

Request flow:

```text
Client / curl / Burp Suite / OWASP ZAP
        v
Kong API Gateway :8000
        v
Flask API Service :5000
        v
Risk Scoring Engine
        v
Structured JSON Logs
```

---

## 3. Authentication Requirement

Most API requests are expected to include the API key header:

```http
apikey: observatory-demo-key
```

Example:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

If the API key is missing, Kong blocks the request before it reaches the Flask API.

Example unauthenticated request:

```cmd
curl http://localhost:8000/health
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

## 4. Endpoint Summary

| Endpoint          | Method     | Purpose                                  | Status     |
| ----------------- | ---------- | ---------------------------------------- | ---------- |
| `/`               | GET        | Root service check                       | Verified |
| `/health`         | GET        | Health check endpoint                    | Verified |
| `/api/echo`       | GET / POST | Echo request data and include risk score | Verified |
| `/api/risk-score` | GET / POST | Dedicated risk scoring endpoint          | Verified |
| `/metrics`        | GET        | Basic JSON development metrics           | Verified |

---

# 5. Root Endpoint

## Endpoint

```http
GET /
```

## Purpose

The root endpoint provides a basic service response to confirm that the Flask API application is reachable.

## Example Request

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/
```

## Expected Use

This endpoint can be used for quick manual service validation.

## Security Notes

The request should go through Kong Gateway so authentication, logging, rate limiting, and gateway controls remain in the request path.

## Status

```text
Verified
```

---

# 6. Health Check Endpoint

## Endpoint

```http
GET /health
```

## Purpose

The `/health` endpoint confirms that the API service is running and responding correctly.

## Example Request

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

## Verified Response

```json
{
  "status": "healthy"
}
```

## Security Validation

This endpoint was tested using:

* Windows Command Prompt with `curl`
* Burp Suite Community
* OWASP ZAP Manual Request Editor

## Burp Suite Example

```http
GET /health HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key
```

Verified result:

```text
HTTP/1.1 200 OK
```

Response body:

```json
{
  "status": "healthy"
}
```

## Status

```text
Verified
```

---

# 7. Echo Endpoint

## Endpoint

```http
GET /api/echo
POST /api/echo
```

## Purpose

The `/api/echo` endpoint returns request details and includes API risk scoring output.

It is used to safely test how the observatory handles normal and suspicious API requests.

## Example Normal Request

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/api/echo
```

## Verified Normal Result

A normal request returned a low-risk result.

```json
{
  "risk_score": 5,
  "risk_level": "LOW"
}
```

## Example Suspicious Request

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

## Verified Blocked Result

The request was blocked at the gateway layer.

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

## Endpoint Behavior

The echo endpoint can return request context such as:

* HTTP method
* Request path
* Query string
* Request body
* Risk score
* Risk level
* Detection reasons
* OWASP API category mapping where applicable

## Security Purpose

This endpoint supports defensive testing by allowing controlled validation of:

* Normal API traffic
* Suspicious query strings
* Attack-like payloads
* Gateway blocking behavior
* Risk scoring behavior
* Structured JSON logging

## Status

```text
Verified
```

---

# 8. Risk Score Endpoint

## Endpoint

```http
GET /api/risk-score
POST /api/risk-score
```

## Purpose

The `/api/risk-score` endpoint is the dedicated risk scoring endpoint for API request analysis.

It uses the custom risk scoring engine implemented in:

```text
api/risk_engine.py
```

## Risk Score Range

| Score Range | Risk Level |
| ----------: | ---------- |
|        0-29 | LOW        |
|       30-59 | MEDIUM     |
|       60-79 | HIGH       |
|      80-100 | CRITICAL   |

## Example Request

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

## Verified Response

```json
{
  "owasp_categories": ["API8: Security Misconfiguration"],
  "risk_level": "MEDIUM",
  "risk_score": 35
}
```

## Example Structured Log

The API emits structured JSON logs for risk events.

```json
{
  "event_type": "api_risk_score",
  "source": "api-security-observatory",
  "method": "GET",
  "path": "/api/risk-score",
  "query_string": "q=whoami",
  "risk_score": 35,
  "risk_level": "MEDIUM",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Command injection indicator detected"
  ],
  "owasp_categories": [
    "API8: Security Misconfiguration"
  ],
  "timestamp": "2026-06-21T03:43:31.843475+00:00"
}
```

## Security Purpose

This endpoint demonstrates:

* API request risk scoring
* Suspicious input detection
* OWASP API Top 10 mapping
* Security event generation
* JSON log output for Loki/Grafana visibility

## Status

```text
Verified
```

---

# 9. Metrics Endpoint

## Endpoint

```http
GET /metrics
```

## Purpose

The `/metrics` endpoint provides basic JSON development metrics from the Flask API service.

This is separate from Kong's Prometheus metrics endpoint.

## Important Difference

Kong Prometheus metrics are exposed from Kong Admin/Metrics port:

```text
http://localhost:8001/metrics
```

The Flask API `/metrics` endpoint is a basic development endpoint, not the primary Prometheus scrape target used for Kong request metrics.

## Status

```text
Verified
```

---

# 10. Kong Metrics Endpoint

## Endpoint

```http
GET /metrics
```

## Access Path

```text
http://localhost:8001/metrics
```

## Purpose

Kong exposes Prometheus-compatible metrics from the Admin/Metrics interface.

Prometheus scrapes this endpoint and Grafana uses the collected metrics for dashboards and 3-Sigma anomaly detection.

## Verified Command

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

## Verified Metric

```text
kong_nginx_requests_total
```

## Status

```text
Verified
```

---

# 11. Active Blocking Test Cases

The gateway actively blocks known suspicious payloads before they reach the Flask API.

## Verified SQL Injection-Style Test

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Observed response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

## Verified Path Traversal Test

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Observed response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

## Blocked Payload Examples

The gateway blocking logic includes examples such as:

```text
UNION
<script>
javascript:
../
/etc/passwd
cat /etc/passwd
curl
wget
```

## Status

```text
Verified
```

---

# 12. OWASP API Top 10 Validation Examples

The risk engine maps suspicious request patterns to OWASP API Top 10 categories.

| OWASP API Category                              | Example Payload                           | Status     |
| ----------------------------------------------- | ----------------------------------------- | ---------- |
| API1 Broken Object Level Authorization          | `user_id=1002`                            | Verified |
| API2 Broken Authentication                      | `token=abc123`                            | Verified |
| API3 Broken Object Property Level Authorization | `role=admin`                              | Verified |
| API4 Unrestricted Resource Consumption          | `limit=10000`                             | Verified |
| API5 Broken Function Level Authorization        | `action=delete`                           | Verified |
| API6 Sensitive Business Flows                   | `coupon=FREE100`                          | Verified |
| API7 Server Side Request Forgery                | `url=http://127.0.0.1/admin`              | Verified |
| API8 Security Misconfiguration                  | `debug=true`                              | Verified |
| API9 Improper Inventory Management              | `api_version=v1`                          | Verified |
| API10 Unsafe Consumption of APIs                | `webhook_url=http://example.com/callback` | Verified |

---

# 13. Rate Limiting Validation

Kong rate limiting was verified by sending repeated requests to the API.

## Test Command

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

## Observed Response After Limit Was Exceeded

```json
{
  "message": "API rate limit exceeded"
}
```

## Status

```text
Verified
```

---

# 14. Security Headers

The API service was updated to include baseline security headers.

Implemented headers:

```http
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store
Pragma: no-cache
```

Security headers are documented separately in:

```text
02-API-SERVICE/security-headers.md
```

Status:

```text
Verified
```

---

# 15. Testing Tools Used

The API endpoints were validated using:

| Tool                 | Purpose                            | Status     |
| -------------------- | ---------------------------------- | ---------- |
| curl                 | Command-line endpoint testing      | Verified |
| Burp Suite Community | Manual request validation          | Verified |
| OWASP ZAP            | API validation and header findings | Verified |
| Grafana              | API log and risk event visibility  | Verified |
| Loki                 | Log storage and querying           | Verified |
| Prometheus           | Kong metrics collection            | Verified |

---

# 16. Important Limitations

This API service is part of a local Docker-based cybersecurity lab.

It should not be described as a production-ready API service.

Current limitations:

```text
Partially verified
```

* Flask development server is used
* API key authentication is used instead of OAuth2/JWT/mTLS
* Detection logic is pattern/rule based
* No production database is connected
* No external identity provider is integrated
* No Kubernetes deployment is implemented
* No cloud deployment is implemented
* Server/version header exposure may still exist in the local lab

---

# 17. Future Improvements

The following items are future improvements only and should not be claimed as completed:

```text
Future improvement
```

* Replace Flask development server with production WSGI deployment
* Add OAuth2, JWT, or mTLS authentication
* Add centralized identity provider integration
* Add database-backed audit storage
* Add gateway-level production header tuning
* Add CI/CD security test automation
* Add Kubernetes deployment
* Add cloud deployment
* Add SIEM integration
* Add stronger behavioral detection logic

---

# 18. Final Assessment

The API service provides a practical backend for the API Security Observatory project.

It successfully demonstrates:

```text
Verified
```

* API health validation
* API key-protected access through Kong
* Request echoing
* API risk scoring
* OWASP API Top 10 mapping
* Structured JSON security logs
* Gateway active blocking
* Rate limiting validation
* Security header improvement after OWASP ZAP feedback

This is a strong local lab implementation for a cybersecurity portfolio project, but it should be documented honestly as an industry-inspired educational environment, not a production API security platform.

