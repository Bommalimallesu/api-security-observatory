# Grafana Contact Point Configuration

## 1. Purpose

This document explains the recommended Grafana contact point configuration for the **API Security Observatory** alerting workflow.

A contact point defines where Grafana sends alerts after an alert rule fires and the notification policy routes the alert.

---

## 2. Honest Project Status

Use this status until the contact point is configured and tested:

```text
Grafana contact point configuration is documented. It should be marked verified only after a test alert is successfully delivered and evidence is captured.
```

Do not claim verified email alerting without proof.

---

## 3. Contact Point Objective

The contact point is designed to receive alerts for API security events such as:

* Kong blocked attack events
* API risk score events
* Rate limit spike events
* 3-Sigma anomaly events

---

## 4. Recommended Contact Point Name

Recommended name:

```text
api-security-email-contact
```

This name clearly identifies the contact point as part of the API Security Observatory project.

---

## 5. Contact Point Type

Recommended type:

```text
Email
```

Grafana path:

```text
Alerting -> Contact points -> New contact point
```

---

## 6. Required Configuration Fields

Typical Grafana email contact point fields:

| Field                    | Recommended Value               |
| ------------------------ | ------------------------------- |
| Name                     | `api-security-email-contact`    |
| Integration              | Email                           |
| Addresses                | Test mailbox or analyst mailbox |
| Single email             | Optional                        |
| Disable resolved message | Optional                        |

The exact UI may vary slightly depending on Grafana version.

---

## 7. SMTP Dependency

The email contact point works only if Grafana SMTP is configured correctly.

SMTP can be configured through:

```text
docker-compose.yml environment variables
grafana.ini
Grafana managed settings
```

For this project, the recommended local-lab approach is:

```text
Use .env for real SMTP values.
Use .env.example for safe placeholder values.
Do not commit secrets to GitHub.
```

---

## 8. Safe Example SMTP Variables

Use these only as placeholders:

```env
GF_SMTP_ENABLED=true
GF_SMTP_HOST=smtp.example.com:587
GF_SMTP_USER=your-email@example.com
GF_SMTP_PASSWORD=replace-with-app-password
GF_SMTP_FROM_ADDRESS=your-email@example.com
GF_SMTP_FROM_NAME=API Security Observatory
```

Do not commit real SMTP passwords or app passwords.

---

## 9. Recommended Notification Policy Link

The contact point should be connected through the notification policy.

Related file:

```text
07-GRAFANA-DASHBOARDS\notification-policy.md
```

Recommended notification policy name:

```text
API Security Observatory Alerts
```

---

## 10. Alerts Routed to This Contact Point

Recommended alert rules:

```text
Kong Blocked Attack Detected
Medium API Risk Event Detected
Kong API Request Spike Detected
3-Sigma API Traffic Anomaly Detected
```

Related files:

```text
07-GRAFANA-DASHBOARDS\alert-rules\blocked-attack-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\api-risk-score-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\rate-limit-spike-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\three-sigma-anomaly-alert.md
```

---

## 11. Test Contact Point

After creating the contact point, use Grafana's test button.

Expected result:

```text
A test alert email is received in the configured mailbox.
```

Evidence screenshot:

```text
07-GRAFANA-DASHBOARDS\screenshots\email-alert-test-result.png
```

Proof file:

```text
10-EVIDENCE-VAULT\grafana\email-alert-test-proof.txt
```

---

## 12. Verification Checklist

Before marking the contact point as verified, confirm:

| Check                                              | Required |
| -------------------------------------------------- | -------- |
| SMTP is configured                                 | Yes      |
| Grafana container was restarted after SMTP changes | Yes      |
| Contact point is created                           | Yes      |
| Contact point test email is received               | Yes      |
| Notification policy routes to contact point        | Yes      |
| Screenshot evidence is captured                    | Yes      |
| Secrets are not visible in screenshots             | Yes      |
| `.env` is not committed to GitHub                  | Yes      |

---

## 13. Evidence to Capture

Recommended screenshots:

```text
07-GRAFANA-DASHBOARDS\screenshots\notification-policy.png
07-GRAFANA-DASHBOARDS\screenshots\email-alert-test-result.png
```

Recommended evidence file:

```text
10-EVIDENCE-VAULT\grafana\contact-point-proof.txt
```

Evidence should include:

* Contact point name
* Contact point type
* Notification policy route
* Test alert result
* Timestamp
* Screenshot proof

---

## 14. Security Notes

Do not expose the following in GitHub screenshots or files:

```text
Real email address
SMTP username
SMTP password
App password
Access token
Personal mailbox details
```

Blur sensitive values before adding screenshots to the repository.

---

## 15. Troubleshooting

### Contact Point Test Fails

Possible causes:

* SMTP is not enabled
* SMTP host is wrong
* SMTP port is wrong
* SMTP username is wrong
* SMTP password or app password is wrong
* Grafana was not restarted
* Email provider blocked authentication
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

## 16. Honest Limitations

This contact point configuration is documented for a local Docker lab.

Known limitations:

* Email delivery depends on SMTP provider configuration.
* Some providers require app passwords.
* Local network restrictions may block SMTP.
* Contact point verification requires real test delivery.
* Email alerting alone is not full incident response.
* Enterprise systems usually use multiple notification channels and escalation paths.

---

## 17. Production Improvements

For production maturity, contact point configuration should include:

* Dedicated security alert mailbox
* Secret management through a vault
* Multiple contact points by severity
* Slack, Teams, PagerDuty, or SIEM routing
* Alert deduplication
* Recovery notifications
* Escalation policy
* Contact point export and version control
* Regular test alert validation

---

## 18. Professional Summary

The Grafana contact point defines where API Security Observatory alerts are sent.

The honest repository statement is:

```text
The contact point configuration is documented for Grafana alert routing. It should be marked verified only after a successful test notification is delivered and evidence is captured.
```

This keeps the project accurate, professional, and safe for GitHub.

