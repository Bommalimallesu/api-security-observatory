# API9: Improper Inventory Management

## 1. Purpose

This document explains how the **API Security Observatory** detects API requests that may indicate **Improper Inventory Management**.

Improper Inventory Management occurs when an organization does not properly track, document, secure, or retire APIs, versions, endpoints, or exposed services.

---

## 2. Security Meaning

APIs often grow over time.

Organizations may expose:

* Old API versions
* Deprecated endpoints
* Debug endpoints
* Internal APIs
* Test APIs
* Swagger or OpenAPI documentation
* Unused services
* Unmaintained routes
* Shadow APIs

If these APIs are not documented and monitored, attackers may discover and abuse them.

---

## 3. Example Risk Scenario

Example suspicious request:

```text
/api/risk-score?api_version=v1
```

This may indicate an older API version.

Another example:

```text
/api/old/users
/api/v1/admin
/swagger
/openapi.json
/api-docs
/debug
```

Old, undocumented, or exposed API inventory can increase attack surface.

---

## 4. Project Detection Scope

In this project, API9 detection is implemented as a **risk indicator**.

The risk engine detects inventory-related patterns in:

* Request path
* Query string
* Request body

The project does not perform full API asset discovery. It detects common indicators of old, deprecated, debug, or undocumented API exposure.

---

## 5. Detection Logic

The risk engine checks for improper inventory indicators such as:

```text
/v1/
/v0/
/old
/legacy
/deprecated
/beta
/test
/debug
/swagger
/openapi
/openapi.json
/api-docs
internal=true
debug=true
api_version=v1
version=v0
```

When one of these patterns is detected, the request is mapped to:

```text
API9: Improper Inventory Management
```

---

## 6. Scoring Behavior

When an inventory exposure pattern is detected, the risk engine adds:

```text
+15 risk points
```

Detection reason:

```text
Deprecated, debug, or undocumented API inventory pattern detected
```

---

## 7. Verification Command

Use this command to verify API9 detection:

```cmd
curl -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?api_version=v1"
```

---

## 8. Verified Result

The project returned:

```json
{
  "owasp_categories": [
    "API9: Improper Inventory Management"
  ],
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Deprecated, debug, or undocumented API inventory pattern detected"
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

## 9. Debug Exposure Overlap With API8

The payload:

```text
debug=true
```

can map to both:

```text
API8: Security Misconfiguration
API9: Improper Inventory Management
```

Reason:

| Category | Why It Applies                                                              |
| -------- | --------------------------------------------------------------------------- |
| API8     | Debug exposure is a misconfiguration                                        |
| API9     | Debug exposure may indicate improper inventory or exposed internal behavior |

This overlap is acceptable because some real API risks can belong to more than one OWASP category.

---

## 10. Why This Matters

Improper API inventory management can expose unknown or forgotten attack surfaces.

Possible risks include:

* Attackers discover old endpoints
* Deprecated APIs bypass newer security controls
* Debug routes expose internal information
* Swagger/OpenAPI docs reveal hidden endpoints
* Internal APIs become internet-accessible
* Test endpoints remain deployed
* Unsupported versions remain active
* Security teams lack visibility into exposed APIs

API inventory management is important because defenders cannot secure APIs they do not know exist.

---

## 11. How This Project Handles It

The API Security Observatory handles API9 using the following flow:

```text
Client sends request containing version/debug/inventory indicator
        v
Kong Gateway checks API key
        v
Flask API receives allowed request
        v
Risk engine detects inventory exposure pattern
        v
Structured JSON risk log is generated
        v
Promtail collects logs
        v
Loki stores event
        v
Grafana displays API9 event
```

---

## 12. Example Detection Event

Example API9 output:

```json
{
  "risk_score": 20,
  "risk_level": "LOW",
  "reasons": [
    "Normal GET request baseline risk",
    "Authenticated request context present",
    "Deprecated, debug, or undocumented API inventory pattern detected"
  ],
  "owasp_categories": [
    "API9: Improper Inventory Management"
  ]
}
```

---

## 13. Dashboard Visibility

API9 detections can appear in Grafana panels such as:

* API Risk Events - Live
* OWASP API Top 10 Risk Mapping - Live
* Top Attack Payloads

Useful Loki query:

```logql
{container="observatory-api"} |= "api_risk_score" |= "API9"
```

---

## 14. Evidence to Store

Recommended evidence file:

```text
10-EVIDENCE-VAULT\owasp-api-top10\api9-proof.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\screenshots\api9-inventory-management.png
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

## 15. Relationship With API8

API8 and API9 may overlap in some cases.

| Category | Main Focus                                                     |
| -------- | -------------------------------------------------------------- |
| API8     | Insecure configuration or weak hardening                       |
| API9     | Unknown, outdated, deprecated, or poorly tracked API inventory |

Example:

```text
debug=true
```

This can indicate both insecure configuration and improper inventory exposure.

---

## 16. Honest Limitation

This project detects common inventory-related patterns, but it does not perform complete API inventory discovery.

It does not currently include:

* Automated API asset discovery
* OpenAPI specification comparison
* Runtime endpoint inventory generation
* Shadow API discovery
* External attack surface management
* Version lifecycle tracking
* API ownership mapping
* Deprecated endpoint enforcement

This project demonstrates detection visibility, not full enterprise API inventory governance.

---

## 17. Production Improvement

For production maturity, API9 protection should include:

* Central API inventory
* OpenAPI specification registry
* API ownership tracking
* Version lifecycle policy
* Deprecated endpoint retirement process
* Shadow API discovery
* Gateway route inventory monitoring
* Internet-exposed API discovery
* Automated comparison between documented and live endpoints
* Alerts for unknown or unmanaged APIs

---

## 18. Professional Summary

API9 detection in this project identifies requests that reference old API versions, debug indicators, deprecated routes, internal endpoints, or exposed API documentation.

The implementation demonstrates awareness of API inventory risk and shows how inventory-related indicators can be scored, logged, and visualized.

This supports the API Security Observatory's objective of detecting OWASP API Top 10-style risks using a practical and industry-inspired security monitoring approach.

