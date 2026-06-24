# Incident Triage Runbook

## Project

API Security Observatory

## Purpose

This runbook explains how to triage a suspected API security incident in the API Security Observatory local Docker lab.

It provides a repeatable process for checking alerts, logs, API responses, blocked payloads, and evidence.

---

## Scope

This runbook applies to local lab incidents involving:

* Blocked malicious API requests
* Missing API key attempts
* Rate limit spikes
* Suspicious risk-score events
* Grafana alert rule triggers
* OWASP ZAP or Burp validation findings

This runbook does not represent a production incident response process.

---

## Incident Severity Levels

| Severity | Meaning                                                | Example                               |
| -------- | ------------------------------------------------------ | ------------------------------------- |
| Low      | Hardening issue or informational finding               | Server header disclosure              |
| Medium   | Security control triggered but no confirmed compromise | Missing API key / rate limit exceeded |
| High     | Attack-style payload blocked                           | UNION, XSS, path traversal            |
| Critical | Service unavailable or repeated attack campaign        | Kong down / high attack volume        |

---

## Step 1 - Confirm Stack Health

Run:

```cmd
cd /d D:\api-security-observatory-

docker compose ps
```

Expected running services:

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

If containers are down, start the stack:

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

If this fails, check API and Kong logs:

```cmd
docker logs observatory-api --tail 100
docker logs observatory-kong --tail 100
```

---

## Step 3 - Identify the Alert Type

Check the source of the incident.

Possible sources:

| Source            | Where to Check                 |
| ----------------- | ------------------------------ |
| Grafana alert     | `http://localhost:3000`        |
| Kong blocker log  | `docker logs observatory-kong` |
| API response      | curl / Burp / ZAP              |
| Prometheus metric | `http://localhost:9090`        |
| Loki logs         | Grafana Explore                |
| Evidence vault    | `10-EVIDENCE-VAULT\`           |

---

## Step 4 - Check Kong Blocker Logs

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

If blocker logs exist, classify the event as a blocked attack-style request.

---

## Step 5 - Check Active Blocking Response

Test the suspicious payload safely in the local lab.

SQL injection-style validation:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Path traversal validation:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

XSS-style validation:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected response:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## Step 6 - Check Authentication Behavior

Run request without API key:

```cmd
curl http://localhost:8000/health
```

Expected:

```json
{
  "message":"No API key found in request"
}
```

If the request succeeds without an API key, treat it as an authentication control failure.

---

## Step 7 - Check Rate Limiting

Run:

```cmd
11-AUTOMATION-SCRIPTS\run-rate-limit-test.cmd
```

Expected output should eventually include:

```text
API rate limit exceeded
```

If rate limiting does not trigger during repeated requests, review Kong rate-limiting configuration.

---

## Step 8 - Check Risk Score Endpoint

Run:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected known lab result:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

If rate limiting is active, wait before testing again or restart the stack.

---

## Step 9 - Check Grafana

Open:

```text
http://localhost:3000
```

Review:

```text
API Security Observatory - Alert Center
```

Check:

* Blocked attack feed
* API traffic spike panel
* Alert rule status
* Three-sigma anomaly panel
* Loki log panels

---

## Step 10 - Collect Evidence

Store evidence in:

```text
10-EVIDENCE-VAULT\
```

Recommended evidence locations:

```text
10-EVIDENCE-VAULT\docker\
10-EVIDENCE-VAULT\api\
10-EVIDENCE-VAULT\active-blocking\
10-EVIDENCE-VAULT\grafana\
```

Useful commands:

```cmd
docker compose ps > 10-EVIDENCE-VAULT\docker\docker-compose-ps.txt
docker logs observatory-kong --tail 500 > 10-EVIDENCE-VAULT\docker\kong-last-100-logs.txt
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER > 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

---

## Step 11 - Triage Decision

| Finding                    | Triage Decision                         |
| -------------------------- | --------------------------------------- |
| Payload blocked and logged | Control worked                          |
| Missing API key blocked    | Authentication control worked           |
| Rate limit exceeded        | Rate limiting worked                    |
| API unavailable            | Investigate service health              |
| Kong down                  | Critical lab service issue              |
| No logs in Loki/Grafana    | Investigate observability pipeline      |
| Alert rule missing         | Investigate Grafana alert configuration |

---

## Step 12 - Closure Criteria

An incident can be closed when:

* The API is healthy
* Kong is healthy
* Attack-style payloads are blocked
* Logs are visible
* Evidence is saved
* Findings are documented honestly

---

## Honest Note

This incident triage runbook is for local lab validation.

It does not prove that a real enterprise incident response process is implemented.

It is designed to show clear security investigation thinking for a cybersecurity portfolio project.

