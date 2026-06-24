# Anomaly Detection Methodology

## 1. Purpose

This document explains the anomaly detection methodology planned and documented for the **API Security Observatory** project.

The project uses a simple statistical approach called **3-Sigma anomaly detection** to identify abnormal API request volume based on Kong Gateway metrics collected by Prometheus.

This methodology is designed for a local educational cybersecurity lab and portfolio demonstration. It is not a production-grade anomaly detection system.

---

## 2. What This Module Does

This module documents how abnormal API traffic can be detected using Prometheus metrics and Grafana dashboards.

It focuses on:

* Monitoring API request volume
* Calculating recent traffic baseline
* Calculating traffic variation
* Building a 3-Sigma threshold
* Comparing current traffic against that threshold
* Supporting dashboard and alerting design

---

## 3. What This Module Does Not Claim

This project does not claim that the anomaly detection system is production-ready.

It does not currently prove:

* Enterprise-grade anomaly detection
* Machine learning-based detection
* Long-term historical baselining
* Per-user behavior analytics
* Per-IP anomaly scoring
* SIEM-level correlation
* Production alert routing
* Complete incident automation

The 3-Sigma logic is documented and prepared for Grafana/Prometheus usage in a local Docker lab.

---

## 4. Data Source

The anomaly detection logic uses metrics exposed by Kong Gateway.

Kong metrics endpoint:

```text
http://localhost:8001/metrics
```

Primary verified metric:

```promql
kong_nginx_requests_total
```

This metric represents HTTP request activity observed by Kong.

---

## 5. Current Request Rate Query

The current request volume is calculated using a one-minute window:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

Purpose:

```text
Shows how many HTTP requests passed through Kong in the last one minute.
```

---

## 6. Baseline Query

The baseline is calculated using the average one-minute request volume over the previous fifteen minutes:

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

Purpose:

```text
Estimates normal recent API traffic volume.
```

---

## 7. Standard Deviation Query

Standard deviation measures how much traffic normally varies from the average:

```promql
stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

Purpose:

```text
Measures normal traffic fluctuation during the baseline window.
```

---

## 8. 3-Sigma Threshold Query

The 3-Sigma threshold is calculated as:

```text
Average + 3 x Standard Deviation
```

PromQL query:

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

Purpose:

```text
Creates an upper threshold for abnormal request volume.
```

---

## 9. Anomaly Detection Condition

The anomaly condition compares current request volume against the 3-Sigma threshold:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
>
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

Interpretation:

| Result | Meaning                                    |
| -----: | ------------------------------------------ |
|      0 | Current traffic is not above the threshold |
|      1 | Current traffic is above the threshold     |

---

## 10. Anomaly Score Query

The anomaly score shows how far current traffic is above or below the threshold:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
-
(
  avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
  +
  3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
)
```

Interpretation:

|          Score | Meaning                    |
| -------------: | -------------------------- |
|    Less than 0 | Traffic is below threshold |
|              0 | Traffic is at threshold    |
| Greater than 0 | Traffic is above threshold |

---

## 11. Testing Approach

Traffic can be generated using repeated requests:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected behavior:

* Kong receives repeated requests.
* Prometheus records gateway request activity.
* Grafana can display traffic increase.
* Kong may trigger rate limiting after the configured request limit.
* The 3-Sigma query can be used to compare the traffic spike against the recent baseline.

---

## 12. Verified Project Evidence

The following items were verified during project work:

| Item                                                  | Status      |
| ----------------------------------------------------- | ----------- |
| Kong Gateway exposes Prometheus metrics               | Verified    |
| `kong_nginx_requests_total` metric is available       | Verified    |
| Repeated requests increase gateway traffic            | Verified    |
| Kong rate limiting triggers after repeated requests   | Verified    |
| PromQL queries were prepared for 3-Sigma dashboarding | Prepared    |
| Full production-grade anomaly alerting workflow       | Not claimed |

---

## 13. Relationship With Rate Limiting

Rate limiting and anomaly detection are different controls.

| Control           | Purpose                                            |
| ----------------- | -------------------------------------------------- |
| Rate Limiting     | Actively limits excessive requests                 |
| Anomaly Detection | Identifies unusual traffic patterns                |
| Grafana Alerting  | Can notify analysts when abnormal behavior appears |

Rate limiting is a prevention control.

Anomaly detection is a visibility and monitoring control.

---

## 14. Relationship With API4

This methodology supports visibility for:

```text
API4: Unrestricted Resource Consumption
```

API4 focuses on excessive resource usage.

A sudden spike in request volume may indicate API4-style abuse, scanner traffic, or misconfigured automation.

---

## 15. Why 3-Sigma Was Used

3-Sigma was selected because it is:

* Easy to explain
* Transparent
* Lightweight
* Suitable for Prometheus
* Useful for local lab demonstrations
* Commonly understood in monitoring and anomaly detection concepts

It is not used here as a complete enterprise behavioral analytics system.

---

## 16. Honest Limitations

This anomaly detection method has important limitations:

* It depends on recent traffic history.
* It may be unstable with very low traffic.
* Short lab testing windows can create weak baselines.
* Legitimate traffic bursts may appear anomalous.
* Slow and steady abuse may stay below the threshold.
* It does not identify attacker identity.
* It does not classify attack type by itself.
* It does not replace SIEM correlation.
* It is not machine learning.
* It is not production-ready without further tuning and evidence.

These limitations are documented clearly to avoid overstating the project.

---

## 17. Production Improvement Roadmap

To make this approach more production-ready, the following improvements would be required:

* Per-route traffic baselines
* Per-consumer baselines
* Per-IP anomaly tracking
* Longer historical baseline windows
* Error-rate anomaly detection
* Latency anomaly detection
* Endpoint-specific thresholds
* Alert routing to email, Slack, Teams, or PagerDuty
* SIEM integration
* False-positive tuning
* Incident response runbooks
* Dashboard evidence retention

---

## 18. Professional Summary

The API Security Observatory documents a 3-Sigma anomaly detection methodology using Kong Gateway metrics, Prometheus PromQL queries, and Grafana dashboarding.

The honest project position is:

```text
This is a local Docker-based educational security lab that demonstrates how API request volume anomaly detection can be designed and visualized using Prometheus and Grafana.
```

It is suitable for a cybersecurity portfolio project because it clearly shows the detection idea, the metric source, the query logic, the limitation, and the future production hardening path.

