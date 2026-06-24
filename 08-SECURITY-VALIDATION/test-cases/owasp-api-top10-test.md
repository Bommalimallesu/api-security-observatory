# OWASP API Top 10 Test

## 1. Test Case Name

```text
OWASP API Top 10 Risk-Score Validation
```

---

## 2. Purpose

This test verifies that the API Security Observatory can identify suspicious API input and map it to an OWASP API Top 10 style risk category using the project's risk-scoring endpoint.

This test focuses only on the behavior actually validated in the local lab.

---

## 3. Test Scope

| Field                   | Value                              |
| ----------------------- | ---------------------------------- |
| Test Type               | API risk classification validation |
| Gateway                 | Kong API Gateway                   |
| Backend                 | Flask API                          |
| Endpoint                | `/api/risk-score`                  |
| Method                  | GET                                |
| Authentication Required | Yes                                |
| API Key Header          | `apikey: observatory-demo-key`     |
| Tested Input            | `whoami`                           |
| Verified Category       | `API8: Security Misconfiguration`  |
| Verified Risk Level     | `MEDIUM`                           |
| Verified Risk Score     | `35`                               |

---

## 4. Test Command

Run this from Windows Command Prompt:

```cmd
cd /d D:\api-security-observatory-

curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=whoami"
```

---

## 5. Verified Result

The response included:

```text
API8: Security Misconfiguration
risk_score: 35
risk_level: MEDIUM
```

---

## 6. Test Result

```text
PASS
```

---

## 7. What This Confirms

This test confirms that:

```text
The /api/risk-score endpoint is reachable through Kong.
The endpoint accepts authenticated requests.
The risk engine detects suspicious command-style input.
The project can assign a risk score.
The project can map suspicious input to an OWASP API Top 10 style category.
```

---

## 8. Why This Test Matters

OWASP API Top 10 validation is important because API security is not only about blocking traffic.

A mature security workflow should also support:

```text
Risk classification
Security event explanation
Severity assignment
Evidence generation
SOC analyst interpretation
Compliance-style reporting
```

In this project, the risk-score endpoint demonstrates how suspicious API input can be classified and documented.

---

## 9. Tested Payload

The tested payload was:

```text
whoami
```

This was treated as a command-style indicator.

The verified mapping was:

```text
API8: Security Misconfiguration
```

---

## 10. Expected Behavior

The endpoint should return a structured response that includes:

```text
Detected risk category
Risk score
Risk level
Explanation or mapped finding
```

The verified result was:

```text
risk_score: 35
risk_level: MEDIUM
```

---

## 11. Failure Conditions

This test fails if:

```text
The endpoint is not reachable.
The API key is rejected unexpectedly.
The response does not include a risk score.
The response does not include a risk level.
The suspicious input is not classified.
The gateway route does not match.
The Docker stack is not running.
```

---

## 12. Troubleshooting Commands

Check running containers:

```cmd
docker compose ps
```

Check API logs:

```cmd
docker logs observatory-api --tail 50
```

Check Kong logs:

```cmd
docker logs observatory-kong --tail 50
```

Test the health endpoint first:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Restart the stack if needed:

```cmd
docker compose up -d
```

---

## 13. Evidence to Capture

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\risk-score-whoami-output.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\owasp-api-top10\risk-score-whoami-test.png
```

Recommended Burp evidence:

```text
10-EVIDENCE-VAULT\burp\burp-risk-score-whoami.png
```

Recommended ZAP evidence:

```text
10-EVIDENCE-VAULT\zap\zap-risk-score-whoami-result.png
```

---

## 14. Related Documentation

Related project files:

```text
04-OWASP-API-TOP-10-DETECTION\owasp-api-top10-overview.md
04-OWASP-API-TOP-10-DETECTION\owasp-api-top10-verification.md
04-OWASP-API-TOP-10-DETECTION\risk-scoring-methodology.md
02-API-SERVICE\risk_engine.py
08-SECURITY-VALIDATION\curl-validation.md
08-SECURITY-VALIDATION\burp-suite-validation.md
08-SECURITY-VALIDATION\owasp-zap-validation.md
```

---

## 15. Security Value

This test adds value because it shows that the project does not only block requests.

It also demonstrates a blue-team style workflow:

```text
Observe suspicious input
Classify the risk
Assign severity
Map to an API security category
Generate evidence
Support analyst interpretation
```

---

## 16. False Positive Considerations

The tested input was intentionally sent during controlled lab validation.

The following inputs may be used during testing:

```text
whoami
UNION
../../etc/passwd
<script>alert(1)</script>
```

These should be treated as test activity when performed by the project owner in the local lab.

---

## 17. Honest Limitations

This OWASP API Top 10 test validates only the risk-scoring behavior that was actually tested.

Limitations:

```text
This does not prove complete OWASP API Top 10 coverage.
This does not prove protection against every API vulnerability.
This does not replace professional penetration testing.
This does not include real business logic authorization testing.
The risk engine is project-specific and educational.
Testing was performed in a local Docker lab.
```

---

## 18. Professional Summary

The OWASP API Top 10 test confirms that the API Security Observatory can classify suspicious API input through the `/api/risk-score` endpoint.

The verified test result mapped the `whoami` input to `API8: Security Misconfiguration` with a medium risk score of `35`.

This supports the project's goal of demonstrating API security detection, risk scoring, and evidence-based validation in a controlled local lab.

