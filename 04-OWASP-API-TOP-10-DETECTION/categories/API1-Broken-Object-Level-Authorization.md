# API1: Broken Object Level Authorization

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Broken Object Level Authorization**, commonly known as **BOLA**.

BOLA occurs when an API exposes object identifiers and fails to properly verify whether the requester is authorized to access that specific object.

---

## 2. Security Meaning

Broken Object Level Authorization is one of the most important API security risks.

It usually happens when an API allows access to resources such as:

* User profiles
* Orders
* Invoices
* Accounts
* Tenants
* Customer records
* Documents
* Internal objects

without properly checking whether the authenticated user owns or is allowed to access that object.

Example vulnerable pattern:

```text
/api/users/1002
/api/accounts/5001
/api/orders/9001
```

If a user can change the object ID and access another user's data, that is a BOLA issue.

---

## 3. Project Detection Scope

In this project, API1 detection is implemented as a **risk indicator**, not as a real authorization enforcement system.

The project detects object identifier patterns in:

* Request path
* Query string
* Request body

This helps identify requests that may require authorization review.

---

## 4. Detection Logic

The risk engine looks for object identifier patterns such as:

```text
user_id=1002
userid=1002
account_id=5001
accountid=5001
customer_id=200
customerid=200
tenant_id=10
tenantid=10
object_id=300
objectid=300
invoice_id=700
order_id=900
/users/1002
/accounts/5001
/customers/200
/tenants/10
/orders/900
/invoices/700
```

When one of these patterns is detected, the request is mapped to:

```text
API1: Broken Object Level Authorization
```

---

## 5. Scoring Behavior

When an object identifier access pattern is detected, the risk engine adds:

```text
+15 risk points
```

The detection reason is:

```text
Object identifier access pattern detected
```

Example response:

```json
{
  "owasp_categories": [
    "API1: Broken Object Level Authorization"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Object identifier access pattern detected",
    "Authenticated request context present"
  ],
  "risk_level": "LOW",
  "risk_score": 20
}
```

---

## 6. Verification Command

Use this command to verify API1 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?user_id=1002"
```

---

## 7. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API1: Broken Object Level Authorization"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Object identifier access pattern detected",
    "Authenticated request context present"
  ],
  "risk_level": "LOW",
  "risk_score": 20
}
```

Status:

```text
Verified
```

---

## 8. Why This Matters

Object identifiers are common in APIs. Attackers often test whether they can change an ID value to access another user's data.

Example:

```text
Original request:
user_id=1001

Modified request:
user_id=1002
```

If the API does not verify ownership or permission, the attacker may access unauthorized data.

This is why BOLA is a major API security concern.

---

## 9. How This Project Handles It

The API Security Observatory handles API1 in the following way:

| Layer           | Behavior                                         |
| --------------- | ------------------------------------------------ |
| Kong Gateway    | Allows authenticated request if API key is valid |
| Flask API       | Receives the request                             |
| Risk Engine     | Detects object identifier pattern                |
| Structured Logs | Records the risk event                           |
| Loki            | Stores the event                                 |
| Grafana         | Displays the event in dashboards                 |

This makes the suspicious access pattern visible for analysis.

---

## 10. Dashboard Visibility

API1 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API1"
```

---

## 11. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api1-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api1-bola-detection.png
```

Suggested evidence should include:

* Test command
* API response
* Risk score
* OWASP category
* Timestamp
* Grafana screenshot if available

---

## 12. Honest Limitation

This project detects object identifier patterns, but it does not perform real database-backed authorization checks.

A production API would need to verify:

* Who is the authenticated user?
* What object are they trying to access?
* Does the user own this object?
* Does the user's role allow access?
* Does tenant isolation apply?

This project demonstrates detection and visibility, not full enterprise authorization enforcement.

---

## 13. Production Improvement

For production maturity, API1 handling should include:

* User identity validation
* Object ownership checks
* Tenant isolation
* Role-based access control
* Attribute-based access control
* Audit logging of object access
* Alerting on repeated object ID enumeration
* API schema validation
* Detection of sequential ID probing

---

## 14. Professional Summary

API1 detection in this project identifies API requests containing object identifiers that may require authorization review.

The implementation demonstrates awareness of Broken Object Level Authorization and shows how suspicious object access patterns can be scored, logged, and visualized in a security monitoring pipeline.

This is an important part of the API Security Observatory because BOLA is one of the most common and serious API security risks.

