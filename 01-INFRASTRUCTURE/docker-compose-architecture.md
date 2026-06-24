# Docker Compose Architecture

## Purpose

This document explains how Docker Compose is used in the **API Security Observatory** project to run the complete local security lab stack.

The Docker Compose deployment provides a controlled local environment for:

* Running the protected API service
* Routing API traffic through Kong Gateway
* Enforcing API key authentication
* Applying rate limiting
* Blocking malicious API payloads
* Collecting container logs
* Storing logs in Loki
* Scraping gateway metrics with Prometheus
* Visualizing security events in Grafana
* Supporting 3-Sigma traffic anomaly detection
* Generating compliance-style evidence reports

This project uses Docker Compose as the main deployment method. It was not deployed using Kubernetes, Minikube, or a public cloud platform in the current completed version.

---

## Docker Compose Role in the Project

Docker Compose is the orchestration layer for the local lab.

It starts and connects the following services:

| Service      | Container Name           | Purpose                                                              |
| ------------ | ------------------------ | -------------------------------------------------------------------- |
| API Service  | `observatory-api`        | Flask backend API and risk scoring service                           |
| Kong Gateway | `observatory-kong`       | API gateway, authentication, rate limiting, active blocking, metrics |
| Grafana      | `observatory-grafana`    | Dashboards, alerting, and visualization                              |
| Loki         | `observatory-loki`       | Centralized log storage                                              |
| Promtail     | `observatory-promtail`   | Docker log collection and forwarding to Loki                         |
| Prometheus   | `observatory-prometheus` | Metrics collection from Kong                                         |

---

## Verified Running Containers

The Docker Compose stack was verified using:

```cmd
docker compose ps
```

The verified running services were:

```text
observatory-api
observatory-kong
observatory-grafana
observatory-loki
observatory-prometheus
observatory-promtail
```

Kong was also verified as healthy.

---

## High-Level Container Architecture

```text
                         +---------------------+
                         | Client / curl / Burp |
                         | OWASP ZAP           |
                         `----------+----------+
                                    |
                                    | HTTP :8000
                                    v
                         +---------------------+
                         | observatory-kong    |
                         | Kong API Gateway    |
                         |                     |
                         | - Routing           |
                         | - API key auth      |
                         | - Rate limiting     |
                         | - Active blocking   |
                         | - Metrics endpoint  |
                         `----------+----------+
                                    |
                                    | Internal Docker network
                                    v
                         +---------------------+
                         | observatory-api     |
                         | Flask API Service   |
                         |                     |
                         | - /health           |
                         | - /api/echo         |
                         | - /api/risk-score   |
                         | - /metrics          |
                         `----------+----------+
                                    |
                                    | Structured JSON logs
                                    v
+---------------------+   +---------------------+   +---------------------+
| observatory-promtail|--->| observatory-loki    |--->| observatory-grafana |
| Docker log shipper  |   | Log storage         |   | Dashboards          |
`---------------------+   `---------------------+   `---------------------+

                         +---------------------+
                         | observatory-        |
                         | prometheus          |
                         | Scrapes Kong metrics|
                         `----------+----------+
                                    |
                                    v
                         +---------------------+
                         | Grafana             |
                         | 3-Sigma detection   |
                         `---------------------+
```

---

## Service Responsibilities

## 1. `observatory-api`

The `observatory-api` container runs the Flask backend API.

It provides:

* `/` root endpoint
* `/health` health check endpoint
* `/api/echo` request echo and risk scoring endpoint
* `/api/risk-score` dedicated risk scoring endpoint
* `/metrics` basic JSON development metrics

The Flask API imports the custom risk scoring engine from:

```text
risk_engine.py
```

The API generates structured JSON logs for security analysis in Loki and Grafana.

Example risk event log type:

```text
api_risk_score
```

---

## 2. `observatory-kong`

The `observatory-kong` container runs Kong Gateway.

Kong is the main API entry point.

External users, curl, Burp Suite, and OWASP ZAP access the API through:

```text
http://localhost:8000
```

Kong provides:

* API gateway routing
* API key authentication
* Rate limiting
* Active request blocking
* Prometheus metrics exposure

Kong forwards allowed traffic to the Flask API service over the Docker network.

Verified behavior:

| Test                       | Result                 |
| -------------------------- | ---------------------- |
| Request without API key    | Blocked                |
| Request with valid API key | Allowed                |
| Too many requests          | Rate limited           |
| Malicious payload          | Blocked                |
| Normal request             | Forwarded to Flask API |

---

## 3. `observatory-prometheus`

The `observatory-prometheus` container collects metrics from Kong.

Prometheus was verified to scrape the Kong metrics endpoint.

Verified metric:

```text
kong_nginx_requests_total
```

This metric is used in Grafana for:

* API request volume monitoring
* Request rate analysis
* 3-Sigma anomaly detection
* Anomaly alerting logic

Verified command:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

---

## 4. `observatory-loki`

The `observatory-loki` container stores logs collected from the Docker containers.

Loki was verified using:

```cmd
curl http://localhost:3100/ready
```

Final expected result:

```text
ready
```

During startup, Loki may temporarily show:

```text
Ingester not ready: waiting for 15s after being ready
```

This is normal during startup.

---

## 5. `observatory-promtail`

The `observatory-promtail` container collects Docker container logs and sends them to Loki.

Promtail collects logs from:

* `observatory-api`
* `observatory-kong`
* `observatory-grafana`
* `observatory-loki`
* `observatory-prometheus`
* `observatory-promtail`

