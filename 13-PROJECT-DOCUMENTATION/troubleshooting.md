# Troubleshooting Guide

## Project

API Security Observatory

## Purpose

This guide documents common issues found while building and running the API Security Observatory local Docker lab.

It provides clear commands to diagnose and fix common problems related to Docker, Kong Gateway, API routing, authentication, blocking, Grafana, Loki, Prometheus, Burp Suite, OWASP ZAP, and evidence generation.

This guide is for a local lab environment, not production troubleshooting.

---

## 1. Docker Stack Not Starting

### Symptom

Containers are not running or `docker compose ps` shows missing services.

### Check

```cmd
cd /d D:\api-security-observatory-

docker compose ps
```

### Fix

Start the stack:

```cmd
docker compose up -d
```

Or use:

```cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
```

### Verify

```cmd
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

---

## 2. Kong Gateway Not Healthy

### Symptom

`observatory-kong` is not healthy or API requests fail.

### Check

```cmd
docker compose ps
docker logs observatory-kong --tail 100
```

### Fix

Restart the stack:

```cmd
docker compose down
docker compose up -d
```

Or:

```cmd
11-AUTOMATION-SCRIPTS\stop-stack.cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
```

### Verify

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected:

```json
{"status":"healthy"}
```

---

## 3. API Health Check Returns "No API Key Found"

### Symptom

Running this:

```cmd
curl http://localhost:8000/health
```

returns:

```json
{
  "message":"No API key found in request"
}
```

### Meaning

This is correct behavior.

The endpoint is protected by Kong API key authentication.

### Correct Command

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected:

```json
{"status":"healthy"}
```

---

## 4. "No Route Matched" Error

### Symptom

Kong returns route errors such as:

```text
no Route matched
```

### Cause

The request path may not match the Kong route, or Kong config may not be loaded correctly.

### Check Kong Config

```cmd
curl http://localhost:8001/config
```

### Check Docker Status

```cmd
docker compose ps
```

### Fix

Restart Kong through Docker Compose:

```cmd
docker compose restart kong
```

If needed:

```cmd
docker compose down
docker compose up -d
```

### Verify

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

---

## 5. Active Blocking Not Working

### Symptom

Payloads such as `UNION`, `../../etc/passwd`, or `<script>alert(1)</script>` are not blocked.

### Test

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

### Check Logs

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

Expected:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

### Fix

Restart Kong:

```cmd
docker compose restart kong
```

If config was changed, restart the stack:

```cmd
docker compose down
docker compose up -d
```

---

## 6. Kong Blocker Logs Not Showing

### Symptom

This command shows no output:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

### Cause

No new blocked payloads may have been generated recently, or the log tail is too small.

### Fix

Generate fresh blocked events:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Then check logs:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

### Save Evidence

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER > 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

---

## 7. Rate Limit Blocks Later Tests

### Symptom

Risk-score or OWASP validation requests return:

```json
{
  "message":"API rate limit exceeded"
}
```

### Meaning

Rate limiting is working, but it may interfere with later tests.

### Fix Options

Wait for the rate-limit window to reset, or restart the stack:

```cmd
docker compose restart kong
```

Then test again:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected known lab result:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

---

## 8. Risk Score Endpoint Not Showing API8

### Symptom

The risk-score endpoint does not show the expected result.

### Correct Command

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected known lab result:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

### If Rate Limited

Restart Kong or wait:

```cmd
docker compose restart kong
```

Then re-run the test.

---

## 9. Prometheus Metric Not Showing

### Symptom

This command returns nothing:

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total
```

### Check Kong

```cmd
docker compose ps
docker logs observatory-kong --tail 100
```

### Verify Metrics Endpoint

Open:

```text
http://localhost:8001/metrics
```

Search for:

```text
kong_nginx_requests_total
```

### Save Metric Proof

```cmd
curl http://localhost:8001/metrics | findstr kong_nginx_requests_total > 10-EVIDENCE-VAULT\grafana\kong-prometheus-metric-proof.txt
```

---

## 10. Grafana Dashboard Not Showing Logs

### Symptom

