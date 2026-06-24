# Kong Rate Limiting Policy

## 1. Purpose

This document explains the **rate limiting policy** used in the API Security Observatory project.

Rate limiting is enforced at the **Kong API Gateway layer** before traffic reaches the Flask API backend. This protects the API from excessive request volume, basic abuse, brute-force style traffic, testing floods, and accidental overload.

---

## 2. Security Objective

The rate limiting policy is designed to:

* Limit the number of API requests per client
* Reduce API abuse and noisy traffic
* Protect backend resources from excessive load
* Generate clear evidence of abuse control
* Support security monitoring in Grafana and Prometheus
* Demonstrate API protection aligned with modern DevSecOps and SOC workflows

---

## 3. Where Rate Limiting Is Enforced

Rate limiting is enforced by **Kong Gateway**, not by the Flask API.

```text
Client / Tester / Scanner
        |
        v
Kong API Gateway
        |
        |-- API Key Authentication
        |-- Rate Limiting Policy
        |-- Active Blocking Policy
        |
        v
Flask API Service
```

This means excessive requests are stopped at the gateway before they can overload the backend API.

---

## 4. Current Rate Limit Configuration

The current policy limits API traffic to:

```text
20 requests per minute
```

This value was selected for the local educational lab because it is low enough to test quickly and high enough to allow normal manual testing.

---

## 5. Kong Plugin Configuration

The rate limiting policy is configured in `kong.yml`.

Example configuration:

```yaml
plugins:
  - name: rate-limiting
    config:
      minute: 20
      policy: local
```

Explanation:

| Field    | Meaning                                       |
| -------- | --------------------------------------------- |
| `name`   | Enables the Kong rate-limiting plugin         |
| `minute` | Maximum number of requests allowed per minute |
| `policy` | Local counter storage inside Kong             |

---

## 6. Why `policy: local` Is Used

The lab uses:

```yaml
policy: local
```

This is suitable for a single-node Docker-based project.

In production, a distributed backend such as Redis would normally be used so that multiple Kong nodes share the same rate limit counters.

| Environment                   | Recommended Policy  |
| ----------------------------- | ------------------- |
| Local Docker lab              | `local`             |
| Single gateway demo           | `local`             |
| Production multi-node gateway | Redis-backed policy |

---

## 7. Expected Rate Limit Headers

When a valid request is sent through Kong, rate limit headers are returned in the response.

Example response headers:

```http
X-RateLimit-Limit-Minute: 20
X-RateLimit-Remaining-Minute: 19
RateLimit-Limit: 20
RateLimit-Remaining: 19
RateLimit-Reset: 27
```

These headers prove that Kong is applying rate limiting to the request.

---

## 8. Verification Command

Run the following command from Command Prompt:

```cmd
curl -i -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected successful response:

```http
HTTP/1.1 200 OK
X-RateLimit-Limit-Minute: 20
X-RateLimit-Remaining-Minute: 19
Via: kong/3.9.2
```

Expected response body:

```json
{"status":"healthy"}
```

---

## 9. Rate Limit Stress Test

To verify that rate limiting works, send repeated requests quickly.

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected result:

The first requests should return:

```json
{"status":"healthy"}
```

After the configured limit is exceeded, Kong should return:

```json
{
  "message": "API rate limit exceeded"
}
```

---

## 10. Verified Project Result

During project validation, repeated requests were sent to the `/health` endpoint.

Observed result:

```text
API rate limit exceeded
```

This confirms that Kong rate limiting is working correctly.

---

## 11. Security Value

Rate limiting provides protection against:

* Basic API abuse
* Excessive request volume
* Simple brute-force style traffic
* Accidental script loops
* Scanner-generated traffic spikes
* Resource exhaustion attempts

It supports OWASP API security concerns related to unrestricted resource consumption.

Relevant OWASP API Security Top 10 mapping:

```text
API4: Unrestricted Resource Consumption
```

---

## 12. Interaction With Authentication

Rate limiting is applied together with API key authentication.

The request must include:

```http
apikey: observatory-demo-key
```

If the key is missing, the request is blocked by authentication before normal backend access.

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

## 13. Interaction With Active Blocking

Rate limiting controls request volume.

Active blocking controls malicious payloads.

Both controls work together:

| Control         | Purpose                        |
| --------------- | ------------------------------ |
| Authentication  | Allows only known API clients  |
| Rate Limiting   | Limits request volume          |
| Active Blocking | Blocks malicious payloads      |
| Risk Scoring    | Scores suspicious API requests |
| Logging         | Sends evidence to Loki/Grafana |

Example malicious request:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected result:

```json
{"message":"Request blocked by API Security Observatory"}
```

In this case, the active blocker stops the request because the payload is malicious.

---

## 14. Monitoring and Observability

Rate limiting contributes to the observability pipeline because requests through Kong increase gateway metrics.

Prometheus scrapes Kong metrics from:

```text
http://localhost:8001/metrics
```

Verified metric:

```text
kong_nginx_requests_total
```

This metric is used in Grafana for:

* API request monitoring
* Traffic baseline visibility
* 3-Sigma anomaly detection
* Security posture dashboards

---

## 15. Evidence to Capture

For GitHub and project documentation, capture the following evidence:

| Evidence                                   | Recommended File                                                  |
| ------------------------------------------ | ----------------------------------------------------------------- |
| Successful request with rate limit headers | `10-EVIDENCE-VAULT/api/rate-limit-headers.txt`                    |
| Repeated request test output               | `10-EVIDENCE-VAULT/api/rate-limit-proof.txt`                      |
| Screenshot of terminal test                | `10-EVIDENCE-VAULT/screenshots/rate-limit-test.png`               |
| Grafana traffic spike panel                | `07-GRAFANA-DASHBOARDS/screenshots/three-sigma-anomaly-panel.png` |

---

## 16. Limitations

This lab uses a simple local rate limit policy.

Known limitations:

* Local counter is not shared across multiple Kong nodes
* No per-user business logic quota
* No Redis-backed distributed rate limit storage
* No dynamic user-tier quota configuration
* No production-grade identity-aware throttling

These are acceptable for an educational Docker-based security observability project.

---

## 17. Production Improvements

For a production deployment, the following improvements are recommended:

* Use Redis-backed distributed rate limiting
* Apply different limits per consumer or API plan
* Add OAuth2/JWT-based identity controls
* Add separate limits for sensitive endpoints
* Add burst control and sliding-window logic
* Integrate alerts for repeated rate-limit violations
* Export rate-limit events into SIEM or SOAR workflows

---

## 18. Professional Summary

The Kong rate limiting policy protects the API Security Observatory from excessive request volume and demonstrates a core API gateway control used in real-world API security programs.

The implementation proves that the project can:

* Enforce API traffic limits
* Block excessive requests at the gateway
* Preserve backend API stability
* Generate observable security signals
* Support OWASP API4 detection and reporting
* Provide validation evidence for security documentation

This makes the rate limiting policy an important part of the overall API security architecture.

