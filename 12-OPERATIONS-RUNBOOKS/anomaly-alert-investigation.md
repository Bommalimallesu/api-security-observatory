# Anomaly Alert Investigation Runbook

## Project

API Security Observatory

## Purpose

This runbook explains how to investigate anomaly alerts in the API Security Observatory local Docker lab.

The main anomaly scenario is an unusual API traffic spike detected through Grafana, Prometheus, and the 3-sigma anomaly detection concept.

This is a local lab runbook for portfolio and learning purposes. It is not a production SOC procedure.

---

## Scope

This runbook applies to alerts such as:

* API traffic spike
* Unusual request volume
* Kong Gateway request surge
* 3-sigma anomaly detection panel alert
* Repeated blocked attack events
* Sudden increase in HTTP requests

---

## Main Data Sources

| Source         | Purpose                                       |
| -------------- | --------------------------------------------- |
| Prometheus     | Stores Kong metrics                           |
| Grafana        | Visualizes metrics and alert rules            |
| Loki           | Stores container logs                         |
| Kong Gateway   | Produces API gateway traffic and blocker logs |
| Evidence Vault | Stores validation proof                       |

---

## Important Metric

The main verified Kong metric used in this project is:

```text
kong_nginx_requests_total
```

This metric proves that Kong is exposing request metrics.

Evidence file:

```text
10-EVIDENCE-VAULT\grafana\kong-prometheus-metric-proof.txt
```

---

## Step 1 - Confirm Docker Stack Health

Run:

```cmd
cd /d D:\api-security-observatory-

docker compose ps
```

Expected services:

```text
observatory-api
observatory-kong
observatory-grafana
observatory-loki
observatory-prometheus
observatory-promtail
```

Kong should show:

```text
Up ... healthy
```

If the stack is down, start it:

```cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
```

---

## Step 2 - Confirm API Health

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected:

```json
{"status":"healthy"}
```

If the API is not healthy, investigate service availability before investigating anomaly behavior.

---

## Step 3 - Confirm Prometheus Metric Is Available

Run:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

Expected output should include:

```text
kong_nginx_requests_total
```

If this metric does not appear, check Kong and Prometheus.

```cmd
docker logs observatory-kong --tail 100
docker logs observatory-prometheus --tail 100
```

---

## Step 4 - Open Grafana Dashboard

Open:

```text
http://localhost:3000
```

Go to the dashboard:

```text
API Security Observatory - Alert Center
```

Review:

* API traffic graph
* Blocked attack feed
* Alert rule status
* 3-sigma anomaly panel
* Time range

Recommended time range:

```text
Last 15 minutes
Last 1 hour
Last 24 hours
```

---

## Step 5 - Understand the 3-Sigma Concept

A 3-sigma anomaly means current behavior is significantly higher than normal baseline behavior.

Simple interpretation:

```text
Current request volume > average request volume + 3 x standard deviation
```

Meaning:

```text
The API traffic is much higher than normal.
```

In this local lab, this is used as a demonstration of statistical anomaly detection, not a production-grade anomaly system.

---

## Step 6 - Generate Test Traffic Safely

To create traffic in the local lab, run:

```cmd
for /L %i in (1,1,30) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Or use the automation script:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

Expected result:

* Some requests return healthy
* Later requests may return rate-limit exceeded
* Grafana traffic panels should show increased request activity

---

## Step 7 - Check for Rate Limiting

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

Look for:

```text
API rate limit exceeded
```

If rate limiting appears, classify the event as:

```text
High request volume with rate limiting triggered
```

---

## Step 8 - Check for Blocked Attack Events

Run:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

Look for:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

If traffic spike and blocker logs occur together, classify as:

```text
Suspicious API activity with blocked attack-style payloads
```

---

## Step 9 - Check Grafana Alert Rule Export

Alert rule export evidence is stored here:

```text
10-EVIDENCE-VAULT\grafana\grafana-alert-rules.json
```

The real exported alert rules include:

```text
CRITICAL - Active Attack Campaign
HIGH - API Traffic Spike
CRITICAL - Kong Gateway Down
API Traffic 3-Sigma Anomaly Detected
```

Honest note:

The exported JSON proves alert rules were configured/exported. It does not prove email delivery unless a real Grafana email alert was received.

---

## Step 10 - Triage Questions

Ask these questions during investigation:

| Question                         | Why It Matters                  |
| -------------------------------- | ------------------------------- |
| Is Kong healthy?                 | Confirms gateway availability   |
| Is the API healthy?              | Confirms backend availability   |
| Is Prometheus receiving metrics? | Confirms monitoring pipeline    |
| Did traffic increase suddenly?   | Confirms anomaly condition      |
| Are BLOCKER logs present?        | Confirms attack-style requests  |
| Did rate limiting trigger?       | Confirms abuse-control behavior |
| Is Grafana showing the event?    | Confirms visibility             |
| Is evidence saved?               | Supports reporting              |

---

## Step 11 - Severity Classification

| Condition                              | Severity |
| -------------------------------------- | -------- |
| Small traffic increase only            | Low      |
| Traffic spike with rate limit exceeded | Medium   |
| Traffic spike with blocked payloads    | High     |
| Kong Gateway down                      | Critical |
| API unavailable                        | Critical |
| Prometheus metrics missing             | Medium   |
| Grafana dashboard not updating         | Medium   |

For this local project, severity reflects lab validation priority, not real enterprise impact.

---

## Step 12 - Evidence Collection

Save metric proof:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total > 10-EVIDENCE-VAULT\grafana\kong-prometheus-metric-proof.txt
```

Save Kong blocker logs:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER > 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

Save Docker status:

```cmd
docker compose ps > 10-EVIDENCE-VAULT\docker\docker-compose-ps.txt
```

Recommended screenshots:

```text
10-EVIDENCE-VAULT\grafana\dashboard-overview.png
10-EVIDENCE-VAULT\grafana\three-sigma-anomaly-panel.png
10-EVIDENCE-VAULT\grafana\blocked-attack-feed.png
```

---

## Step 13 - Analyst Decision

If anomaly alert fired and traffic increased:

```text
Decision: Anomaly condition observed.
```

If anomaly alert fired and blocker logs exist:

```text
Decision: Suspicious traffic spike with blocked attack payloads.
```

If traffic increased but no malicious payloads were found:

```text
Decision: Possible load spike or rate-limit validation activity.
```

If alert did not fire but traffic increased:

```text
Decision: Review Grafana alert rule threshold and query.
```

If Prometheus metric is missing:

```text
Decision: Investigate Kong metrics exposure or Prometheus scrape configuration.
```

---

## Step 14 - Closure Criteria

Close the anomaly investigation when:

* Kong is healthy
* API is healthy
* Prometheus metric is available
* Grafana dashboard is reviewed
* Alert rule status is checked
* Logs are reviewed
* Evidence is saved
* Findings are documented honestly

---

## Honest Limitation

The 3-sigma anomaly panel in this project demonstrates statistical anomaly detection concepts in a local Docker lab.

It should be described as:

```text
Configured local 3-sigma anomaly detection demonstration
```

Do not describe it as:

```text
Production-grade anomaly detection platform
```

This runbook is suitable for a cybersecurity portfolio project and interview explanation.

