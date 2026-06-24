# Blocked Attack Investigation Runbook

## Project

API Security Observatory

## Purpose

This runbook explains how to investigate blocked attack-style requests in the API Security Observatory local Docker lab.

The goal is to confirm whether Kong Gateway blocked the request, whether the event was logged, and whether evidence was collected correctly.

---

## Scope

This runbook applies to blocked payloads such as:

* SQL injection-style payloads
* XSS-style payloads
* Path traversal payloads
* Suspicious command-style input
* Payloads blocked by Kong pre-function logic

This is a local defensive lab process, not a real-world attacker investigation.

---

## Known Blocked Payloads

| Payload Type        | Example Payload             | Expected Result |
| ------------------- | --------------------------- | --------------- |
| SQL Injection-style | `UNION`                     | Request blocked |
| Path Traversal      | `../../etc/passwd`          | Request blocked |
| XSS-style           | `<script>alert(1)</script>` | Request blocked |

Expected blocked response:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## Step 1 - Confirm Docker Stack Is Running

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

If services are down, start the stack:

```cmd
11-AUTOMATION-SCRIPTS\start-stack.cmd
```

---

## Step 2 - Confirm API Health

Run:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

If this does not work, check Kong and API logs before continuing:

```cmd
docker logs observatory-kong --tail 100
docker logs observatory-api --tail 100
```

---

## Step 3 - Reproduce the Blocked Request Safely

Use only the local lab endpoint.

### SQL Injection-style payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

### Path Traversal payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

### XSS-style payload

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>"
```

Expected:

```json
{"message":"Request blocked by API Security Observatory"}
```

---

## Step 4 - Confirm Kong Blocker Logs

Run:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER
```

Expected logs:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

If no blocker logs appear, generate fresh blocked requests again and re-run the log command.

---

## Step 5 - Identify the Blocked Attack Type

Use the log message to classify the event.

| Log Message                                    | Classification                |
| ---------------------------------------------- | ----------------------------- |
| `[BLOCKER] UNION detected`                     | SQL injection-style payload   |
| `[BLOCKER] Path traversal detected`            | Path traversal attempt        |
| `[BLOCKER] XSS script tag detected`            | XSS-style payload             |
| `[BLOCKER] Linux passwd file access detected`  | Sensitive file access attempt |
| `[BLOCKER] External download attempt detected` | Command/download attempt      |

---

## Step 6 - Save Evidence

Save blocked response evidence:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION" > 10-EVIDENCE-VAULT\active-blocking\union-blocked.txt

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd" > 10-EVIDENCE-VAULT\active-blocking\path-traversal-blocked.txt

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>" > 10-EVIDENCE-VAULT\active-blocking\xss-blocked.txt
```

Save Kong blocker log evidence:

```cmd
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER > 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

Check evidence:

```cmd
type 10-EVIDENCE-VAULT\active-blocking\kong-blocker-logs.txt
```

---

## Step 7 - Check Grafana / Loki

Open Grafana:

```text
http://localhost:3000
```

Go to:

```text
API Security Observatory - Alert Center
```

Check for:

* Blocked attack feed
* Kong blocker log events
* Attack payload labels if configured
* Time range set to last 15 minutes or last 1 hour

If the event is not visible, check Grafana Explore with Loki.

Search for:

```text
BLOCKER
```

---

## Step 8 - Severity Assessment

| Condition                               | Severity             |
| --------------------------------------- | -------------------- |
| Single blocked test payload             | Low / lab validation |
| Repeated blocked payloads               | Medium               |
| Multiple payload types from same client | High                 |
| Blocked payloads plus API instability   | High                 |
| Kong or API unavailable                 | Critical             |

For this project, most events are expected lab validation events unless generated unexpectedly.

---

## Step 9 - Analyst Decision

If the payload was blocked and logged:

```text
Decision: Security control worked.
```

If the payload was allowed through:

```text
Decision: Active blocking failed. Review Kong pre-function policy.
```

If blocked response appears but no log appears:

```text
Decision: Blocking worked, but logging evidence is incomplete.
```

If log appears but Grafana does not show it:

```text
Decision: Logging exists, but observability pipeline requires review.
```

---

## Step 10 - Recommended Remediation

For a real environment, recommended actions would include:

* Review source IP and request pattern
* Confirm whether similar payloads occurred repeatedly
* Tune gateway blocking rules
* Add alert thresholds for repeated blocked payloads
* Preserve logs for evidence
* Review API endpoint exposure
* Improve dashboard visibility

For this local lab, remediation means confirming the control works and documenting the result honestly.

---

## Evidence Checklist

| Evidence Item              | Required    |
| -------------------------- | ----------- |
| Blocked response text file | Yes         |
| Kong blocker log file      | Yes         |
| Grafana screenshot         | Recommended |
| Burp or ZAP screenshot     | Recommended |
| OWASP validation output    | Recommended |

Expected evidence path:

```text
10-EVIDENCE-VAULT\active-blocking\
```

---

## Honest Limitation

This investigation runbook is for a local Docker-based lab.

It does not prove that a production SOC investigation process is implemented.

It demonstrates practical security triage thinking for blocked API attack-style payloads.

