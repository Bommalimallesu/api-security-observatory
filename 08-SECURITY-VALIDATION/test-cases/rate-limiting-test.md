# Rate Limiting Test

## 1. Test Case Name

```text
Kong Rate Limiting Validation
```

---

## 2. Purpose

This test verifies that Kong Gateway can limit excessive API requests.

Rate limiting is used to reduce API abuse, automated request flooding, bot activity, and denial-of-service style behavior in the local lab environment.

---

## 3. Test Scope

| Field                   | Value                              |
| ----------------------- | ---------------------------------- |
| Test Type               | Gateway traffic control validation |
| Gateway                 | Kong API Gateway                   |
| Backend                 | Flask API                          |
| Endpoint                | `/health`                          |
| Method                  | GET                                |
| Authentication Required | Yes                                |
| API Key Header          | `apikey: observatory-demo-key`     |
| Expected Control        | Rate limit enforcement             |

---

## 4. Test Command

Run this from Windows Command Prompt:

```cmd
cd /d D:\api-security-observatory-

for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

---

## 5. Expected Behavior

The first few requests may return a normal health response:

```json
{
  "status": "healthy"
}
```

After repeated requests, Kong should return a rate limit response.

Verified behavior:

```text
API rate limit exceeded
```

---

## 6. Test Result

```text
PASS
```

---

## 7. What This Confirms

This test confirms that:

```text
Kong rate limiting is enabled.
Authenticated requests are counted by the gateway.
Excessive repeated requests are restricted.
The gateway can enforce traffic control before backend overload.
Rate limiting evidence can be generated using curl.
```

---

## 8. Why This Test Matters

APIs are commonly abused using repeated requests.

Rate limiting helps reduce:

```text
Brute-force style activity
Bot-driven request bursts
Denial-of-service style traffic
API scraping
Excessive client behavior
Unexpected traffic spikes
```

In this project, rate limiting demonstrates a practical gateway-level defense.

---

## 9. Validation Flow

```text
Send repeated authenticated requests
Observe normal responses first
Continue sending requests
Confirm Kong returns rate limit response
Record output as evidence
```

---

## 10. Failure Conditions

This test fails if:

```text
All requests return {"status":"healthy"} without any rate limit response.
Kong does not enforce the configured limit.
The request bypasses Kong and reaches the backend directly.
The route is not matched.
The API key plugin blocks the request before rate limiting can be observed.
The Docker stack is not running.
```

---

## 11. Troubleshooting Commands

Check running containers:

```cmd
docker compose ps
```

Check Kong logs:

```cmd
docker logs observatory-kong --tail 50
```

Check API logs:

```cmd
docker logs observatory-api --tail 50
```

Restart Kong:

```cmd
docker compose restart kong
```

Restart the full stack:

```cmd
docker compose up -d
```

---

## 12. Evidence to Capture

Recommended evidence file:

```text
10-EVIDENCE-VAULT\api\rate-limiting-test-output.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\api\rate-limiting-test.png
```

Recommended Grafana evidence:

```text
07-GRAFANA-DASHBOARDS\screenshots\api-risk-events-live.png
07-GRAFANA-DASHBOARDS\screenshots\dashboard-overview.png
```

---

## 13. Related Alerting

This test can support traffic-spike and anomaly alerting validation.

Related alert rule documents:

```text
07-GRAFANA-DASHBOARDS\alert-rules\api-traffic-spike-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\three-sigma-anomaly-alert.md
```

Related Prometheus metric:

```promql
kong_nginx_requests_total
```

---

## 14. False Positive Considerations

Rate limiting may trigger during:

```text
Manual curl loop testing
Burp Suite testing
OWASP ZAP scanning
Dashboard demo traffic
Repeated health checks
Intentional validation activity
```

In the local lab, these are expected during controlled testing.

---

## 15. Honest Limitations

This test validates rate limiting only in the local Docker lab.

Limitations:

```text
This does not prove production-scale denial-of-service protection.
This does not include distributed attacker simulation.
This does not include per-user behavioral analytics.
This does not include advanced bot detection.
Threshold behavior depends on the Kong rate limiting configuration.
```

---

## 16. Professional Summary

The rate limiting test confirms that Kong Gateway can restrict excessive authenticated requests in the API Security Observatory project.

This validates an important API security control and provides evidence that the gateway can reduce repeated request abuse before traffic reaches the backend API.

