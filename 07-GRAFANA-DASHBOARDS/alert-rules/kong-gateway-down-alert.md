# Kong Gateway Down Alert

## 1. Alert Rule Name

```text
CRITICAL - Kong Gateway Down
```

---

## 2. Purpose

This alert detects when Kong Gateway is no longer reporting as healthy through Prometheus metrics.

Kong is the front gateway for the API Security Observatory. If Kong becomes unavailable, API routing, authentication enforcement, rate limiting, active blocking, and metric generation may be affected.

---

## 3. Detection Source

| Field               | Value                           |
| ------------------- | ------------------------------- |
| Platform            | Grafana Alerting                |
| Metric Source       | Prometheus                      |
| Service             | Kong API Gateway                |
| Prometheus Job      | `kong`                          |
| Detection Type      | Gateway availability monitoring |
| Severity            | Critical                        |
| Evaluation Interval | 1 minute                        |
| Alert Folder        | API Security Observatory        |

---

## 4. PromQL Query

```promql
up{job="kong"}
```

---

## 5. Alert Condition

```text
Trigger alert when Kong health metric is less than 1.
```

Threshold:

```text
A < 1
```

Evaluation duration:

```text
for 1m
```

---

## 6. Why This Alert Matters

Kong Gateway is a critical control point in this project.

If Kong is down, the following functions may be unavailable:

* API gateway routing
* API key authentication
* Rate limiting
* Active blocking controls
* Kong metrics exposure
* Gateway-level visibility
* Security event generation

This alert helps identify gateway failure quickly.

---

## 7. Grafana Labels

```json
{
  "service": "kong",
  "severity": "critical",
  "team": "soc"
}
```

---

## 8. Grafana Annotation Summary

```text
CRITICAL: Kong Gateway is unavailable.
```

---

## 9. Grafana Annotation Description

```text
Grafana detected that Kong Gateway is no longer reporting healthy status metrics. API traffic may not be processed correctly and defensive controls may be unavailable. Immediate investigation by the SOC and platform teams is required.
```

---

## 10. Notification Receiver

```text
SOC Test Notification
```

---

## 11. Expected Alert Behavior

When Prometheus reports Kong as unavailable, Grafana should move this alert into a firing state.

The expected healthy value is:

```text
up{job="kong"} = 1
```

The alert condition is triggered when:

```text
up{job="kong"} < 1
```

---

## 12. Test Method

To test this alert in a local lab, stop the Kong container temporarily:

```cmd
cd /d D:\api-security-observatory-

docker stop observatory-kong
```

Then check Grafana:

```text
Grafana -> Alerting -> Alert rules -> CRITICAL - Kong Gateway Down
```

After testing, start Kong again:

```cmd
docker start observatory-kong
```

Or restart the stack:

```cmd
docker compose up -d
```

---

## 13. Expected Test Result

When Kong is stopped, Prometheus should report Kong as unavailable.

Expected Grafana behavior:

```text
The alert should fire after Kong remains unavailable for the configured evaluation period.
```

After Kong is started again:

```text
The alert should recover after Prometheus detects Kong as healthy again.
```

---

## 14. SOC Investigation Steps

When this alert fires:

1. Open Grafana Alerting.
2. Confirm the Kong Gateway Down alert is firing.
3. Check Docker container status.
4. Check Kong logs.
5. Confirm whether Kong is restarting, unhealthy, or stopped.
6. Check Prometheus target status.
7. Validate API access through Kong.
8. Restore Kong service.
9. Capture evidence and document the incident.

---

## 15. Useful Commands

Check container status:

```cmd
docker compose ps
```

Check Kong logs:

```cmd
docker logs observatory-kong --tail 50
```

Check Kong health through API route:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Check Prometheus metric:

```cmd
curl http://localhost:9090
```

---

## 16. Evidence to Capture

Recommended evidence files:

```text
10-EVIDENCE-VAULT\grafana\kong-gateway-down-alert.png
10-EVIDENCE-VAULT\docker\kong-container-status.txt
10-EVIDENCE-VAULT\grafana\prometheus-kong-up-metric.txt
```

Recommended screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\kong-gateway-down-alert.png
```

---

## 17. False Positive Considerations

This alert may fire during:

* Manual Kong restart
* Docker Compose restart
* Planned stack shutdown
* Prometheus scrape delay
* Local laptop sleep or resource pause
* Docker Desktop restart

SOC analysts should confirm whether the outage was planned or unexpected.

---

## 18. Limitations

This alert confirms Kong availability through Prometheus, but it does not fully validate all gateway functions.

Limitations:

* It does not confirm every route is working.
* It does not confirm all plugins are active.
* It depends on Prometheus scraping.
* It may fire during controlled maintenance.
* It does not automatically restart Kong.

---

## 19. Production Improvements

For production maturity, this alert could be improved with:

* Multi-instance Kong availability checks
* Route-level synthetic monitoring
* Plugin health validation
* Automatic restart or remediation workflow
* Pager escalation
* Service-level objective tracking
* Kubernetes readiness/liveness probes
* External uptime monitoring

---

## 20. Honest Project Status

This alert rule is based on the exported Grafana alert configuration from the project's alert-rule export.

The exported rule name is:

```text
CRITICAL - Kong Gateway Down
```

The exported PromQL query is:

```promql
up{job="kong"}
```

The exported threshold is:

```text
A < 1
```

This rule is documented as part of the API Security Observatory Grafana alerting workflow.

