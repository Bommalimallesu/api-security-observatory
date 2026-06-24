# Service Port Mapping

## Purpose

This document describes the service-to-port mapping used in the **API Security Observatory** project.

The project runs as a local Docker Compose security lab. Each service has a specific role in the API security, observability, detection, and reporting pipeline.

This document helps operators, reviewers, and interviewers understand:

* Which services are exposed on localhost
* Which services communicate internally through Docker networking
* Which ports are used for API access, dashboards, logs, and metrics
* Which services are security-critical
* Which endpoints were verified during testing

---

## Deployment Context

The project was deployed locally using Docker Compose.

Verified project path:

```text
D:\api-security-observatory-
```

The main external entry point for API traffic is Kong Gateway:

```text
http://localhost:8000
```

The backend Flask API runs inside Docker and is reached through Kong, not directly by normal users.

---

## Service Port Summary

| Component            | Container Name           |    Internal Port |            Host Port | Purpose                              |
| -------------------- | ------------------------ | ---------------: | -------------------: | ------------------------------------ |
| Flask API            | `observatory-api`        |           `5000` | Not directly exposed | Backend API service and risk scoring |
| Kong Proxy           | `observatory-kong`       |           `8000` |               `8000` | Main API gateway endpoint            |
| Kong Admin / Metrics | `observatory-kong`       |           `8001` |               `8001` | Kong admin/metrics endpoint          |
| Grafana              | `observatory-grafana`    |           `3000` |               `3000` | Dashboards and alerting              |
| Loki                 | `observatory-loki`       |           `3100` |               `3100` | Log storage API                      |
| Prometheus           | `observatory-prometheus` |           `9090` |               `9090` | Metrics query UI                     |
| Promtail             | `observatory-promtail`   | Internal service | Not directly exposed | Docker log collection                |

---

## External Access Points

These services are reachable from the Windows host through `localhost`.

| Service            | URL                     | Used For                                          |
| ------------------ | ----------------------- | ------------------------------------------------- |
| Kong Gateway       | `http://localhost:8000` | API requests, Burp Suite, OWASP ZAP, curl testing |
| Kong Metrics/Admin | `http://localhost:8001` | Kong metrics verification                         |
| Grafana            | `http://localhost:3000` | Security dashboards and alerting                  |
| Loki               | `http://localhost:3100` | Loki readiness check and log API                  |
| Prometheus         | `http://localhost:9090` | Prometheus metrics UI                             |

---

## Main API Gateway Port

### Port `8000` - Kong Proxy

Kong Proxy is the main external API entry point.

All normal API requests should go through:

```text
http://localhost:8000
```

Verified examples:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/api/echo
```

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Kong enforces the following controls on this port:

* API key authentication
* Rate limiting
* Active request blocking
* Request forwarding to Flask API
* Gateway logging
* Request metadata headers

---

## Kong Metrics/Admin Port

### Port `8001` - Kong Admin / Metrics

Kong exposes metrics through port `8001`.

This was verified using:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Verified metric:

```text
kong_nginx_requests_total
```

This metric is used by Prometheus and Grafana for:

* API traffic monitoring
* Request volume analysis
* 3-Sigma anomaly detection
* Anomaly alerting logic

Important note:

Port `8001` should not be exposed publicly in a real production deployment. In this local lab, it is exposed for learning, testing, and Prometheus scraping.

---

## Flask API Port

### Internal Port `5000` - Flask API

The Flask API runs inside the `observatory-api` container on port:

```text
5000
```

The API service is reached internally by Kong.

The main backend endpoints are:

| Endpoint          | Purpose                              |
| ----------------- | ------------------------------------ |
| `/`               | Root service check                   |
| `/health`         | Health check                         |
| `/api/echo`       | Echo request details and risk result |
| `/api/risk-score` | API risk scoring output              |
| `/metrics`        | Basic JSON development metrics       |

Normal users should not directly access the Flask container. They should access the API through Kong on port `8000`.

---

## Grafana Port

### Port `3000` - Grafana

Grafana is available at:

```text
http://localhost:3000
```

Grafana is used for:

* SOC-style security dashboard
* Blocked attack feed
* API risk event monitoring
* OWASP API Top 10 risk mapping
* 3-Sigma traffic anomaly detection
* Anomaly status panel
* Alerting configuration

Grafana reads logs from Loki and metrics from Prometheus.

---

## Loki Port

### Port `3100` - Loki

Loki is available at:

```text
http://localhost:3100
```

Loki stores logs collected by Promtail.

Loki readiness was verified using:

```cmd
curl http://localhost:3100/ready
```

Final expected response:

```text
ready
```

During startup, Loki may temporarily return:

```text
Ingester not ready: waiting for 15s after being ready
```

This is normal during service startup.

---

## Prometheus Port

### Port `9090` - Prometheus

Prometheus is available at:

```text
http://localhost:9090
```

Prometheus scrapes Kong metrics and supports Grafana dashboards.

The main verified metric used in this project is:

```promql
kong_nginx_requests_total
```

This metric supports the 3-Sigma anomaly detection logic.

---

## Promtail Log Collection

Promtail does not need to be accessed directly from the host during normal project use.

Promtail collects Docker container logs and forwards them to Loki.

Log collection flow:

```text
Docker containers
        v
