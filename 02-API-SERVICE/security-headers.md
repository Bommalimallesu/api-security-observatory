# Security Headers

## 1. Purpose

This document explains the security headers implemented in the **API Security Observatory** Flask API service.

Security headers are used to reduce browser-side attack surface and improve the baseline security posture of API responses. In this project, headers were added after OWASP ZAP validation identified missing hardening controls.

This file documents:

* Which headers were added
* Why each header matters
* How the headers improve API response security
* What limitations still exist in the local lab environment

---

## 2. Implementation Status

| Control                                       | Status                  |
| --------------------------------------------- | ----------------------- |
| Security headers added to Flask API responses | Verified              |
| OWASP ZAP identified missing header issue     | Verified              |
| `X-Content-Type-Options` added                | Verified              |
| Cache-control headers added                   | Verified              |
| Referrer policy added                         | Verified              |
| Clickjacking protection header added          | Verified              |
| Full production header hardening              | Partially verified   |
| Removal of all server/version headers         | Not fully implemented Not implemented |

---

## 3. Implemented Security Headers

The Flask API was updated to include the following response headers:

```http
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Cache-Control: no-store
Pragma: no-cache
```

These headers are applied to API responses to improve security hygiene and reduce common misconfiguration risks.

---

## 4. Header-by-Header Explanation

### 4.1 X-Content-Type-Options

```http
X-Content-Type-Options: nosniff
```

#### Purpose

This header prevents browsers from MIME-sniffing a response away from the declared content type.

#### Security Benefit

Without this header, some browsers may try to guess the content type of a response. In certain situations, this can increase the risk of content-type confusion attacks.

#### Project Relevance

OWASP ZAP identified that this header was missing. The API was updated to include it.

#### Status

```text
Verified
```

---

### 4.2 X-Frame-Options

```http
X-Frame-Options: DENY
```

#### Purpose

This header prevents the API response from being embedded inside a frame, iframe, or object.

#### Security Benefit

It helps reduce clickjacking risk by preventing another website from loading the API response inside a hidden or malicious frame.

#### Project Relevance

Although this project is primarily an API service and not a full web application UI, adding this header improves baseline response hardening.

#### Status

```text
Verified
```

---

### 4.3 Referrer-Policy

```http
Referrer-Policy: no-referrer
```

#### Purpose

This header prevents the browser from sending referrer information when navigating away from the application.

#### Security Benefit

It reduces accidental leakage of sensitive URL paths, query strings, or request context through the `Referer` header.

#### Project Relevance

The API Security Observatory tests suspicious query strings and attack payloads. Preventing referrer leakage is useful when API URLs contain sensitive or suspicious parameters.

#### Status

```text
Verified
```

---

### 4.4 Cache-Control

```http
Cache-Control: no-store
```

#### Purpose

This header instructs clients and intermediate caches not to store the API response.

#### Security Benefit

It helps prevent sensitive API responses from being saved in browser caches, proxy caches, or shared systems.

#### Project Relevance

The API returns request details, risk scores, OWASP category mappings, and security-related metadata. These responses should not be cached.

#### Status

```text
Verified
```

---

### 4.5 Pragma

```http
Pragma: no-cache
```

#### Purpose

This is a legacy HTTP caching header used for compatibility with older clients.

#### Security Benefit

It provides additional cache-control support for older HTTP implementations.

#### Project Relevance

Used together with `Cache-Control: no-store` to make API response caching less likely.

#### Status

```text
Verified
```

---

## 5. Why Security Headers Matter in This Project

The API Security Observatory is designed to demonstrate a defensive API security workflow:

```text
Prevent -> Detect -> Observe -> Alert -> Validate -> Report
```

Security headers support the **Prevent** and **Validate** stages.

They help demonstrate that the project does not only detect malicious API requests, but also improves basic API hardening based on validation feedback from security testing tools.

In this project, OWASP ZAP was used to identify response hardening gaps, and the Flask API was updated accordingly.

---

## 6. OWASP ZAP Validation Context

OWASP ZAP validation identified response hardening issues, including a missing security header.

After this finding, the Flask API was updated to return security headers such as:

```http
X-Content-Type-Options: nosniff
```

This shows a realistic security improvement cycle:

```text
Scan -> Identify Finding -> Fix Configuration -> Document Evidence
```

This is important because professional security work is not only about finding issues. It also includes validating, fixing, documenting, and explaining the improvement.

---

## 7. Known Limitation: Server Header Exposure

During OWASP ZAP validation, server/version information exposure was also observed.

This is documented as a local lab limitation.

Reason:

* The project runs in a local Docker Compose lab
* The backend uses Flask for development purposes
* Kong and/or Flask/Werkzeug may expose server-related headers
* Full production-grade header tuning was not completed in this lab version

Current status:

```text
Partially verified
```

This should not be claimed as fully resolved.

---

## 8. Production Hardening Recommendation

For a production deployment, the following improvements are recommended:

```text
Future improvement
```

* Run Flask behind a production WSGI server such as Gunicorn or uWSGI
* Tune Kong gateway response headers
* Remove or minimize server/version disclosure headers
* Add centralized security header policy at the gateway layer
* Add automated header validation in CI/CD
* Add security regression tests for missing headers
* Use HTTPS/TLS termination at the gateway or reverse proxy
* Use stronger authentication such as OAuth2, JWT, or mTLS

These are future hardening steps and are not claimed as completed in the current local lab.

---

## 9. Security Header Summary

| Header                   | Value             | Purpose                      | Status                  |
| ------------------------ | ----------------- | ---------------------------- | ----------------------- |
| `X-Content-Type-Options` | `nosniff`         | Prevent MIME-sniffing        | Verified              |
| `X-Frame-Options`        | `DENY`            | Reduce clickjacking risk     | Verified              |
| `Referrer-Policy`        | `no-referrer`     | Prevent referrer leakage     | Verified              |
| `Cache-Control`          | `no-store`        | Prevent response caching     | Verified              |
| `Pragma`                 | `no-cache`        | Legacy cache-control support | Verified              |
| `Server` header removal  | Not fully removed | Reduce version disclosure    | Not fully implemented Not implemented |

---

## 10. Final Assessment

The API service includes practical baseline security headers and demonstrates a realistic security improvement workflow after OWASP ZAP validation.

This implementation is appropriate for a local cybersecurity portfolio lab and shows good defensive engineering practice.

However, this should not be described as complete production-grade API hardening. Some response header exposure may still exist because the project uses a local Docker Compose environment with Flask and Kong.

Final status:

```text
Security headers implemented: Verified
Production-grade header hardening: Partially verified
Server/version header removal: Not fully implemented Not implemented
Production gateway hardening: Future improvement
```

