# API5: Broken Function Level Authorization

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Broken Function Level Authorization**.

Broken Function Level Authorization occurs when an API exposes privileged functions or administrative actions without properly verifying whether the requester is allowed to perform that function.

---

## 2. Security Meaning

APIs usually contain functions for different user roles.

Examples:

* Normal user functions
* Admin functions
* Internal functions
* Management functions
* Delete functions
* Configuration functions
* Debug functions
* User promotion functions

If a normal user can access an admin-only function, the API may have a Broken Function Level Authorization issue.

---

## 3. Example Risk Scenario

Example suspicious request:

```text
/api/risk-score?action=delete
```

This indicates a possible attempt to perform a sensitive function.

Another example:

```text
/api/admin/users/delete
```

If this endpoint is accessible without proper role validation, it can allow unauthorized administrative actions.

---

## 4. Project Detection Scope

In this project, API5 detection is implemented as a **risk indicator**.

The risk engine detects privileged function access patterns in:

* Request path
* Query string
* Request body

The project does not perform real role-based access control. It identifies suspicious function-level access patterns and makes them visible in logs and dashboards.

---

## 5. Detection Logic

The risk engine checks for privileged function patterns such as:

```text
/admin
/internal
/manage
/management
/debug
/config
/settings
/users/delete
/user/delete
/delete-user
action=delete
action=disable
action=promote
action=make_admin
admin_action=
```

When one of these patterns is detected, the request is mapped to:

```text
API5: Broken Function Level Authorization
```

---

## 6. Scoring Behavior

When a privileged function access pattern is detected, the risk engine adds:

```text
+20 risk points
```

Detection reason:

```text
Privileged function access pattern detected
```

---

## 7. Verification Command

Use this command to verify API5 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?action=delete"
```

---

## 8. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API5: Broken Function Level Authorization"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Privileged function access pattern detected"
  ],
  "risk_level": "LOW",
  "risk_score": 25
}
```

Status:

```text
Verified
```

---

## 9. False Positive Correction

During testing, the payload:

```text
action=delete
```

initially mapped to both:

```text
API5: Broken Function Level Authorization
API8: Security Misconfiguration
```

Reason:

The earlier SQL injection detection logic treated the word `delete` as a generic SQL injection keyword.

Correction:

The SQL injection logic was improved to detect more specific SQL syntax patterns such as:

```text
delete from
drop table
union select
select ... from
update ... set
```

Final verified result:

```text
action=delete -> API5 only
```

This made the detection cleaner and reduced a false positive.

---

## 10. Why This Matters

Broken Function Level Authorization can allow attackers to access functions they should not be allowed to use.

Possible risks include:

* Unauthorized deletion
* User disabling
* Privilege escalation
* Admin action abuse
* Access to internal routes
* Access to debug routes
* Configuration exposure
* Management function misuse

APIs must enforce authorization checks on every sensitive function, not only hide buttons or UI options.

---

## 11. How This Project Handles It

The API Security Observatory handles API5 using the following flow:

```text
Client sends privileged action request
        v
Kong Gateway checks API key
        v
Flask API receives allowed request
        v
Risk engine detects privileged function pattern
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores event
        v
Grafana displays API5 event
```

---

## 12. Example Detection Event

Example API5 output:

```json
{
  "risk_score": 25,
  "risk_level": "LOW",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Privileged function access pattern detected"
  ],
  "owasp_categories": [
    "API5: Broken Function Level Authorization"
  ]
}
```

---

## 13. Difference Between API3 and API5

API3 and API5 are related but different.

| Category | Focus                       | Example         |
| -------- | --------------------------- | --------------- |
| API3     | Sensitive object properties | `role=admin`    |
| API5     | Sensitive functions/actions | `action=delete` |

API3 focuses on unauthorized property modification.

API5 focuses on unauthorized function execution.

---

## 14. Dashboard Visibility

API5 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API5"
```

---

## 15. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api5-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api5-function-level-authorization.png
```

Suggested evidence should include:

* Test command
* API response
* Risk score
* Risk level
* OWASP category
* Timestamp
* Grafana screenshot if available

---

## 16. Honest Limitation

This project detects privileged function access patterns, but it does not enforce real role-based authorization.

A production system should validate:

* Who is making the request
* What role the requester has
* Whether the role can access the function
* Whether the requested action is allowed
* Whether administrative routes require stronger authentication
* Whether sensitive functions are logged and audited

This project demonstrates detection and visibility, not full production authorization enforcement.

---

## 17. Production Improvement

For production maturity, API5 protection should include:

* Role-based access control
* Attribute-based access control
* Admin route separation
* Strong authorization middleware
* Endpoint-level permission checks
* Audit logging for sensitive actions
* Alerts for repeated privileged action attempts
* Step-up authentication for high-risk functions
* API gateway policy enforcement by route

---

## 18. Professional Summary

API5 detection in this project identifies API requests that attempt to access privileged or administrative functions.

The implementation demonstrates awareness of Broken Function Level Authorization and shows how sensitive function access attempts can be scored, logged, and visualized.

This supports the API Security Observatory's goal of detecting OWASP API Top 10 risks using a layered, industry-inspired API security monitoring approach.