Promtail enables Grafana to search and display logs from API risk events and Kong blocker events.

Observed startup behavior showed Docker targets being added successfully.

Some warnings were observed when old/dead containers were removed or restarted. These warnings did not prevent current log collection.

---

## 6. `observatory-grafana`

The `observatory-grafana` container provides dashboards and alerting.

Grafana uses:

* Loki for logs
* Prometheus for metrics

Implemented dashboard capabilities include:

* Blocked Attack Feed
* Top Attack Payloads
* API Risk Events Live
* OWASP API Top 10 Risk Mapping
* True 3-Sigma API Traffic Anomaly Detection
* 3-Sigma Anomaly Alert Status

Grafana is available at:

```text
http://localhost:3000
```

---

## Network Flow

The Docker Compose network allows containers to communicate using service names.

Main internal service flow:

```text
Kong Gateway
    v
API Service
```

Telemetry flow:

```text
Container logs
    v
Promtail
    v
Loki
    v
Grafana
```

Metrics flow:

```text
Kong /metrics
    v
Prometheus
    v
Grafana
```

---

## External Access Points

| Service            | URL                     | Purpose                               |
| ------------------ | ----------------------- | ------------------------------------- |
| Kong API Gateway   | `http://localhost:8000` | Main API entry point                  |
| Kong Metrics/Admin | `http://localhost:8001` | Metrics and Kong admin/metrics access |
| Grafana            | `http://localhost:3000` | Dashboards and alerting               |
| Loki               | `http://localhost:3100` | Log storage API                       |
| Prometheus         | `http://localhost:9090` | Metrics UI                            |

---

## API Gateway Routing

The user does not directly access the Flask API container.

The intended request path is:

```text
User / Tester
    v
http://localhost:8000
    v
Kong Gateway
    v
Flask API container
```

This design allows Kong to enforce security controls before traffic reaches the backend API.

---

## Security Controls Enforced by Docker Compose Stack

The Docker Compose stack supports the following implemented controls:

| Security Control                  | Enforced By                     |
| --------------------------------- | ------------------------------- |
| API key authentication            | Kong Gateway                    |
| Rate limiting                     | Kong Gateway                    |
| Active malicious payload blocking | Kong Gateway pre-function logic |
| Risk scoring                      | Flask API risk engine           |
| OWASP API Top 10 mapping          | Flask API risk engine           |
| Security headers                  | Flask API                       |
| Structured JSON logging           | Flask API                       |
| Gateway blocker logs              | Kong                            |
| Metrics collection                | Prometheus                      |
| Log aggregation                   | Promtail + Loki                 |
| Dashboards and alerting           | Grafana                         |

---

## Verified Commands

### Start / rebuild stack

```cmd
docker compose up -d --build
```

### Check container status

```cmd
docker compose ps
```

### Check API health through Kong

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected result:

```json
{"status":"healthy"}
```

### Check authentication failure

```cmd
curl http://localhost:8000/health
```

Expected result:

```json
{
  "message":"No API key found in request"
}
```

### Check rate limiting

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected result after multiple requests:

```json
{
  "message":"API rate limit exceeded"
}
```

### Check active blocking

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected result:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## Logs and Evidence

Kong logs confirmed active blocking:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
```

Flask API logs confirmed structured risk events:

```text
api_risk_score
```

Prometheus confirmed Kong metrics:

```text
kong_nginx_requests_total
```

Compliance reports were generated from the project reporting script.

---

## Current Docker Compose Status

The Docker Compose architecture has been verified as working.

Verified components:

| Component            |              Status |
| -------------------- | ------------------: |
| API container        |             Working |
| Kong container       | Working and healthy |
| Grafana container    |             Working |
| Loki container       |             Working |
| Prometheus container |             Working |
| Promtail container   |             Working |
| Kong routing         |             Working |
| API authentication   |             Working |
| Rate limiting        |             Working |
| Active blocking      |             Working |
| Risk scoring         |             Working |
| Logging pipeline     |             Working |
| Metrics pipeline     |             Working |
| Dashboard pipeline   |             Working |

---

## Known Limitations

This Docker Compose architecture is designed for a local security lab.

Current limitations:

* It is not a production deployment.
* It does not use Kubernetes or Minikube.
* Flask runs with the development server.
* Authentication is API-key based, not OAuth2, JWT, or mTLS.
* Secrets are simplified for educational use.
* Persistence and backup design are not production-grade.
* Dashboard provisioning may need additional hardening for enterprise use.

---

## Future Improvements

Recommended future architecture improvements:

* Add Kubernetes or Minikube deployment option.
* Replace Flask development server with Gunicorn or Waitress.
* Add OAuth2 or JWT authentication.
* Add stronger secret management.
* Add CI/CD-based security testing.
* Add persistent Grafana provisioning.
* Add centralized SIEM integration.
* Add production-grade logging retention policies.
* Add automated evidence collection scripts.

---

## Summary

The Docker Compose architecture successfully runs the full API Security Observatory stack in a local lab environment.

It supports gateway security, API authentication, active blocking, API risk scoring, OWASP API Top 10 detection, centralized logging, Prometheus metrics, Grafana dashboards, 3-Sigma anomaly detection, validation with Burp Suite and OWASP ZAP, and compliance-style reporting.

This architecture is suitable for an advanced cybersecurity portfolio project and demonstrates practical API security observability and detection engineering concepts.


