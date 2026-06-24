# Grafana Email Alerting Setup

## 1. Purpose

This document explains how email alerting is planned for the **API Security Observatory** Grafana alerting workflow.

Email alerting allows Grafana to send security notifications when alert rules detect important API security events such as blocked attacks, high-risk API requests, request spikes, or anomaly conditions.

---

## 2. Honest Project Status

This file documents the email alerting setup process.

Use this status until email delivery is actually tested:

```text
Email alerting configuration is documented. Email delivery is not marked as verified until a successful Grafana test alert is received and evidence is captured.
```

Only use this status after a real test email is delivered:

```text
Email alerting was tested successfully and a Grafana test alert email was received.
```

Do not claim email alerting is verified without proof.

---

## 3. Email Alerting Objective

The email alerting workflow is designed to notify the analyst when Grafana detects:

* Kong blocked attack events
* API risk score events
* API traffic spikes
* Rate limit behavior
* 3-Sigma anomaly conditions

---

## 4. Alerting Flow

```text
Kong / Flask API Telemetry
        |
        v
Loki / Prometheus
        |
        v
Grafana Alert Rule
        |
        v
Notification Policy
        |
        v
Email Contact Point
        |
        v
Analyst Mailbox
```

---

## 5. Files Related to Email Alerting

Relevant repository files:

```text
07-GRAFANA-DASHBOARDS\alerting-guide.md
07-GRAFANA-DASHBOARDS\notification-policy.md
07-GRAFANA-DASHBOARDS\email-alerting-setup.md
07-GRAFANA-DASHBOARDS\notification-channels\email-notification-channel.md
07-GRAFANA-DASHBOARDS\notification-channels\contact-point-configuration.md
```

Alert rule files:

```text
07-GRAFANA-DASHBOARDS\alert-rules\blocked-attack-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\api-risk-score-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\rate-limit-spike-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\three-sigma-anomaly-alert.md
```

---

## 6. Grafana SMTP Requirement

Grafana email alerting requires SMTP configuration.

SMTP settings are usually configured in one of these ways:

```text
grafana.ini
environment variables in docker-compose.yml
Grafana Cloud or managed Grafana settings
```

For this local Docker project, the most practical method is environment variables inside the Grafana service section of `docker-compose.yml`.

---

## 7. Example SMTP Environment Variables

Example environment variable format:

```yaml
environment:
  - GF_SMTP_ENABLED=true
  - GF_SMTP_HOST=smtp.example.com:587
  - GF_SMTP_USER=your-email@example.com
  - GF_SMTP_PASSWORD=your-app-password
  - GF_SMTP_FROM_ADDRESS=your-email@example.com
  - GF_SMTP_FROM_NAME=API Security Observatory
  - GF_SMTP_SKIP_VERIFY=false
```

Important:

```text
Do not commit real SMTP passwords, app passwords, or email secrets to GitHub.
```

Use `.env` locally and `.env.example` in the repository.

---

## 8. Safe `.env.example` Values

Recommended `.env.example` placeholders:

```env
GF_SMTP_ENABLED=true
GF_SMTP_HOST=smtp.example.com:587
GF_SMTP_USER=your-email@example.com
GF_SMTP_PASSWORD=replace-with-app-password
GF_SMTP_FROM_ADDRESS=your-email@example.com
GF_SMTP_FROM_NAME=API Security Observatory
```

The real `.env` file should remain local and should not be pushed to GitHub.

---

## 9. GitHub Safety Rule

The repository should include:

```text
.env.example
```

The repository should not include:

```text
.env
real SMTP password
real app password
personal mailbox secret
production email credentials
```

Recommended `.gitignore` entry:

```gitignore
.env
*.env
```

---

## 10. Grafana Contact Point Setup

Inside Grafana:

```text
Alerting -> Contact points -> New contact point
```

Recommended contact point name:

```text
api-security-email-contact
```

Contact point type:

```text
Email
```

Email address:

```text
Use your own mailbox for local testing.
```

Do not publish your personal email in screenshots unless you blur it.

---

## 11. Grafana Notification Policy Setup

Inside Grafana:

```text
Alerting -> Notification policies
```

