# Kong Gateway Routing

## 1. Purpose

This document explains how **Kong Gateway** routes external API traffic to the internal Flask API service in the API Security Observatory project.

Kong acts as the front-door API gateway. All client, testing, and security validation traffic enters through Kong before reaching the backend API.

---

## 2. Routing Objective

The gateway routing layer is designed to:

* Expose the protected API through a single gateway endpoint
* Forward valid traffic to the Flask API container
* Enforce gateway-level security controls before backend access
* Support authentication, rate limiting, active blocking, and telemetry
* Provide a controlled entry point for Burp Suite, OWASP ZAP, curl, and Grafana validation

---

## 3. High-Level Request Flow

```text
Client / Tester / Security Tool
        |
        v
Kong API Gateway
        |
        |-- Key Authentication
        |-- Rate Limiting
        |-- Active Blocking Policy
        |-- Prometheus Metrics
        |
        v
Flask API Service
```

---

## 4. External Gateway Endpoint

Kong exposes the API externally on:

```text
http://localhost:8000
```

This is the main endpoint used by:

* Browser testing
* curl validation
* Burp Suite Community
* OWASP ZAP
* Grafana/Loki verification workflows

Example:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

---

## 5. Internal Backend Service

The Flask API service runs inside Docker and listens internally on:

```text
http://api:5000
```

The API container is not intended to be accessed directly by users. Kong forwards valid gateway traffic to this internal service.

---

## 6. Kong Service Definition

In `kong.yml`, the backend API is registered as a Kong service.

```yaml
services:
  - name: test-api
    url: http://api:5000
```

Explanation:

| Field  | Meaning                                          |
| ------ | ------------------------------------------------ |
| `name` | Logical Kong service name                        |
| `url`  | Internal Docker service address of the Flask API |

The hostname `api` refers to the Docker Compose service name for the Flask API container.

---

## 7. Kong Route Definition

The Kong route defines which external paths should be forwarded to the backend API service.

```yaml
routes:
  - name: api-route
    paths:
      - /api
      - /health
    strip_path: false
```

Explanation:

| Field        | Meaning                                          |
| ------------ | ------------------------------------------------ |
| `name`       | Logical route name                               |
| `paths`      | External URL paths accepted by Kong              |
| `strip_path` | Keeps the original path when forwarding to Flask |

---

## 8. Routed Paths

The following paths are routed through Kong:

| External Path     | Backend Path      | Purpose                             |
| ----------------- | ----------------- | ----------------------------------- |
| `/health`         | `/health`         | API health check                    |
| `/api/echo`       | `/api/echo`       | Request inspection and risk scoring |
| `/api/risk-score` | `/api/risk-score` | Dedicated API risk scoring endpoint |

---

## 9. Why `strip_path: false` Is Used

The route uses:

```yaml
strip_path: false
```

This means Kong forwards the original request path to the backend API without removing `/api`.

Example:

```text
Client request:
GET /api/echo

Forwarded to Flask:
GET /api/echo
```

This is required because the Flask application defines the endpoint as:

```python
@app.route("/api/echo", methods=["GET", "POST"])
```

If `strip_path` were set to `true`, Kong would remove `/api`, and Flask may not match the route correctly.

---

## 10. Authentication Requirement

All routed API requests require a valid API key.

Valid header:

```http
apikey: observatory-demo-key
```

Request without API key:

```cmd
curl http://localhost:8000/health
```

Expected response:

```json
{
  "message": "No API key found in request"
}
```

Request with API key:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

---

## 11. Routing Verification Commands

### Health Check

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected:

```json
{"status":"healthy"}
```

### Echo Endpoint

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/api/echo
```

Expected:

```json
{
  "method": "GET",
  "path": "/api/echo",
  "query_string": "",
  "risk": {
    "risk_score": 5,
    "risk_level": "LOW"
  }
}
```

### Risk Score Endpoint

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected:

```json
{
  "risk_score": 35,
  "risk_level": "MEDIUM",
  "owasp_categories": [
    "API8: Security Misconfiguration"
  ]
}
```

---

## 12. Routing Evidence

Verified routing indicators include:

```text
Via: kong/3.9.2
X-Kong-Request-Id: present
X-Kong-Proxy-Latency: present
X-Kong-Upstream-Latency: present
```

These response headers confirm that requests are passing through Kong Gateway before reaching the Flask API.

---

## 13. Security Controls Applied at Routing Layer

Kong routing is not only forwarding traffic. It also enforces security controls before backend access.

| Control            | Purpose                               |
| ------------------ | ------------------------------------- |
| Key Authentication | Blocks unauthenticated API access     |
| Rate Limiting      | Prevents request abuse                |
| Active Blocking    | Stops malicious payloads before Flask |
| Prometheus Plugin  | Exposes gateway metrics               |
| Gateway Logs       | Provides evidence for blocked attacks |

---

## 14. Active Blocking Routing Behavior

Malicious requests are blocked at Kong and do not reach the Flask API.

Example:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

Expected status:

```text
403 Forbidden
```

This proves that the request was stopped at the gateway layer.

---

## 15. Monitoring Integration

Kong exposes gateway metrics on:

```text
http://localhost:8001/metrics
```

Prometheus scrapes this endpoint and stores API gateway metrics.

Verified metric:

```text
kong_nginx_requests_total
```

This metric is used for:

* API request volume monitoring
* Grafana dashboards
* 3-Sigma anomaly detection
* Traffic spike analysis

---

## 16. Troubleshooting

### Issue: No route matched

Possible cause:

* Requested path is not included in Kong route paths
* Kong configuration was not reloaded
* `kong.yml` route path is incorrect

Fix:

```cmd
docker compose restart kong
```

### Issue: No API key found

Possible cause:

* Missing `apikey` header
* Incorrect API key value
* Key-auth plugin is working correctly and blocking the request

Fix:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

### Issue: Backend unavailable

Possible cause:

* Flask API container is down
* Kong cannot reach `http://api:5000`
* Docker Compose network issue

Check:

```cmd
docker compose ps
docker logs observatory-api --tail 30
docker logs observatory-kong --tail 30
```

---

## 17. Professional Summary

Kong Gateway provides the controlled entry point for the API Security Observatory. It routes traffic from `localhost:8000` to the internal Flask API service, while enforcing authentication, rate limiting, active blocking, and telemetry collection.

This design follows an industry-style API security architecture where the gateway protects backend services, centralizes access control, and exposes security-relevant metrics for monitoring and detection.

