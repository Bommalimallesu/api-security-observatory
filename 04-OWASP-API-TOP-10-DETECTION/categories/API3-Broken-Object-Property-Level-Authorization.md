# API3: Broken Object Property Level Authorization

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Broken Object Property Level Authorization**.

Broken Object Property Level Authorization occurs when an API allows users to read or modify object properties that they should not be allowed to access or change.

---

## 2. Security Meaning

APIs often expose objects such as users, accounts, orders, profiles, invoices, and business records.

Each object may contain properties such as:

* Role
* Permission
* Account status
* Balance
* Credit limit
* Approval status
* Verification status
* Admin flag
* Sensitive personal fields

If an API allows a user to modify sensitive fields such as `role=admin` or `is_admin=true`, this can create privilege escalation or unauthorized data modification.

---

## 3. Example Risk Scenario

Example suspicious request:

```text
/api/risk-score?role=admin
```

This may indicate that a client is trying to manipulate a sensitive user property.

Another example:

```text
/api/users/update?is_admin=true
```

If the backend blindly accepts this value, a normal user could potentially become an administrator.

---

## 4. Project Detection Scope

In this project, API3 detection is implemented as a **risk indicator**.

The risk engine looks for sensitive object property manipulation patterns in:

* Query string
* Request body
* Request path

The project does not perform real database-backed role enforcement. It detects suspicious property manipulation attempts and makes them visible through logs and dashboards.

---

## 5. Detection Logic

The risk engine checks for patterns such as:

```text
isadmin=true
is_admin=true
admin=true
role=admin
role=superuser
role=root
permission=admin
privilege=admin
access_level=admin
balance=
credit_limit=
salary=
ssn=
is_verified=true
approved=true
```

When one of these patterns is detected, the request is mapped to:

```text
API3: Broken Object Property Level Authorization
```

---

## 6. Scoring Behavior

When a sensitive property manipulation pattern is detected, the risk engine adds:

```text
+20 risk points
```

Detection reason:

```text
Sensitive object property manipulation pattern detected
```

---

## 7. Verification Command

Use this command to verify API3 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?role=admin"
```

---

## 8. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API3: Broken Object Property Level Authorization"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Sensitive object property manipulation pattern detected"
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

## 9. Why This Matters

Broken Object Property Level Authorization can allow attackers to manipulate fields they should not control.

Common risks include:

* User becomes administrator
* User changes account approval status
* User modifies account balance
* User changes access level
* User bypasses verification
* User modifies sensitive profile attributes
* User changes another user's permissions

This is why APIs must validate which object properties can be read or modified by each role.

---

## 10. How This Project Handles It

The API Security Observatory handles API3 using the following flow:

```text
Client request with sensitive property
        v
Kong Gateway authentication
        v
Flask API receives request
        v
Risk engine detects property manipulation
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores logs
        v
Grafana displays API3 event
```

---

## 11. Example Detection Event

Example response:

```json
{
  "risk_score": 25,
  "risk_level": "LOW",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Sensitive object property manipulation pattern detected"
  ],
  "owasp_categories": [
    "API3: Broken Object Property Level Authorization"
  ]
}
```

This confirms that the request was categorized under API3.

---

## 12. Dashboard Visibility

API3 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API3"
```

---

## 13. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api3-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api3-object-property-authorization.png
```

Suggested evidence should include:

* Test command
* API response
* Risk score
* Risk level
* OWASP category
* Timestamp
* Grafana dashboard screenshot if available

---

## 14. Relationship With API5

API3 and API5 are different.

| Category | Focus                          |
| -------- | ------------------------------ |
| API3     | Sensitive object properties    |
| API5     | Sensitive functions or actions |

Example API3:

```text
role=admin
```

Example API5:

```text
action=delete
```

API3 focuses on manipulating fields. API5 focuses on accessing functions.

---

## 15. Honest Limitation

This project detects suspicious object property patterns, but it does not enforce real object property authorization.

A production system should validate:

* Which user is making the request
* Which role the user has
* Which fields the user is allowed to modify
* Whether sensitive fields are blocked from client-side modification
* Whether the request matches the API schema
* Whether authorization is enforced server-side

This project demonstrates detection and monitoring, not full production authorization control.

---

## 16. Production Improvement

For production maturity, API3 protection should include:

* Server-side field allowlists
* Role-based field-level access control
* Attribute-based access control
* API schema validation
* DTO or request model validation
* Blocking sensitive client-controlled fields
* Audit logging for sensitive property changes
* Alerts for repeated sensitive property manipulation attempts

---

## 17. Professional Summary

API3 detection in this project identifies suspicious attempts to manipulate sensitive object properties such as roles, permissions, admin flags, approval status, and sensitive account fields.

This demonstrates understanding of object property authorization risks and shows how suspicious API property manipulation can be scored, logged, and visualized in a security monitoring pipeline.

The implementation supports the broader goal of detecting OWASP API Top 10-style risks in an industry-inspired API security observability project.

