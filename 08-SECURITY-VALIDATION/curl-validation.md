# Curl Validation

## 1. Purpose

This document records the API Security Observatory validation performed using `curl` commands from Windows Command Prompt.

Curl was used to validate:

* API health check
* API key authentication
* Kong gateway routing
* Rate limiting
* Active blocking
* OWASP API Top 10 risk-score behavior
* Kong Prometheus metrics

---

## 2. Environment

The curl validation was performed against the local Docker lab.

```text
Project Path: D:\api-security-observatory-
Kong Gateway URL: http://localhost:8000
Kong Metrics URL: http://localhost:8001/metrics
Prometheus URL: http://localhost:9090
API Key Header: apikey: observatory-demo-key
```

---

## 3. Validation Rule

All protected API requests should pass through Kong Gateway.

Correct format:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Unauthenticated requests should be rejected.

---

## 4. Health Check Validation

### Command

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

### Verified Response

```json
{
  "status": "healthy"
}
```

### Result

```text
PASS
```

### Explanation

This confirms that Kong Gateway successfully routes authenticated traffic to the backend Flask API service.

---

## 5. Authentication Validation

### Command Without API Key

```cmd
curl http://localhost:8000/health
```

### Verified Response

```text
No API key found in request
```

### Result

```text
PASS
```

### Explanation

This confirms that Kong blocks unauthenticated requests before they reach the backend API.

---

## 6. Authenticated Request Validation

### Command With API Key

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

### Verified Response

```json
{
  "status": "healthy"
}
```

### Result

```text
PASS
```

### Explanation

This confirms that requests with the correct API key are allowed through Kong.

---

## 7. API Echo Endpoint Validation

### Command

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/api/echo
```

### Expected Response Pattern

```json
{
  "body": "",
  "method": "GET",
  "path": "/api/echo",
  "query_string": ""
}
```

### Result

```text
PASS
```

### Explanation

This confirms that the `/api/echo` route is reachable through Kong and that the backend API returns request details.

---

## 8. Rate Limiting Validation

### Command

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

### Verified Behavior

After repeated requests, Kong returned:

```text
API rate limit exceeded
```

### Result

```text
PASS
```

### Explanation

This confirms that Kong rate limiting is enabled and can restrict excessive API requests.

---

## 9. SQL Injection-Style Blocking Validation

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

### Verified Response

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

### Result

```text
PASS
```

### Explanation

This confirms that the gateway blocks a tested SQL injection-style payload before it is processed normally by the API.

---

## 10. Path Traversal Blocking Validation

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

### Result

```text
PASS
```

### Explanation

This confirms that the gateway blocks a tested path traversal-style payload.

---

## 11. OWASP API Top 10 Risk-Score Validation

### Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

### Verified Result Included

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

### Result

```text
PASS
```

### Explanation

This confirms that the API risk engine can classify suspicious input and return a risk score.

---

## 12. Kong Metrics Validation

### Command

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

### Verified Metric

```text
kong_nginx_requests_total
```

Example verified metric output:

```text
kong_nginx_requests_total{node_id="cf30b244-c438-4558-9902-7e25a7de93cc",subsystem="http"} 922
```

### Result

```text
PASS
```

### Explanation

This confirms that Kong exposes request metrics that Prometheus can scrape and Grafana can visualize.

---

## 13. Prometheus Metric Validation

Prometheus was also checked in the browser.

URL:

```text
http://localhost:9090
```

Query:

```promql
kong_nginx_requests_total
```

Verified result included:

```text
kong_nginx_requests_total{instance="kong:8001", job="kong", node_id="cf30b244-c438-4558-9902-7e25a7de93cc", subsystem="http"}
```

### Result

```text
PASS
```

### Explanation

This confirms that Prometheus receives Kong metrics successfully.

---

## 14. Suggested Evidence Files

Store command outputs or screenshots under:

```text
10-EVIDENCE-VAULT\
```

Recommended evidence:

```text
10-EVIDENCE-VAULT\api\health-check-curl-output.txt
10-EVIDENCE-VAULT\api\authentication-curl-output.txt
10-EVIDENCE-VAULT\api\rate-limit-curl-output.txt
10-EVIDENCE-VAULT\active-blocking\union-blocked-curl-output.txt
10-EVIDENCE-VAULT\active-blocking\path-traversal-blocked-curl-output.txt
10-EVIDENCE-VAULT\grafana\kong-metrics-output.txt
```

---

## 15. Curl Validation Summary

| Test Case                                | Result |
| ---------------------------------------- | ------ |
| Authenticated health check               | PASS   |
| Missing API key blocked                  | PASS   |
| Echo endpoint reachable                  | PASS   |
| Rate limiting triggered                  | PASS   |
| UNION payload blocked                    | PASS   |
| Path traversal payload blocked           | PASS   |
| Risk-score endpoint returned medium risk | PASS   |
| Kong metric exposed                      | PASS   |
| Prometheus metric visible                | PASS   |

---

## 16. Honest Limitations

The curl validation confirms behavior for the tested payloads and endpoints only.

Limitations:

```text
Curl validation does not replace full penetration testing.
Curl validation does not prove protection against every attack.
Curl validation was performed in a local Docker lab.
Payload coverage is limited to the tested examples.
Rate-limit behavior may vary depending on Kong configuration.
```

---

## 17. Professional Summary

Curl validation confirmed that the API Security Observatory can route authenticated requests, block unauthenticated requests, enforce rate limiting, block tested malicious payloads, expose Kong metrics, and support API risk-scoring validation.

This provides command-line evidence for the core security controls implemented in the local lab.

