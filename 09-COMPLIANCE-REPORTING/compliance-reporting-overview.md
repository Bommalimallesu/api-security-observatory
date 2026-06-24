# Compliance Reporting Overview

## 1. Purpose

This document explains the compliance reporting component of the **API Security Observatory** project.

The purpose of this module is to generate simple evidence-based security reports from the project's local lab validation activities.

This is not a formal enterprise compliance system. It is a portfolio-grade compliance evidence workflow created for a local Docker-based cybersecurity project.

---

## 2. Compliance Reporting Scope

The compliance reporting module focuses on documenting evidence for:

| Area                     | Evidence Type                 |
| ------------------------ | ----------------------------- |
| API availability         | Health check result           |
| API authentication       | API key enforcement           |
| Rate limiting            | Excessive request blocking    |
| Active blocking          | Malicious payload blocking    |
| OWASP API Top 10 mapping | Risk-score output             |
| Observability            | Logs, metrics, dashboards     |
| Alerting                 | Grafana alert rules           |
| Security validation      | Curl, Burp Suite, OWASP ZAP   |
| Reporting                | Generated TXT and CSV reports |

---

## 3. Files in This Module

```text
09-COMPLIANCE-REPORTING\
+-- compliance-reporting-overview.md
+-- generate_report.py
+-- security-report.txt
`-- security-report.csv
```

---

## 4. Main Reporting Script

The main script is:

```text
09-COMPLIANCE-REPORTING\generate_report.py
```

This script is responsible for generating compliance-style report outputs.

Generated output files:

```text
09-COMPLIANCE-REPORTING\security-report.txt
09-COMPLIANCE-REPORTING\security-report.csv
```

---

## 5. How to Run the Report

Run the script from the project root:

```cmd
cd /d D:\api-security-observatory-

python 09-COMPLIANCE-REPORTING\generate_report.py
```

If your script is stored or executed using the older `reports` folder path, use the path that matches your actual file location.

---

## 6. Expected Output Files

After running the script, these files should be generated or updated:

```text
security-report.txt
security-report.csv
```

Recommended final repository location:

```text
09-COMPLIANCE-REPORTING\security-report.txt
09-COMPLIANCE-REPORTING\security-report.csv
```

---

## 7. TXT Report Purpose

The TXT report provides a human-readable summary of security controls and validation results.

Expected use:

```text
Read the report manually.
Attach it as project evidence.
Use it during interviews or project explanation.
Show that security controls were tested and documented.
```

---

## 8. CSV Report Purpose

The CSV report provides structured evidence that can be opened in Excel, Google Sheets, or other reporting tools.

Expected use:

```text
Track validation status.
Show control names and results.
Provide audit-style evidence.
Support dashboard/reporting workflows.
```

---

## 9. What the Report Should Represent

The report should represent controls that were actually tested in the project.

Verified controls include:

```text
Kong API key authentication
Kong rate limiting
Kong active blocking
Flask API health check
OWASP API Top 10 risk scoring
Prometheus Kong metrics
Grafana dashboards
Grafana alert rules
Burp Suite validation
OWASP ZAP validation
```

---

## 10. Verified Project Evidence

The following validation evidence was confirmed during the project:

```text
Authenticated /health request returned {"status":"healthy"}.
Unauthenticated request returned "No API key found in request".
Repeated requests triggered "API rate limit exceeded".
UNION payload was blocked.
../../etc/passwd payload was blocked.
Blocked response returned {"message":"Request blocked by API Security Observatory"}.
Risk-score test for whoami returned API8, risk_score 35, and MEDIUM risk.
Kong metric kong_nginx_requests_total was available from Prometheus.
Grafana alert rules were created and exported.
OWASP ZAP identified security hardening findings.
```

---

## 11. Compliance Evidence Mapping

| Control Area          | Evidence                               |
| --------------------- | -------------------------------------- |
| Authentication        | API key required by Kong               |
| Rate Limiting         | Excessive requests blocked             |
| Input Attack Blocking | Malicious payloads rejected            |
| Risk Scoring          | Suspicious input classified            |
| Monitoring            | Prometheus metrics available           |
| Logging               | Kong blocker logs visible              |
| Alerting              | Grafana alert rules exported           |
| Security Testing      | Curl, Burp Suite, OWASP ZAP validation |
| Reporting             | TXT and CSV report generation          |

---

## 12. Example Report Execution Command

```cmd
python 09-COMPLIANCE-REPORTING\generate_report.py
```

Expected result:

```text
security-report.txt generated
security-report.csv generated
```

---

## 13. Evidence Storage Recommendation

Generated reports should be stored in:

```text
09-COMPLIANCE-REPORTING\
```

Additional evidence should be stored in:

```text
10-EVIDENCE-VAULT\
```

Recommended evidence examples:

```text
10-EVIDENCE-VAULT\api\
10-EVIDENCE-VAULT\active-blocking\
10-EVIDENCE-VAULT\burp\
10-EVIDENCE-VAULT\zap\
10-EVIDENCE-VAULT\grafana\
```

---

## 14. Security and Privacy Notes

Do not include sensitive values in public reports.

Avoid exposing:

```text
Real API keys
SMTP passwords
Email credentials
Personal email addresses
Access tokens
Internal secrets
Private IPs that should not be public
```

The demo API key used in this local lab is acceptable only as educational demo evidence.

---

## 15. Honest Limitations

This compliance reporting module is not a replacement for enterprise GRC tooling.

Limitations:

```text
It does not provide formal ISO 27001 certification.
It does not provide SOC 2 certification.
It does not automatically collect all evidence.
It does not verify production compliance.
It depends on local lab test results.
It is designed for educational and portfolio demonstration.
```

---

## 16. Future Improvements

Future improvements could include:

```text
Automatic collection of curl test outputs
Automatic Grafana screenshot export
Automatic ZAP report parsing
Automatic control pass/fail scoring
HTML report generation
PDF report generation
Timestamped evidence bundles
SIEM integration
GitHub Actions security validation workflow
```

---

## 17. Professional Summary

The compliance reporting module adds audit-style evidence to the API Security Observatory project.

It demonstrates that the project does not only implement security controls, but also documents validation results in reusable report formats.

This strengthens the project as a cybersecurity portfolio because it shows practical security testing, evidence collection, and reporting discipline.

