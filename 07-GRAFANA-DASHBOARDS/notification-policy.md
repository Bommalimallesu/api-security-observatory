# Grafana Notification Policy

## 1. Purpose

This document explains the notification policy design for the **API Security Observatory** Grafana alerting workflow.

A notification policy defines how Grafana routes alerts to a contact point, such as email. In this project, the policy is documented for local lab alerting and GitHub evidence.

---

## 2. Honest Project Status

The alerting and notification design is included in the repository to show how security alerts should be routed.

Current honest status:

```text
Notification policy is documented for Grafana alert routing.
Email delivery should be marked verified only after a successful Grafana test alert is received and evidence is captured.
```

Do not claim production alerting unless the full workflow is tested.

---

## 3. Notification Policy Objective

The notification policy is designed to route important API security alerts such as:

* Kong blocked attack alerts
* API risk score alerts
* Rate limit spike alerts
* 3-Sigma anomaly alerts

to a configured notification contact point.

---

## 4. Alert Flow

```text
Grafana Alert Rule
        |
        v
Notification Policy
        |
        v
Contact Point
        |
        v
Email / Other Destination
```

The alert rule detects the condition.

The notification policy decides where the alert should go.

The contact point delivers the alert.

---

## 5. Recommended Contact Point

Recommended contact point type:

```text
Email
```

Recommended documentation files:

```text
07-GRAFANA-DASHBOARDS\notification-channels\email-notification-channel.md
07-GRAFANA-DASHBOARDS\notification-channels\contact-point-configuration.md
```

---

## 6. Suggested Policy Name

Recommended notification policy name:

```text
API Security Observatory Alerts
```

This name clearly represents the purpose of the policy.

---

## 7. Alert Routing Design

Suggested routing design:

| Alert Type             | Severity      | Contact Point       |
| ---------------------- | ------------- | ------------------- |
| Blocked Attack Alert   | Medium        | Email contact point |
| API Risk Score Alert   | Medium        | Email contact point |
| Rate Limit Spike Alert | Low to Medium | Email contact point |
| 3-Sigma Anomaly Alert  | Medium        | Email contact point |

---

## 8. Alert Grouping Recommendation

Recommended grouping labels:

```text
alertname
severity
service
```

Purpose:

* Group similar alerts together
* Reduce alert noise
* Keep related alerts in one notification
* Make email alerts easier to review

---

## 9. Suggested Timing Settings

For a local lab, suggested notification timing:

| Setting         | Suggested Value | Reason                                 |
| --------------- | --------------: | -------------------------------------- |
| Group wait      |      30 seconds | Wait briefly for related alerts        |
| Group interval  |       5 minutes | Avoid repeated duplicate notifications |
| Repeat interval |          1 hour | Avoid alert fatigue                    |

These values are suggestions for a lab. Production values should be tuned based on operational requirements.

---

## 10. Suggested Severity Labels

Recommended alert labels:

```text
severity=medium
project=api-security-observatory
environment=local-lab
```

These labels help identify where the alert came from and what project it belongs to.

---

## 11. Suggested Alert Annotations

Recommended annotations:

```text
summary
description
runbook
dashboard
```

Example:

```text
summary: API Security Observatory blocked attack detected
description: Kong Gateway logged a blocked malicious payload.
runbook: 12-OPERATIONS-RUNBOOKS\blocked-attack-investigation.md
dashboard: API Security Observatory - Alert Center
```

---

## 12. Notification Policy Evidence

Recommended screenshots:

```text
07-GRAFANA-DASHBOARDS\screenshots\notification-policy.png
```

Recommended evidence notes:

```text
10-EVIDENCE-VAULT\grafana\notification-policy-proof.txt
```

Evidence should include:

* Policy name
* Contact point name
* Routing condition
* Grouping labels
* Screenshot of policy page
* Whether test delivery was successful

---

## 13. Email Verification Rule

This is important.

Use this wording before email is tested:

```text
Email contact point is documented but email delivery is not yet verified.
```

Use this wording only after successful delivery:

```text
Email contact point was tested successfully and the test alert was received.
```

Repository honesty depends on this distinction.

---

## 14. Alert Rules Connected to Policy

Recommended alert rule files:

```text
07-GRAFANA-DASHBOARDS\alert-rules\blocked-attack-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\api-risk-score-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\rate-limit-spike-alert.md
07-GRAFANA-DASHBOARDS\alert-rules\three-sigma-anomaly-alert.md
```

These rules should route into this notification policy after they are created in Grafana.

---

## 15. Local Lab Limitation

This notification policy is designed for a local Docker-based lab.

Known limitations:

* Email delivery depends on SMTP configuration.
* Some email providers require app passwords.
* Local network or firewall settings may block SMTP.
* Alert routing is not connected to enterprise on-call tools.
* No PagerDuty, Slack, Teams, or SIEM escalation is currently configured.
* Notification evidence must be captured manually.

---

## 16. Production Improvement

For production maturity, notification policy should include:

* Severity-based routing
* Separate critical and warning contact points
* On-call escalation
* Alert grouping by service and route
* Notification silencing rules
* Maintenance window handling
* SIEM or SOAR forwarding
* Incident ticket creation
* Alert ownership mapping
* Tested recovery notifications

---

## 17. Professional Summary

The notification policy documents how Grafana security alerts should be routed for the API Security Observatory.

The correct honest position is:

```text
Notification routing is documented for Grafana alerting. Email delivery must be tested and evidenced before claiming verified email alerting.
```

This keeps the project professional and avoids overstating the alerting implementation.

