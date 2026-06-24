# Rate Limit Spike Alert

## 1. Purpose

This document explains the Grafana alert rule design for detecting **API request volume spikes** and possible rate-limit abuse in the API Security Observatory project.

This alert is based on Kong Gateway metrics collected by Prometheus.

---

## 2. Honest Project Status

Use this status unless you have already created the Grafana alert rule and captured evidence:

```text
Kong request metrics and rate-limiting behavior were verified. The Grafana alert rule is documented and should be marked verified only after the rule is created, fired, and evidence is captured.
```

Do not claim full operational alerting unless you have Grafana alert evidence.

---

## 3. Alert Objective

The alert is designed to notify an analyst when API request volume becomes unusually high in a short time window.

This may indicate:

* Automated testing
* Scanner traffic
* Brute-force style behavior
* Scripted API abuse
* Repeated health-check traffic
* Accidental request loop
* Resource consumption attempt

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

Filtered HTTP traffic metric:

```promql
kong_nginx_requests_total{subsystem="http"}
```

---

## 6. Detection Query

Use this PromQL query:

```promql
sum(delta(kong_nginx_requests_total{subsystem="http"}[1m]))
```

This query calculates the number of HTTP requests processed by Kong during the last one minute.

---

## 7. Suggested Alert Condition

For this local lab, a practical condition is:

```text
Trigger when request count is greater than 20 in 1 minute.
```

This matches the project's local rate-limit testing behavior.

Suggested threshold:

```text
Greater than 20
```

Suggested evaluation window:

```text
1 minute
```

---

## 8. Recommended Alert Name

```text
Kong API Request Spike Detected
```

---

## 9. Recommended Severity

```text
Low to Medium
```

Reason:

A request spike may be caused by testing, a script loop, or suspicious activity. It should be reviewed, but it does not automatically prove an attack.

---

## 10. Recommended Labels

```text
severity=medium
project=api-security-observatory
source=kong
alert_type=rate_limit_spike
environment=local-lab
```

---

## 11. Recommended Annotations

```text
summary: Kong API request spike detected
description: Kong Gateway processed more requests than the configured local threshold during the evaluation window.
runbook: 12-OPERATIONS-RUNBOOKS\anomaly-alert-investigation.md
dashboard: API Security Observatory - Alert Center
```

---

## 12. Test Command

Run this command to generate repeated API traffic:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected behavior:

```text
Kong receives repeated requests.
Prometheus records increased request activity.
Grafana request-rate panel shows a traffic spike.
Kong may return "API rate limit exceeded" after the configured limit is exceeded.
```

---

## 13. Expected Rate Limit Response

After repeated requests exceed the configured rate limit, Kong may return:

```json
{
  "message": "API rate limit exceeded"
}
```

This confirms that gateway-level rate limiting is active.

---

## 14. Verification Steps

Use these steps to verify the alert logic:

1. Run the traffic spike test command.
2. Open Grafana.
3. Go to Explore.
4. Select Prometheus.
5. Run the request-rate PromQL query.
6. Confirm that request volume increases.
7. Create or open the Grafana alert rule.
8. Confirm that the alert condition fires when the threshold is exceeded.
9. Capture screenshot evidence.

---

## 15. Evidence to Capture

Recommended screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\alert-rules-overview.png
```

Recommended proof file:

```text
10-EVIDENCE-VAULT\grafana\rate-limit-spike-alert-proof.txt
```

Recommended evidence should include:

* Test command
* Prometheus query result
* Grafana request-rate panel
* Rate-limit response if triggered
* Alert rule screenshot
* Alert firing status screenshot
* Timestamp

---

## 16. Relationship With API4

This alert supports visibility for:

```text
API4: Unrestricted Resource Consumption
```

A high request rate may indicate resource consumption abuse or automated API activity.

However, a request spike alone does not prove malicious behavior. It must be reviewed with other evidence.

---

## 17. Relationship With 3-Sigma Detection

This alert uses a simple static threshold.

The 3-Sigma anomaly alert uses a statistical threshold.

| Alert                  | Method                           |
| ---------------------- | -------------------------------- |
| Rate Limit Spike Alert | Static threshold                 |
| 3-Sigma Anomaly Alert  | Average + 3 x standard deviation |

Both are useful in a local lab, but they answer different questions.

---

## 18. Expected Analyst Action

When this alert fires, the analyst should:

* Check the source of traffic if available.
* Review whether rate limiting triggered.
* Check for blocked attack events near the same time.
* Review API risk events near the same time.
* Determine whether traffic came from curl, Burp, ZAP, or unknown activity.
* Capture evidence if validating the project.

---

## 19. Honest Limitations

This alert is based on request volume only.

Known limitations:

* It does not identify attacker identity.
* It does not classify payload type.
* It may trigger during legitimate testing.
* Local threshold values may not work in production.
* It depends on Kong metrics being scraped correctly.
* It does not prove a successful attack.
* Alert delivery is not verified unless Grafana notification evidence is captured.

---

## 20. Production Improvements

For production maturity, this alert could be improved with:

* Per-route request rate thresholds
* Per-consumer request rate thresholds
* Per-IP request rate tracking
* HTTP status code breakdown
* Error-rate correlation
* Latency correlation
* Rate-limit violation metrics
* SIEM forwarding
* Alert grouping and deduplication
* Different thresholds for public and internal APIs

---

## 21. Professional Summary

The Rate Limit Spike Alert provides visibility when API request volume increases above a defined local threshold.

The alert demonstrates:

* Kong Gateway metric monitoring
* Prometheus-based alert logic
* API abuse visibility
* Rate-limit validation support
* Grafana alert rule design

The honest project position is that Kong metrics and rate limiting were verified, while full Grafana alert delivery should only be claimed after alert evidence is captured.

