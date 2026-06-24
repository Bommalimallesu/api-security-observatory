# Email Notification Channel

## 1. Purpose

This document explains the email notification channel design for the **API Security Observatory** Grafana alerting workflow.

The email notification channel is intended to send Grafana alert notifications when API security events are detected.

---

## 2. Honest Project Status

Use this status until a real Grafana test email is received:

```text
Email notification channel is documented for Grafana alerting. Email delivery is not marked as verified until a successful test alert is received and evidence is captured.
```

Use this status only after successful testing:

```text
Email notification channel was tested successfully and a Grafana test alert email was received.
```

Do not claim verified email alerting without evidence.

---

## 3. Notification Channel Objective

The email notification channel is designed to receive alerts for:

* Kong blocked attack events
* API risk score events
* Rate limit spike events
* 3-Sigma anomaly events

This helps demonstrate how API security telemetry can be escalated from dashboards into analyst notifications.

---

## 4. Alert Delivery Flow

```text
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

## 5. Recommended Contact Point Name

Recommended Grafana contact point name:

```text
api-security-email-contact
```

This name clearly identifies that the contact point belongs to the API Security Observatory project.

---

## 6. Contact Point Type

Recommended contact point type:

```text
Email
```

This should be configured inside Grafana under:

```text
Alerting -> Contact points
```

---

## 7. Recommended Email Destination

For local testing, use a personal or test mailbox.

Important GitHub safety rule:

```text
Do not expose your real email address in public screenshots.
```

If screenshots are added to GitHub, blur or hide:

* Email address
* SMTP username
* SMTP password
* App password
* Any personal account details

---

## 8. SMTP Requirement

Grafana email notifications require SMTP configuration.

For the local Docker project, SMTP settings should be configured using environment variables or a local `.env` file.

Recommended safe approach:

```text
Use .env locally.
Commit only .env.example to GitHub.
```

Never commit real SMTP credentials.

---

## 9. Example SMTP Variables

Example values for documentation only:

```env
GF_SMTP_ENABLED=true
GF_SMTP_HOST=smtp.example.com:587
GF_SMTP_USER=your-email@example.com
GF_SMTP_PASSWORD=replace-with-app-password
GF_SMTP_FROM_ADDRESS=your-email@example.com
GF_SMTP_FROM_NAME=API Security Observatory
```

These are placeholders. Replace them only in your local `.env` file, not in GitHub.

---

## 10. Contact Point Configuration Fields

Inside Grafana, the email contact point usually requires:

| Field                   | Recommended Value            |
| ----------------------- | ---------------------------- |
| Name                    | `api-security-email-contact` |
| Integration             | Email                        |
| Addresses               | Your test mailbox            |
| Single email            | Enabled or default           |
| Disable resolve message | Optional                     |

The exact Grafana UI may vary depending on Grafana version.

---

## 11. Test Email Requirement

After configuring the contact point, use Grafana's test option.

Expected result:

```text
A Grafana test alert email is received in the configured mailbox.
```

If the email is received, capture evidence.

Recommended screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\email-alert-test-result.png
```

Recommended proof file:

```text
10-EVIDENCE-VAULT\grafana\email-alert-test-proof.txt
```

---

## 12. Alerts Routed to This Channel

Recommended alert rules routed to this contact point:

```text
blocked-attack-alert
api-risk-score-alert
rate-limit-spike-alert
three-sigma-anomaly-alert
```

Related files:

```text
07-GRAFANA-DASHBOARDS\alert-rules\blocked-attack-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\api-risk-score-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\rate-limit-spike-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\three-sigma-anomaly-alert.md
```

---

## 13. Recommended Alert Email Content

A useful alert email should include:

```text
Alert name
Severity
Project name
Environment
Data source
Query result
Short description
Dashboard link
Runbook reference
Timestamp
```

Recommended project label:

```text
project=api-security-observatory
```

Recommended environment label:

```text
environment=local-lab
```

---

## 14. Example Alert Message

Example email summary:

```text
API Security Observatory Alert: Kong Blocked Attack Detected
```

Example description:

```text
Kong Gateway detected and blocked a suspicious API request before it reached the Flask API backend. Review the Blocked Attack Feed panel and preserve evidence if this was part of validation testing.
```

---

## 15. Verification Checklist

Before marking this notification channel as verified, confirm:

| Check                                      | Required    |
| ------------------------------------------ | ----------- |
| SMTP configured                            | Yes         |
| Grafana restarted after SMTP configuration | Yes         |
| Email contact point created                | Yes         |
| Test email received                        | Yes         |
| Screenshot captured                        | Yes         |
| Secrets not exposed                        | Yes         |
| `.env` not committed                       | Yes         |
| `.env.example` committed instead           | Recommended |

---

## 16. Troubleshooting

### Email Not Received

Possible causes:

* Wrong SMTP host
* Wrong SMTP port
* Incorrect username
* Incorrect app password
* Email provider blocked login
* Grafana was not restarted after SMTP changes
* Contact point was not connected to notification policy
* Mail went to spam folder

Check Grafana logs:

```cmd
docker logs observatory-grafana --tail 50
```

Restart Grafana:

```cmd
docker compose restart grafana
```

---

### SMTP Secret Accidentally Committed

Immediate action:

```text
1. Remove the secret from the repository.
2. Rotate the exposed app password or SMTP password.
3. Add .env to .gitignore.
4. Use .env.example for placeholders only.
```

---

## 17. Honest Limitations

This notification channel is documented for a local lab.

Known limitations:

* Email delivery depends on external SMTP configuration.
* Some providers require app passwords.
* Public screenshots may expose private information if not sanitized.
* Local Docker Grafana is not an enterprise alerting system.
* Email alone is not a full incident response workflow.
* Verification requires proof of a received test email.

---

## 18. Production Improvements

For production maturity, notification channels should include:

* Dedicated security mailbox
* Secret management using a vault
* Alert routing by severity
* Slack, Microsoft Teams, PagerDuty, or SIEM forwarding
* Alert grouping and deduplication
* On-call escalation
* Recovery notifications
* Alert audit evidence
* Contact point export and version control

---

## 19. Professional Summary

The email notification channel documents how Grafana alerts can be routed to an analyst mailbox for the API Security Observatory.

The correct honest project statement is:

```text
Email notification channel is documented and prepared for Grafana alerting. It should be marked verified only after a successful test alert email is received and evidence is captured.
```

This keeps the repository professional, secure, and truthful.

