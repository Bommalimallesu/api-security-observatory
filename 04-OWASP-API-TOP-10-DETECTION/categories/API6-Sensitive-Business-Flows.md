# API6: Unrestricted Access to Sensitive Business Flows

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Unrestricted Access to Sensitive Business Flows**.

This risk occurs when an API exposes important business processes without enough abuse protection, rate control, validation, or monitoring.

---

## 2. Security Meaning

Sensitive business flows are API workflows that directly affect business value, customer trust, financial activity, or account security.

Examples include:

* Coupon redemption
* Discount abuse
* OTP verification
* Password reset
* Checkout process
* Wallet transfer
* Payment flow
* Account registration
* Reward redemption
* Referral abuse
* Inventory purchase automation

Even if the API is technically working correctly, attackers may abuse these flows at scale.

---

## 3. Example Risk Scenario

Example suspicious request:

```text
/api/risk-score?coupon=FREE100
```

This may indicate coupon or discount abuse testing.

Another example:

```text
/api/checkout?discount=100
```

If the API allows repeated abuse of business logic, attackers may exploit the business process even without traditional injection attacks.

---

## 4. Project Detection Scope

In this project, API6 detection is implemented as a **risk indicator**.

The risk engine detects business-flow abuse indicators in:

* Query string
* Request body
* Request path

The project does not implement a real ecommerce, banking, OTP, or wallet system. It detects suspicious business-flow keywords and logs them for visibility.

---

## 5. Detection Logic

The risk engine checks for sensitive business flow indicators such as:

```text
coupon=
discount=
promo=
redeem=
reward=
checkout=
payment=
otp=
reset_password=
password_reset=
wallet=
transfer=
refund=
gift_card=
```

When one of these patterns is detected, the request is mapped to:

```text
API6: Unrestricted Access to Sensitive Business Flows
```

---

## 6. Scoring Behavior

When a sensitive business flow abuse pattern is detected, the risk engine adds:

```text
+20 risk points
```

Detection reason:

```text
Sensitive business flow abuse pattern detected
```

---

## 7. Verification Command

Use this command to verify API6 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?coupon=FREE100"
```

---

## 8. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API6: Unrestricted Access to Sensitive Business Flows"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Sensitive business flow abuse pattern detected"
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

Sensitive business flow abuse is important because attackers may not need a technical vulnerability to cause damage.

Possible abuse cases include:

* Repeated coupon attempts
* OTP brute forcing
* Discount manipulation
* Fake account creation
* Reward abuse
* Wallet transfer abuse
* Checkout automation
* Password reset flooding
* Inventory hoarding
* Refund workflow abuse

These attacks often look like normal API traffic unless monitored carefully.

---

## 10. How This Project Handles It

The API Security Observatory handles API6 using the following flow:

```text
Client sends business-flow related request
        v
Kong Gateway checks API key
        v
Kong rate limiting controls request volume
        v
Flask API receives allowed request
        v
Risk engine detects business-flow abuse pattern
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores event
        v
Grafana displays API6 event
```

---

## 11. Example Detection Event

Example API6 output:

```json
{
  "risk_score": 25,
  "risk_level": "LOW",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Sensitive business flow abuse pattern detected"
  ],
  "owasp_categories": [
    "API6: Unrestricted Access to Sensitive Business Flows"
  ]
}
```

---

## 12. Relationship With Rate Limiting

API6 is closely related to abuse prevention.

Kong rate limiting helps reduce repeated abuse attempts.

Current lab policy:

```text
20 requests per minute
```

Rate limiting helps control repeated attempts against sensitive flows such as OTP, coupon redemption, and password reset.

However, rate limiting alone is not enough for production. Real systems also need business logic controls.

---

## 13. Dashboard Visibility

API6 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads
* 3-Sigma API Traffic Anomaly Detection

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API6"
```

---

## 14. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api6-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api6-sensitive-business-flow.png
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

## 15. Honest Limitation

This project detects business-flow keywords, but it does not implement real business transaction analysis.

It does not currently include:

* Real checkout logic
* OTP verification workflow
* Wallet transaction rules
* Coupon redemption database
* Fraud scoring
* Per-user transaction history
* Behavioral analytics
* Business rule enforcement

This project demonstrates detection visibility, not full production fraud prevention.

---

## 16. Production Improvement

For production maturity, API6 protection should include:

* Per-user business flow limits
* OTP attempt limits
* Coupon redemption validation
* Transaction velocity checks
* Fraud detection rules
* Bot detection controls
* Abuse monitoring per user and IP
* Business event logging
* Alerts for repeated sensitive workflow abuse
* Risk-based step-up verification

---

## 17. Professional Summary

API6 detection in this project identifies suspicious access to sensitive business flow indicators such as coupons, discounts, OTPs, password resets, payments, wallet transfers, and redemption workflows.

The implementation demonstrates awareness that API security is not only about technical injection attacks. It also includes monitoring business logic abuse and making suspicious business-flow activity visible to analysts.

This supports the API Security Observatory's goal of detecting OWASP API Top 10-style risks using a practical, layered, and industry-inspired security monitoring approach.