Recommended policy name:

```text
API Security Observatory Alerts
```

Recommended routing:

| Alert Type             | Contact Point       |
| ---------------------- | ------------------- |
| Blocked Attack Alert   | Email contact point |
| API Risk Score Alert   | Email contact point |
| Rate Limit Spike Alert | Email contact point |
| 3-Sigma Anomaly Alert  | Email contact point |

---

## 12. Email Test Alert

After configuring the contact point, send a Grafana test alert.

Expected result:

```text
A test email is received in the configured mailbox.
```

Evidence to capture:

```text
07-GRAFANA-DASHBOARDS\screenshots\email-alert-test-result.png
```

Also create a text proof file if needed:

```text
10-EVIDENCE-VAULT\grafana\email-alert-test-proof.txt
```

---

## 13. Alert Rule Testing

After the contact point works, test each alert rule.

### Blocked Attack Alert Test

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION"
```

Expected API response:

```json
{"message":"Request blocked by API Security Observatory"}
```

Expected alert behavior:

```text
Grafana detects a Kong blocked attack log and routes the alert to the email contact point.
```

### API Risk Score Alert Test

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

Expected API result:

```text
risk_score: 35
risk_level: MEDIUM
API8: Security Misconfiguration
```

Expected alert behavior:

```text
Grafana detects a medium-risk API risk event and routes the alert to the email contact point.
```

### Traffic Spike Test

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Expected behavior:

```text
Kong request volume increases and rate limiting may trigger.
```

---

## 14. Evidence Checklist

Before claiming email alerting is verified, capture:

| Evidence                         | Required    |
| -------------------------------- | ----------- |
| Contact point screenshot         | Yes         |
| Notification policy screenshot   | Yes         |
| Test email received screenshot   | Yes         |
| Alert rule screenshot            | Recommended |
| Trigger command output           | Recommended |
| Grafana alert history screenshot | Recommended |

Recommended files:

```text
07-GRAFANA-DASHBOARDS\screenshots\notification-policy.png
07-GRAFANA-DASHBOARDS\screenshots\email-alert-test-result.png
07-GRAFANA-DASHBOARDS\screenshots\alert-rules-overview.png
```

---

## 15. Troubleshooting

### Issue: Email not received

Possible causes:

* SMTP host is wrong
* SMTP port is blocked
* Password or app password is wrong
* Email provider blocks basic login
* Grafana container was not restarted after SMTP changes
* Notification policy is not connected to the contact point

Check Grafana container logs:

```cmd
docker logs observatory-grafana --tail 50
```

Restart Grafana:

```cmd
docker compose restart grafana
```

---

### Issue: SMTP password exposed

Fix immediately:

```text
1. Remove the secret from files.
2. Rotate the SMTP/app password.
3. Add .env to .gitignore.
4. Commit only .env.example.
```

Never push real SMTP secrets to GitHub.

---

### Issue: Alert rule exists but no email is sent

Check:

```text
Contact point exists
Notification policy routes to the contact point
Alert rule is firing
Alert rule labels match notification policy
Grafana SMTP is configured
Grafana was restarted after SMTP configuration
```

---

## 16. Honest Limitations

The current local project does not automatically prove email alerting unless delivery is tested.

Known limitations:

* SMTP setup depends on email provider.
* App passwords may be required.
* Local firewall or network policy may block SMTP.
* Email screenshots must avoid exposing personal information.
* Grafana alert rules must be configured and tested separately.
* This is not enterprise on-call alerting.

---

## 17. Production Improvements

For production maturity, alerting should include:

* Dedicated alert mailbox
* Secret management using a vault
* Alert routing by severity
* Slack, Teams, PagerDuty, or SIEM integration
* Alert grouping and deduplication
* On-call escalation
* Recovery notifications
* Alert evidence retention
* Alert rule export and version control

---

## 18. Professional Summary

Email alerting is part of the planned Grafana notification workflow for the API Security Observatory.

The professional and honest repository statement is:

```text
Grafana email alerting is documented and prepared for configuration. It should be marked verified only after a successful test alert email is received and evidence is captured.
```

This keeps the project accurate, secure, and credible for GitHub review.

