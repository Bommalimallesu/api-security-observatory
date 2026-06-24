# Blocked Attack Alert

## 1. Purpose

This document explains the Grafana alert rule design for detecting **blocked attack events** in the API Security Observatory project.

This alert is based on Kong Gateway logs. It detects when the active blocking policy blocks a suspicious API request before it reaches the Flask backend API.

---

## 2. Honest Project Status

Use this status unless you have already created the Grafana alert rule and captured evidence:

```text
Blocked attack detection query is verified in Loki. Grafana alert rule is documented and should be marked verified only after the rule is created, fired, and evidence is captured.
```

Do not claim the alert is fully operational unless you have a screenshot or exported alert rule proving it.

---

## 3. Alert Objective

The alert is designed to notify an analyst when Kong blocks a high-confidence malicious payload.

Examples of blocked payloads include:

```text
UNION
<script>
javascript:
../../
cat /etc/passwd
curl
wget
```

These payloads are blocked at the gateway layer before reaching the Flask API.

---

## 4. Data Source

```text
Loki
```

The alert reads Kong Gateway logs collected by Promtail and stored in Loki.

---

## 5. Log Source

Expected log source:

```text
observatory-kong
```

Expected stream:

```text
stderr
```

---

## 6. Detection Query

Use this LogQL query:

```logql
{service_name="observatory-kong", stream="stderr"} |= "[BLOCKER]"
```

This query searches for Kong active blocking log entries containing:

```text
[BLOCKER]
```

---

## 7. Expected Matching Logs

Example logs:

```text
[BLOCKER] UNION detected
[BLOCKER] XSS script tag detected
[BLOCKER] Path traversal detected
[BLOCKER] Linux passwd file access detected
[BLOCKER] External download attempt detected
```

---

## 8. Recommended Alert Name

```text
Kong Blocked Attack Detected
```

---

## 9. Recommended Severity

```text
Medium
```

Reason:

A blocked payload means the gateway successfully stopped a suspicious request. It is important enough for review, but it may not mean the backend was compromised.

---

## 10. Suggested Alert Condition

Recommended condition:

```text
Trigger when one or more blocked attack log entries are detected within a short time window.
```

Suggested local lab evaluation window:

```text
1 minute
```

Suggested threshold:

```text
Count greater than 0
```

---

## 11. Recommended Labels

```text
severity=medium
project=api-security-observatory
source=kong
alert_type=blocked_attack
environment=local-lab
```

---

## 12. Recommended Annotations

```text
summary: Kong Gateway blocked a suspicious API request
description: The active blocking policy detected a malicious payload and returned a 403 response before the request reached the Flask API.
runbook: 12-OPERATIONS-RUNBOOKS\blocked-attack-investigation.md
dashboard: API Security Observatory - Alert Center
```

---

## 13. Test Command

Run this command to generate a blocked attack event:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected API response:

```json
{
  "message": "Request blocked by API Security Observatory"
}
```

Expected HTTP status:

```text
403 Forbidden
```

---

## 14. Verification Steps

Use these steps to verify the alert logic:

1. Run the test command.
2. Open Grafana.
3. Go to Explore.
4. Select Loki.
5. Run the blocked attack query.
6. Confirm that a `[BLOCKER]` log appears.
7. Create or open the Grafana alert rule.
8. Confirm that the alert condition fires.
9. Capture screenshot evidence.

---

## 15. Evidence to Capture

Recommended screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\alert-rules-overview.png
```

Recommended proof file:

```text
10-EVIDENCE-VAULT\grafana\blocked-attack-alert-proof.txt
```

Recommended evidence should include:

* Test command
* API response
* Loki query result
* Grafana alert rule screenshot
* Alert firing status screenshot
* Timestamp

---

## 16. Expected Analyst Action

When this alert fires, the analyst should:

* Review the blocked payload.
* Confirm the source IP if available.
* Check whether similar payloads repeated.
* Check if other API risk events occurred near the same time.
* Review Kong logs in Grafana.
* Preserve evidence if this is part of project validation.

---

## 17. Honest Limitations

This alert detects project-specific Kong blocker logs.

Known limitations:

* It depends on `[BLOCKER]` being written by the Kong policy.
* It does not detect attacks that do not match the active blocking patterns.
* It does not identify attacker identity by itself.
* It does not prove backend compromise.
* It is not a full WAF replacement.
* Alert delivery is not verified unless Grafana notification evidence is captured.

---

## 18. Production Improvements

For production maturity, this alert could be improved with:

* Source IP enrichment
* Per-route labels
* Per-payload classification
* Alert grouping by payload type
* SIEM forwarding
* Automated incident ticket creation
* Severity escalation for repeated attacks
* Correlation with API risk score events
* Correlation with HTTP status codes and rate limits

---

## 19. Professional Summary

The Blocked Attack Alert provides visibility when Kong Gateway blocks a suspicious API request at the gateway layer.

The alert demonstrates:

* Gateway-level detection
* Active blocking visibility
* Loki-based security alerting
* Grafana alert rule design
* Evidence-driven validation

The honest project position is that the detection query is verified, while full alert delivery should only be claimed after Grafana alert evidence is captured.