Promtail
        v
Loki
        v
Grafana
```

Promtail collects logs from:

* `observatory-api`
* `observatory-kong`
* `observatory-grafana`
* `observatory-loki`
* `observatory-prometheus`
* `observatory-promtail`

---

## Security Validation Ports

The same Kong Gateway port was used for curl, Burp Suite Community, and OWASP ZAP validation.

| Tool                 | Target                  |
| -------------------- | ----------------------- |
| curl                 | `http://localhost:8000` |
| Burp Suite Community | `http://localhost:8000` |
| OWASP ZAP            | `http://localhost:8000` |

The API key header used during validation was:

```text
apikey: observatory-demo-key
```

---

## Verified Port Tests

### 1. Kong Health Through Gateway

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

---

### 2. Authentication Failure

```cmd
curl http://localhost:8000/health
```

Expected response:

```json
{
  "message":"No API key found in request"
}
```

---

### 3. Loki Readiness

```cmd
curl http://localhost:3100/ready
```

Expected response after startup:

```text
ready
```

---

### 4. Kong Metrics

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected output contains:

```text
kong_nginx_requests_total
```

---

### 5. Prometheus UI

```text
http://localhost:9090
```

Used to inspect and validate Prometheus metrics.

---

### 6. Grafana UI

```text
http://localhost:3000
```

Used to view dashboards and alert status.

---

## Security Notes

The following ports are intentionally exposed for this local lab:

|   Port | Risk if Publicly Exposed    | Current Use              |
| -----: | --------------------------- | ------------------------ |
| `8000` | API gateway access          | Required for lab testing |
| `8001` | Kong metrics/admin exposure | Local metrics validation |
| `3000` | Grafana dashboard access    | Local SOC dashboard      |
| `3100` | Loki log API exposure       | Local log validation     |
| `9090` | Prometheus metrics UI       | Local metrics validation |

In a production environment:

* Kong Admin/Metrics access should be restricted.
* Grafana should require strong authentication.
* Loki and Prometheus should not be publicly exposed.
* Secrets should not be stored directly in configuration files.
* TLS should be used for external access.
* Access control should be enforced at network and application layers.

---

## Verified Working Port Map

|   Port |             Status | Evidence                                          |
| -----: | -----------------: | ------------------------------------------------- |
| `8000` |            Working | API health, auth, blocking, risk scoring verified |
| `8001` |            Working | `kong_nginx_requests_total` metric verified       |
| `3000` |            Working | Grafana dashboards used                           |
| `3100` |            Working | Loki readiness returned `ready`                   |
| `9090` |            Working | Prometheus used for 3-Sigma metrics               |
| `5000` | Working internally | Flask API reached through Kong                    |

---

## Summary

The service port mapping confirms that the API Security Observatory runs as a local Docker Compose-based security lab.

The architecture exposes Kong Gateway as the main API entry point and uses Grafana, Loki, Promtail, and Prometheus to provide monitoring, log aggregation, metrics, dashboards, and anomaly detection.

All core service ports required for the project were verified during testing.

