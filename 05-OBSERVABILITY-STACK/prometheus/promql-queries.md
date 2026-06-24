# PromQL Queries for API Security Observatory

## 1. Purpose

This document contains the PromQL queries used in the **API Security Observatory** project.

PromQL is used to query Prometheus metrics collected from Kong Gateway. These queries support API traffic monitoring, gateway observability, request-rate analysis, and 3-Sigma anomaly detection in Grafana.

---

## 2. Prometheus Role in This Project

Prometheus collects metrics from Kong Gateway.

Kong exposes metrics at:

```text
http://localhost:8001/metrics
```

Prometheus stores those metrics and makes them available for Grafana dashboards.

---

## 3. Primary Metric Used

The main verified Kong metric used in this project is:

```promql
kong_nginx_requests_total
```

This metric represents HTTP request activity observed by Kong.

It is used for:

* API traffic monitoring
* Request volume tracking
* Traffic spike visibility
* 3-Sigma anomaly detection
* Grafana dashboard panels
* Alerting logic

---

## 4. Basic Kong Request Counter

```promql
kong_nginx_requests_total
```

### Purpose

Shows the total number of HTTP requests observed by Kong.

### Usage

Use this query to confirm that Kong metrics are being collected by Prometheus.

---

## 5. HTTP Request Counter Only

```promql
kong_nginx_requests_total{subsystem="http"}
```

### Purpose

Filters the Kong request counter to HTTP request traffic.

### Usage

This is useful when the dashboard should focus only on HTTP gateway traffic.

---

## 6. Request Rate Per Minute

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

### Purpose

Calculates the number of Kong HTTP requests observed during the last one minute.

### Used For

* Current API traffic panel
* Request spike monitoring
* Traffic baseline analysis
* 3-Sigma anomaly detection input

---

## 7. Five-Minute Request Rate

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[5m]))
```

### Purpose

Calculates request volume over a five-minute window.

### Used For

* Smoother traffic trend visibility
* Less noisy dashboard panels
* Short-term traffic comparison

---

## 8. Average Request Rate Baseline

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Purpose

Calculates the average one-minute request volume over the last fifteen minutes.

### Used For

This is the baseline value used in the 3-Sigma anomaly detection logic.

---

## 9. Standard Deviation of Request Rate

```promql
stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Purpose

Calculates how much the one-minute request volume varies over the last fifteen minutes.

### Used For

This identifies how normal traffic fluctuates before calculating anomaly thresholds.

---

## 10. 3-Sigma Anomaly Threshold

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Purpose

Calculates the upper anomaly threshold using the 3-Sigma method.

### Meaning

If current traffic is higher than:

```text
average traffic + 3 x standard deviation
```

then the traffic may be abnormal.

---

## 11. Current Traffic Compared With 3-Sigma Threshold

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
>
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Purpose

Returns true when current API traffic exceeds the calculated 3-Sigma threshold.

### Used For

* Grafana alert rules
* Anomaly alert status panel
* API abuse detection
* Traffic spike detection

---

## 12. 3-Sigma Anomaly Score

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
-
(
  avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
  +
  3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
)
```

### Purpose

Shows how far current traffic is above or below the 3-Sigma anomaly threshold.

### Interpretation

|          Value | Meaning                            |
| -------------: | ---------------------------------- |
|    Less than 0 | Traffic is below anomaly threshold |
|     Equal to 0 | Traffic is at threshold            |
| Greater than 0 | Traffic exceeds anomaly threshold  |

---

## 13. Gateway Traffic Spike Panel Query

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

### Recommended Grafana Panel

```text
Time series
```

### Panel Title

```text
Kong API Request Rate - 1 Minute
```

---

## 14. 3-Sigma Threshold Panel Query

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Recommended Grafana Panel

```text
Time series
```

### Panel Title

```text
3-Sigma API Traffic Threshold
```

---

## 15. Anomaly Alert Status Query

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
>
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Recommended Grafana Panel

```text
Stat
```

### Panel Title

```text
3-Sigma Anomaly Alert Status
```

### Expected Meaning

| Result | Meaning                  |
| -----: | ------------------------ |
|      0 | No anomaly detected      |
|      1 | Traffic anomaly detected |

---

## 16. API Request Baseline Panel

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Recommended Grafana Panel

```text
Time series
```

### Panel Title

```text
API Traffic Baseline - 15 Minute Average
```

---

## 17. API Traffic Variability Panel

```promql
stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

### Recommended Grafana Panel

```text
Time series
```

### Panel Title

```text
API Traffic Standard Deviation
```

---

## 18. Query Verification Command

Prometheus metrics can be verified from the command line using Kong's metrics endpoint:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected result:

```text
kong_nginx_requests_total
```

If this metric appears, Kong is exposing request metrics correctly.

---

## 19. Generating Traffic for Testing

Use this command to generate API traffic through Kong:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected behavior:

* Normal requests return health responses.
* After the configured rate limit is exceeded, Kong returns a rate limit message.
* Prometheus records the increased request activity.
* Grafana panels show the traffic spike.

---

## 20. Rate Limiting Evidence

The rate limiting test may produce:

```json
{
  "message": "API rate limit exceeded"
}
```

This confirms that Kong is enforcing traffic control while Prometheus records gateway request activity.

---

## 21. Relationship With Security Monitoring

PromQL queries provide numerical traffic visibility.

Loki and LogQL provide log-based security visibility.

Together they support:

| Data Source | Purpose                                  |
| ----------- | ---------------------------------------- |
| Prometheus  | Metrics and traffic volume               |
| Loki        | Logs and detection events                |
| Grafana     | Visualization and alerting               |
| Kong        | Gateway metrics and security enforcement |
| Flask API   | Risk scoring and structured JSON logs    |

---

## 22. Honest Limitation

These PromQL queries are designed for a local Docker-based lab.

Known limitations:

* Metrics are based on local Kong traffic.
* The project uses a simple single-node Kong setup.
* The 3-Sigma model depends on available traffic history.
* Short testing windows may produce unstable baselines.
* The queries do not replace production-grade anomaly detection.
* Distributed gateway environments would require additional labels and aggregation logic.

---

## 23. Production Improvements

For production maturity, PromQL monitoring should include:

* Per-route traffic metrics
* Per-consumer traffic metrics
* HTTP status code breakdown
* Latency percentile monitoring
* Error-rate alerts
* Redis-backed rate-limit metrics
* Multi-node Kong aggregation
* SLO and SLA dashboards
* Alert routing to incident response tools
* SIEM integration for correlation

---

## 24. Professional Summary

These PromQL queries allow the API Security Observatory to monitor gateway traffic, calculate request baselines, detect abnormal request spikes, and support 3-Sigma anomaly detection in Grafana.

The queries demonstrate practical observability skills using Kong, Prometheus, and Grafana in an API security monitoring environment.