Grafana dashboard opens but blocked attack logs are missing.

### Check Loki

```cmd
curl http://localhost:3100/ready
```

Expected:

```text
ready
```

### Check Promtail

```cmd
docker logs observatory-promtail --tail 100
```

### Check Grafana Explore

Open:

```text
http://localhost:3000
```

Go to:

```text
Explore -> Loki
```

Search:

```text
BLOCKER
```

### Fix

Generate fresh blocked events:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Then refresh Grafana with time range:

```text
Last 15 minutes
```

---

## 11. Grafana Alert Rules Exist but Email Not Received

### Symptom

Alert rules are configured/exported, but no email alert was received.

### Honest Meaning

The alert rule export proves alert configuration only.

It does not prove email delivery.

### Evidence File

```text
10-EVIDENCE-VAULT\grafana\grafana-alert-rules.json
```

### Honest Documentation

Use this wording:

```text
Grafana alert rules were configured and exported. Email delivery should only be marked verified if a real Grafana alert email was received.
```

---

## 12. OWASP ZAP Manual Request Header Error

### Symptom

ZAP shows:

```text
Unable to set the data to the message.
Failed to parse the header, is it well-formed?
```

### Cause

Only a URL was pasted into the manual request editor instead of a full HTTP request.

### Correct ZAP Request

```http
GET /health HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key
Connection: close

```

Important:

There must be one blank line after `Connection: close`.

---

## 13. OWASP ZAP Shows Server Header Alert

### Symptom

ZAP shows:

```text
Server Leaks Version Information via "Server" HTTP Response Header Field
```

### Meaning

This is an information disclosure / hardening finding.

It is not a critical exploit.

### Correct Documentation

Use this wording:

```text
OWASP ZAP identified server/version header disclosure as a low-severity hardening finding.
```

---

## 14. Burp Request Not Working

### Symptom

Burp Repeater request fails or returns missing API key.

### Correct Request

```http
GET /health HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key
Connection: close

```

Expected:

```json
{"status":"healthy"}
```

For blocked test:

```http
GET /api/echo?q=UNION HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key
Connection: close

```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## 15. Compliance Report Not Generating

### Symptom

Report files are missing:

```text
security-report.txt
security-report.csv
```

### Correct Command

```cmd
cd /d D:\api-security-observatory-

11-AUTOMATION-SCRIPTS\generate-compliance-report.cmd
```

### Expected Files

```text
09-COMPLIANCE-REPORTING\\security-report.txt
09-COMPLIANCE-REPORTING\\security-report.csv
```

### Check

```cmd
dir reports
```

---

## 16. OWASP API Top 10 Script Looks Messy

### Symptom

Script prints curl progress or too many Kong internal logs.

### Fix

Use `curl -s` for silent requests and use this for Kong blocker logs:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

### Honest Note

The script should clearly separate:

```text
Verified controls
Simulated / documented controls
Honest limitation
```

---

## 17. Evidence File Is Empty

### Symptom

A `.txt` evidence file exists but has no content.

### Fix

Regenerate evidence.

Example for blocker logs:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER > 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

Check:

```cmd
type 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

---

## 18. Screenshot Evidence Missing

### Symptom

Expected screenshot files are missing.

### Honest Fix

Do not create fake screenshots.

Capture real screenshots using:

```text
Win + Shift + S
```

Save them in the correct folder:

```text
10-EVIDENCE-VAULT\burp\
10-EVIDENCE-VAULT\zap\
10-EVIDENCE-VAULT\grafana\
```

---

## 19. Useful Reset Commands

Restart full stack:

```cmd
docker compose down
docker compose up -d
```

Restart only Kong:

```cmd
docker compose restart kong
```

Rebuild API:

```cmd
11-AUTOMATION-SCRIPTS\rebuild-api.cmd
```

Check logs:

```cmd
docker logs observatory-kong --tail 100
docker logs observatory-api --tail 100
```

Check full tree:

```cmd
tree /F
```

---

## Honest Limitation

Most issues in this project are local lab configuration issues.

This troubleshooting guide is intended for learning, project demonstration, and interview explanation.

It is not a production operations manual.

