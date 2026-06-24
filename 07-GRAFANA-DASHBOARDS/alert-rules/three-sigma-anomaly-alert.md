# 3-Sigma Anomaly Alert

## 1. Purpose

This document explains the Grafana alert rule design for detecting **abnormal API traffic volume** using the 3-Sigma methodology in the API Security Observatory project.

This alert is based on Kong Gateway request metrics collected by Prometheus.

---

## 2. Honest Project Status

Use this status unless you have already created the Grafana alert rule and captured evidence:

```text
3-Sigma PromQL logic is documented and prepared for Grafana alerting. The alert rule should be marked verified only after it is created in Grafana, triggered, and evidence is captured.
```

Do not claim this is production-grade anomaly detection.

---

## 3. Alert Objective

The alert is designed to notify an analyst when current API request volume exceeds a recent statistical baseline.

This may indicate:

* API abuse
* Scanner traffic
* Sudden request spike
* Misconfigured client
* Automated testing loop
* Denial-of-service style behavior
* Unusual API traffic pattern

---

## 4. Data Source

```text
Prometheus
```

The alert uses Kong Gateway metrics scraped by Prometheus.

---

## 5. Metric Source

Primary metric:

```promql
kong_nginx_requests_total
```

Filtered HTTP request metric:

```promql
kong_nginx_requests_total{subsystem="http"}
```

---

## 6. Current Traffic Query

This query calculates the number of HTTP requests processed by Kong in the last one minute:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

---

## 7. 3-Sigma Threshold Query

This query calculates:

```text
Average request rate + 3 x standard deviation
```

PromQL:

```promql
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

---

## 8. Alert Condition Query

Use this PromQL query for the alert condition:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
>
avg_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m]) + 3 * stddev_over_time(sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))[15m:1m])
```

Interpretation:

| Result | Meaning                                            |
| -----: | -------------------------------------------------- |
|      0 | Current traffic is not above the anomaly threshold |
|      1 | Current traffic is above the anomaly threshold     |

---

## 9. Recommended Alert Name

```text
3-Sigma API Traffic Anomaly Detected
```

---

## 10. Recommended Severity

```text
Medium
```

Reason:

An API traffic anomaly may indicate suspicious activity, but it does not prove malicious behavior by itself. It requires analyst review.

---

## 11. Suggested Evaluation Settings

Recommended local lab settings:

| Setting             |                   Suggested Value |
| ------------------- | --------------------------------: |
| Evaluation interval |                          1 minute |
| Baseline window     |                        15 minutes |
| Threshold method    |  Average + 3 x standard deviation |
| Trigger condition   | Current traffic exceeds threshold |

These settings are suitable for demonstration. Production environments require tuning.

---

## 12. Recommended Labels

```text
severity=medium
project=api-security-observatory
source=kong
alert_type=three_sigma_anomaly
environment=local-lab
```

---

## 13. Recommended Annotations

```text
summary: API traffic exceeded 3-Sigma anomaly threshold
description: Kong Gateway request volume is higher than the recent average plus three standard deviations.
runbook: 12-OPERATIONS-RUNBOOKS\anomaly-alert-investigation.md
dashboard: API Security Observatory - Alert Center
```

---

## 14. Test Command

Run this command to generate repeated API traffic:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected behavior:

```text
Kong receives repeated requests.
Prometheus records increased gateway traffic.
Grafana request-rate panels show increased traffic.
The anomaly condition may trigger depending on the current baseline.
```

---

## 15. Important Testing Note

In a small local lab, the 3-Sigma alert may not always fire immediately.

This is normal because the threshold depends on:

* Recent traffic history
* Baseline window
* Standard deviation
* How much traffic already exists
* How fast test traffic is generated
* Current Prometheus scrape timing

So the correct honest statement is:

```text
The 3-Sigma query is prepared and can be visualized in Grafana. Alert firing depends on local traffic baseline and threshold behavior.
```

---

## 16. Verification Steps

Use these steps to verify the alert logic:

1. Open Grafana.
2. Go to Explore.
3. Select Prometheus.
4. Run the current request rate query.
5. Run the 3-Sigma threshold query.
6. Generate repeated API traffic.
7. Confirm request volume increases.
8. Create or open the Grafana alert rule.
9. Confirm whether the alert fires based on the current baseline.
10. Capture screenshot evidence.

---

## 17. Evidence to Capture

Recommended screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\three-sigma-anomaly-panel.png
```

Recommended alert evidence screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\alert-rules-overview.png
```

Recommended proof file:

```text
10-EVIDENCE-VAULT\grafana\three-sigma-anomaly-alert-proof.txt
```

Recommended evidence should include:

* Prometheus request-rate query
* 3-Sigma threshold query
* Anomaly condition query
* Traffic generation command
* Grafana panel screenshot
* Alert rule screenshot if created
* Alert firing screenshot if triggered

---

## 18. Relationship With Rate Limit Spike Alert

The 3-Sigma anomaly alert and rate limit spike alert are related but different.

| Alert                  | Method                | Purpose                                        |
| ---------------------- | --------------------- | ---------------------------------------------- |
| Rate Limit Spike Alert | Static threshold      | Detects traffic above a fixed request count    |
| 3-Sigma Anomaly Alert  | Statistical threshold | Detects traffic above recent baseline behavior |

The rate limit spike alert is simpler.

The 3-Sigma alert is more adaptive but depends on traffic history.

---

## 19. Relationship With API4

This alert supports visibility for:

```text
API4: Unrestricted Resource Consumption
```

Abnormal request volume may indicate resource abuse, scanner traffic, or automated request activity.

However, the alert does not prove API4 abuse by itself. It is a monitoring signal that requires analyst review.

---

## 20. Expected Analyst Action

When this alert fires, the analyst should:

* Review request volume in Grafana.
* Check if rate limiting triggered.
* Review Kong logs for blocked attacks.
* Review API risk events near the same time.
* Identify whether the traffic came from curl, Burp, ZAP, or unknown activity.
* Capture evidence for project validation.
* Decide whether this is expected testing or suspicious activity.

---

## 21. Honest Limitations

This alert has important limitations:

* It is not machine learning.
* It depends on recent traffic history.
* It may not work well with very low traffic.
* It may not fire during short testing windows.
* It may trigger during legitimate traffic bursts.
* It does not identify attacker identity.
* It does not classify payload type.
* It does not prove compromise.
* It requires Grafana alert evidence before being marked verified.

---

## 22. Production Improvements

For production maturity, this alert could be improved with:

* Per-route anomaly detection
* Per-consumer anomaly detection
* Per-IP anomaly detection
* Longer historical baseline windows
* Error-rate anomaly detection
* Latency anomaly detection
* Endpoint-specific thresholds
* Alert routing by severity
* SIEM correlation
* False-positive tuning
* Business-hours-aware thresholds

---

## 23. Professional Summary

The 3-Sigma Anomaly Alert documents a statistical approach for identifying abnormal API request volume using Kong metrics, Prometheus, and Grafana.

The honest project position is:

```text
The 3-Sigma anomaly detection logic is documented and prepared for Grafana-based monitoring. It should be marked verified only after the alert rule is created, triggered, and evidence is captured.
```

This keeps the project technically useful, professional, and truthful.

