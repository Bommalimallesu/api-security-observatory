# API Traffic Spike Alert

## 1. Alert Rule Name

```text
HIGH - API Traffic Spike
```

---

## 2. Purpose

This alert detects abnormal API request volume through Kong Gateway metrics.

The goal is to identify sudden request spikes that may indicate API abuse, bot activity, automated scanning, denial-of-service style traffic, or unexpected load against the protected API service.

---

## 3. Detection Source

| Field               | Value                       |
| ------------------- | --------------------------- |
| Platform            | Grafana Alerting            |
| Metric Source       | Prometheus                  |
| Gateway             | Kong API Gateway            |
| Metric              | `kong_nginx_requests_total` |
| Detection Type      | Request rate spike          |
| Severity            | High                        |
| Evaluation Interval | 1 minute                    |
| Alert Folder        | API Security Observatory    |

---

## 4. PromQL Query

```promql
rate(kong_nginx_requests_total[1m])
```

---

## 5. Alert Condition

```text
Trigger alert when the API request rate is greater than 0.1 requests per second.
```

Threshold:

```text
A > 0.1
```

Evaluation duration:

```text
for 1m
```

---

## 6. Why This Alert Matters

API traffic spikes can indicate abnormal activity.

Possible causes include:

* Automated scanning
* API abuse
* Bot traffic
* Repeated testing
* Brute-force style traffic
* Denial-of-service style behavior
* Unexpected application load

This alert helps identify when API request volume exceeds the expected local-lab baseline.

---

## 7. Grafana Labels

```json
{
  "service": "api",
  "severity": "high",
  "team": "soc"
}
```

---

## 8. Grafana Annotation Summary

```text
HIGH: API traffic spike detected.
```

---

## 9. Grafana Annotation Description

```text
API request volume exceeded the defined threshold. This may indicate abuse, bot activity, denial-of-service attempts, or abnormal client behavior. SOC analysts should investigate the traffic source and validate whether mitigation actions are required.
```

---

## 10. Notification Receiver

```text
SOC Test Notification
```

---

## 11. Expected Alert Behavior

When Kong request rate exceeds the configured threshold, Grafana should move this alert into a firing state.

The rule evaluates Kong request activity using Prometheus data.

---

## 12. Test Method

Run repeated API requests through Kong:

```cmd
cd /d D:\api-security-observatory-

for /L %i in (1,1,30) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Then check Grafana:

```text
Grafana -> Alerting -> Alert rules -> HIGH - API Traffic Spike
```

---

## 13. Expected Test Result

Expected normal API response:

```json
{
  "status": "healthy"
}
```

If rate limiting triggers, Kong may return:

```text
API rate limit exceeded
```

Expected Grafana behavior:

```text
The alert should fire when the request rate crosses the configured threshold.
```

---

## 14. SOC Investigation Steps

When this alert fires:

1. Open the alert rule in Grafana.
2. Check the current metric value.
3. Open Prometheus or Grafana Explore.
4. Review Kong request-rate metrics.
5. Check whether the spike was caused by testing, automation, or unexpected traffic.
6. Review Kong logs in Loki.
7. Check whether rate limiting also triggered.
8. Record evidence in the evidence vault.

---

## 15. Evidence to Capture

Recommended evidence files:

```text
10-EVIDENCE-VAULT\grafana\api-traffic-spike-alert.png
10-EVIDENCE-VAULT\grafana\api-traffic-spike-query-result.txt
```

Recommended screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\api-traffic-spike-alert.png
```

---

## 16. False Positive Considerations

This alert may fire during:

* Curl loop testing
* Burp Suite testing
* OWASP ZAP scanning
* Manual API validation
* Dashboard demo activity
* Rate limit testing

For this reason, SOC analysts should confirm whether the traffic spike was expected lab activity.

---

## 17. Limitations

This alert detects request volume only.

Limitations:

* It does not classify attack payloads.
* It does not identify attacker intent.
* It may fire during normal testing.
* It depends on Prometheus scraping Kong metrics.
* The threshold is tuned for a local Docker lab, not production traffic.

---

## 18. Production Improvements

For production maturity, this alert could be improved with:

* Service-specific baselines
* Per-route request-rate thresholds
* Client IP grouping
* HTTP status code grouping
* Dynamic anomaly thresholds
* Separate warning and critical thresholds
* Correlation with blocked attack logs
* Correlation with rate-limit events
* SIEM forwarding

---

## 19. Honest Project Status

This alert rule is based on the exported Grafana alert configuration from the project's alert-rule export.

The exported rule name is:

```text
HIGH - API Traffic Spike
```

The exported PromQL query is:

```promql
rate(kong_nginx_requests_total[1m])
```

The exported threshold is:

```text
A > 0.1
```

This rule is documented as part of the API Security Observatory Grafana alerting workflow.

