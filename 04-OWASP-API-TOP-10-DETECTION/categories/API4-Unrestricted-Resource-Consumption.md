# API4: Unrestricted Resource Consumption

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Unrestricted Resource Consumption**.

Unrestricted Resource Consumption occurs when an API does not properly control how much CPU, memory, bandwidth, storage, or backend processing a client can consume.

---

## 2. Security Meaning

APIs can be abused by sending requests that consume excessive system resources.

Examples include:

* Very high `limit` values
* Large request bodies
* Bulk export requests
* Excessive download requests
* Large pagination sizes
* Repeated requests in a short time
* Automated scanner traffic
* Uncontrolled expensive API operations

If these are not controlled, attackers or misconfigured clients can degrade service availability.

---

## 3. Project Detection Scope

In this project, API4 is handled in two ways:

| Layer        | Protection                        |
| ------------ | --------------------------------- |
| Kong Gateway | Enforces rate limiting            |
| Risk Engine  | Detects resource abuse indicators |

Kong controls repeated request volume.

The API risk engine detects suspicious request parameters that may indicate resource abuse.

---

## 4. Detection Logic

The risk engine checks for resource abuse patterns such as:

```text
limit=10000
limit=9999
page_size=10000
pagesize=10000
size=10000
per_page=10000
download=true
export=true
bulk=true
all=true
include_all=true
```

The engine also checks for:

```text
Long query strings
Large request bodies
```

When these patterns are detected, the request is mapped to:

```text
API4: Unrestricted Resource Consumption
```

---

## 5. Scoring Behavior

When a direct resource abuse pattern is detected, the risk engine adds:

```text
+20 risk points
```

When a long query string is detected, the engine adds:

```text
+15 risk points
```

When a large request body is detected, the engine adds:

```text
+15 risk points
```

Detection reasons may include:

```text
Potential unrestricted resource consumption pattern detected
Long query string detected
Large request body detected
```

---

## 6. Verification Command

Use this command to verify API4 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?limit=10000"
```

---

## 7. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API4: Unrestricted Resource Consumption"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Potential unrestricted resource consumption pattern detected"
  ],
  "risk_level": "LOW",
  "risk_score": 25
}
```

Status:

```text
Verified
```

---

## 8. Gateway Rate Limiting Verification

Kong Gateway also enforces request rate limiting.

Current configured policy:

```text
20 requests per minute
```

Verification command:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected behavior:

The first requests return:

```json
{"status":"healthy"}
```

After the limit is exceeded, Kong returns:

```json
{
  "message": "API rate limit exceeded"
}
```

This proves that the project controls repeated request volume at the gateway layer.

---

## 9. Why This Matters

Unrestricted Resource Consumption can lead to:

* API slowdown
* Backend overload
* Increased infrastructure cost
* Denial of service conditions
* Exhaustion of CPU, memory, or network bandwidth
* Excessive database queries
* Abuse of export or download endpoints

APIs must apply limits to both request frequency and request size.

---

## 10. How This Project Handles It

The API Security Observatory handles API4 using the following flow:

```text
Client sends high-resource request
        v
Kong Gateway checks API key
        v
Kong rate limiting controls request volume
        v
Flask API receives allowed request
        v
Risk engine detects resource abuse pattern
        v
Structured JSON risk log is generated
        v
Loki stores event
        v
Grafana displays API4 risk event
```

---

## 11. Example Detection Event

Example API4 output:

```json
{
  "risk_score": 25,
  "risk_level": "LOW",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Potential unrestricted resource consumption pattern detected"
  ],
  "owasp_categories": [
    "API4: Unrestricted Resource Consumption"
  ]
}
```

---

## 12. Dashboard Visibility

API4 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* 3-Sigma API Traffic Anomaly Detection
* 3-Sigma Anomaly Alert Status

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API4"
```

Prometheus metric used for traffic volume:

```promql
kong_nginx_requests_total
```

---

## 13. Relationship With 3-Sigma Detection

API4 focuses on resource abuse indicators.

The project also includes 3-Sigma anomaly detection to detect abnormal traffic volume.

Current request-rate query:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

3-Sigma threshold query:

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

This helps detect traffic spikes beyond normal baseline behavior.

---

## 14. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api4-proof.txt
```

Recommended screenshots:

```text
10-EVIDENCE-VAULT\screenshots\api4-resource-consumption.png
10-EVIDENCE-VAULT\screenshots\rate-limit-proof.png
10-EVIDENCE-VAULT\screenshots\three-sigma-anomaly-panel.png
```

Suggested evidence should include:

* API4 test command
* API response
* Rate limit test output
* Risk score
* OWASP category
* Grafana screenshot if available

---

## 15. Honest Limitation

This project detects simple resource abuse indicators and applies gateway-level rate limiting.

It does not currently include:

* Per-user quota management
* Per-endpoint cost calculation
* Request body size enforcement at gateway level
* Distributed Redis-backed rate limiting
* Dynamic throttling
* Business-tier quota rules
* Database query cost analysis

These are valid future improvements for production maturity.

---

## 16. Production Improvement

For production maturity, API4 controls should include:

* Redis-backed distributed rate limiting
* Per-consumer quotas
* Per-endpoint limits
* Maximum request body size
* Pagination enforcement
* Export job throttling
* Expensive query protection
* API plan-based quotas
* Alerting for repeated rate-limit violations
* Integration with SIEM or SOAR workflows

---

## 17. Professional Summary

API4 detection in this project identifies requests that may consume excessive API resources and verifies that Kong Gateway rate limiting is active.

This demonstrates practical understanding of API abuse control, request throttling, traffic monitoring, and resource-consumption risk visibility.

The implementation supports the project objective of monitoring API traffic and detecting OWASP API Top 10-style risks in an industry-inspired API security observability platform.

