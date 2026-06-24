# Evidence Vault Index

## Project

API Security Observatory

## Purpose

This folder contains validation evidence collected from the local Docker-based API Security Observatory lab.

The evidence supports:

* Docker stack verification
* API health and authentication validation
* Kong Gateway active blocking validation
* OWASP API Top 10 safe validation
* Burp Suite manual testing evidence
* OWASP ZAP testing evidence
* Grafana and Prometheus monitoring evidence

---

## Evidence Folder Structure

```text
10-EVIDENCE-VAULT\
+-- evidence-index.md
+-- docker\
+-- api\
+-- active-blocking\
+-- owasp-api-top10\
+-- burp\
+-- zap\
`-- grafana\
```

---

## 1. Docker Evidence

Folder:

```text
10-EVIDENCE-VAULT\docker\
```

Expected files:

```text
docker-compose-ps.txt
docker-images.txt
kong-last-100-logs.txt
api-last-100-logs.txt
```

Purpose:

This evidence proves that the local Docker lab stack was running during validation.

Validated services include:

* API service
* Kong Gateway
* Grafana
* Loki
* Prometheus
* Promtail

---

## 2. API Evidence

Folder:

```text
10-EVIDENCE-VAULT\api\
```

Expected files:

```text
health-check-success.txt
missing-api-key-blocked.txt
echo-endpoint-success.txt
risk-score-whoami.txt
```

Purpose:

This evidence proves:

* Authenticated health check works
* Missing API key is blocked
* API routing through Kong works
* Risk-score endpoint returns security classification output

---

## 3. Active Blocking Evidence

Folder:

```text
10-EVIDENCE-VAULT\active-blocking\
```

Expected files:

```text
union-blocked.txt
path-traversal-blocked.txt
xss-blocked.txt
kong-full-logs.txt
kong-blocker-logs.txt
```

Purpose:

This evidence proves that Kong Gateway blocked tested malicious payloads.

Verified blocker events include:

```text
[BLOCKER] UNION detected
[BLOCKER] Path traversal detected
[BLOCKER] XSS script tag detected
```

---

## 4. OWASP API Top 10 Evidence

Folder:

```text
10-EVIDENCE-VAULT\owasp-api-top10\
```

Expected files:

```text
owasp-api-top10-validation-results.txt
owasp-api-top10-evidence-notes.md
```

Purpose:

This evidence documents safe local validation against OWASP API Top 10 categories.

Verified controls include:

* API2 Broken Authentication
* API4 Unrestricted Resource Consumption
* Active blocking for UNION, path traversal, and XSS-style payloads

Some categories are simulated or documented because this is a safe local lab and not a production penetration test.

---

## 5. Burp Suite Evidence

Folder:

```text
10-EVIDENCE-VAULT\burp\
```

Expected files:

```text
burp-health-check-200.png
burp-union-blocked-403.png
burp-path-traversal-blocked-403.png
burp-risk-score-whoami.png
burp-validation-notes.md
```

Purpose:

This evidence proves manual HTTP validation using Burp Suite.

Burp Suite was used to confirm:

* Health check response
* Active blocking response
* Risk-score endpoint behavior

---

## 6. OWASP ZAP Evidence

Folder:

```text
10-EVIDENCE-VAULT\zap\
```

Expected files:

```text
zap-health-check-result.png
zap-union-blocked-result.png
zap-path-traversal-blocked-result.png
zap-risk-score-whoami-result.png
zap-alerts-summary.png
zap-security-header-findings.png
zap-validation-notes.md
```

Purpose:

This evidence proves OWASP ZAP was used to validate API behavior and review security findings.

Observed ZAP finding:

```text
Server Leaks Version Information via "Server" HTTP Response Header Field
```

This is treated as an information disclosure / hardening finding, not a critical exploit.

---

## 7. Grafana / Prometheus Evidence

Folder:

```text
10-EVIDENCE-VAULT\grafana\
```

Expected files:

```text
kong-prometheus-metric-proof.txt
grafana-alert-rules.json
dashboard-overview.png
blocked-attack-feed.png
api-risk-events-live.png
three-sigma-anomaly-panel.png
```

Purpose:

This evidence proves:

* Kong metrics are exposed for Prometheus
* Grafana dashboard evidence exists
* Grafana alert rules were exported
* SOC-style API security monitoring was configured in the local lab

Verified metric:

```text
kong_nginx_requests_total
```

Honest note:

The Grafana alert rule export proves alert rules were configured. It does not prove email alert delivery unless a real email alert was received.

---

## Honest Evidence Policy

Only real evidence should be stored in this folder.

Text evidence can be generated from terminal commands.

Screenshot evidence should be captured from the actual tool UI.

Do not create fake screenshots.

Do not claim this is a production compliance audit.

This evidence vault supports project demonstration, GitHub documentation, and interview explanation for a local portfolio-grade API security observability lab.

---

## Final Evidence Status

| Evidence Area                    | Status                                               |
| -------------------------------- | ---------------------------------------------------- |
| Docker Stack                     | Completed                                            |
| API Health / Authentication      | Completed                                            |
| Active Blocking                  | Completed                                            |
| OWASP API Top 10 Safe Validation | Completed with honest limitations                    |
| Burp Suite                       | Completed if screenshots are present                 |
| OWASP ZAP                        | Completed if screenshots are present                 |
| Grafana / Prometheus             | Completed if screenshots and JSON export are present |

---

## Summary

The Evidence Vault contains command output, screenshots, logs, and exported configurations showing how the API Security Observatory was validated.

The strongest verified controls are:

* API key enforcement
* Rate limiting
* Kong active blocking
* Prometheus metric exposure
* Grafana dashboard and alert rule configuration
* Burp/ZAP manual validation evidence

This is accurate for a local Docker-based cybersecurity portfolio project.

