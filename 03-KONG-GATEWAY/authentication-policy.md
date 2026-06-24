# Authentication Policy

## 1. Purpose

This document explains the **authentication policy** used in the **API Security Observatory** project.

The goal of this policy is to ensure that API requests pass through **Kong API Gateway** and include a valid API key before reaching the backend Flask API service.

Authentication is implemented at the gateway layer so that unauthorized requests are rejected before they reach the application.

---

## 2. Policy Status

| Control                                      | Status            |
| -------------------------------------------- | ----------------- |
| API key authentication through Kong Gateway  | Verified        |
| Protected API access through `apikey` header | Verified        |
| Missing API key request blocked by Kong      | Verified        |
| Backend API protected behind gateway route   | Verified        |
| OAuth2 authentication                        | Not implemented |
| JWT authentication                           | Not implemented |
| mTLS authentication                          | Not implemented |
| External identity provider integration       | Not implemented |

---

## 3. Authentication Design

The API Security Observatory uses **gateway-level API key authentication**.

Request flow:

```text
Client / curl / Burp Suite / OWASP ZAP
        v
Kong API Gateway :8000
        v
API Key Authentication
        v
Rate Limiting / Active Blocking
        v
Flask API Service :5000
```

Kong acts as the authentication enforcement point.

If the request does not contain a valid API key, Kong blocks the request and the backend API does not process it.

---

## 4. API Gateway Entry Point

All client traffic should be sent to Kong Gateway:

```text
http://localhost:8000
```

The Flask API runs internally inside Docker and should be accessed through Kong, not directly.

Backend service context:

```text
Flask API Service :5000
```

Gateway access point:

```text
Kong Gateway :8000
```

---

## 5. Authentication Header

The project uses the following API key header:

```http
apikey: observatory-demo-key
```

Example authenticated request:

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Verified response:

```json
{
  "status": "healthy"
}
```

Status:

```text
Verified
```

---

## 6. Unauthenticated Request Behavior

If the API key is not provided, Kong rejects the request.

Example unauthenticated request:

```cmd
curl http://localhost:8000/health
```

Observed response:

```json
{
  "message": "No API key found in request"
}
```

This confirms that authentication is enforced before the request reaches the backend Flask API.

Status:

```text
Verified
```

---

## 7. Why Authentication Is Enforced at the Gateway

Authentication is enforced at the gateway layer for the following reasons:

* Centralized access control
* Protection before backend application processing
* Reduced exposure of the Flask API service
* Consistent security policy across API routes
* Easier integration with rate limiting and logging
* Better API traffic visibility through Kong metrics and logs

This design follows a common API security pattern:

```text
Do not expose backend API services directly.
Place authentication and traffic controls at the gateway.
```

---

## 8. Protected Routes

The authenticated API routes are exposed through Kong.

Current protected paths include:

```text
/health
/api
```

The `/api` route includes API service endpoints such as:

```text
/api/echo
/api/risk-score
```

These endpoints are accessed through:

```text
http://localhost:8000
```

---

## 9. Relationship With Rate Limiting

Authentication works together with Kong rate limiting.

After an API key is accepted, Kong can apply request limits to reduce abuse.

Rate limiting was verified using repeated requests:

```cmd
for /L %i in (1,1,25) do curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

Observed response after the configured limit was exceeded:

```json
{
  "message": "API rate limit exceeded"
}
```

Status:

```text
Verified
```

This confirms that authentication and rate limiting work together as gateway-level controls.

---

## 10. Relationship With Active Blocking

Authentication is one layer of defense. Active blocking is another layer.

| Layer                  | Purpose                                             |
| ---------------------- | --------------------------------------------------- |
| API key authentication | Allows only requests with valid API key             |
| Rate limiting          | Reduces request abuse                               |
| Active blocking        | Blocks obvious malicious payloads                   |
| Flask risk engine      | Scores allowed requests and generates security logs |

This creates a layered API defense model:

```text
Authenticate -> Rate Limit -> Block Malicious Payloads -> Score Allowed Requests -> Log Events
```

---

## 11. Authentication Context in Risk Scoring

The Flask risk engine was updated to recognize authenticated request context.

Because Kong may consume or transform the API key before forwarding the request, the risk engine checks for Kong-related identity headers such as:

```text
apikey
x-api-key
x-consumer-id
x-consumer-username
x-credential-identifier
x-consumer-custom-id
```

Correct output includes:

```text
Authenticated request context present
```

Status:

```text
Verified
```

This improves the accuracy of the API risk scoring engine when requests pass through Kong.

---

## 12. Validation Tools

Authentication behavior was validated using:

| Tool                 | Purpose                                       | Status     |
| -------------------- | --------------------------------------------- | ---------- |
| curl                 | Command-line authentication testing           | Verified |
| Burp Suite Community | Manual request validation with API key header | Verified |
| OWASP ZAP            | Manual API request validation                 | Verified |
| Kong logs            | Gateway authentication and traffic evidence   | Verified |

---

## 13. Example Burp Suite Request

Authenticated request format:

```http
GET /health HTTP/1.1
Host: localhost:8000
apikey: observatory-demo-key
```

Verified result:

```text
HTTP/1.1 200 OK
```

Response body:

```json
{
  "status": "healthy"
}
```

---

## 14. Current Limitations

This authentication implementation is appropriate for a local cybersecurity lab, but it is not production-grade identity management.

Current limitations:

```text
Partially verified
```

* Uses a static demo API key
* Does not use OAuth2
* Does not use JWT validation
* Does not use mutual TLS
* Does not integrate with an enterprise identity provider
* Does not include per-user authorization logic
* Does not include key rotation automation
* Does not include secret management through a vault

---

## 15. Not Implemented

The following must not be claimed as completed:

```text
Not implemented
```

* OAuth2 authentication
* JWT authentication
* mTLS
* SSO integration
* Enterprise IAM integration
* Vault-based secret storage
* Per-user authorization model
* Production API identity lifecycle management

---

## 16. Future Improvements

The following are future improvements only:

```text
Future improvement
```

* Replace static API key with stronger authentication
* Add OAuth2 or JWT validation
* Add mTLS for service-to-service authentication
* Add centralized secret management
* Add API key rotation
* Add separate keys for different consumers
* Add per-consumer dashboards
* Add authorization rules based on roles or scopes
* Add CI/CD tests for authentication enforcement
* Add production identity provider integration

---

## 17. Final Assessment

The API Security Observatory successfully implements gateway-level API key authentication using Kong.

The verified behavior shows that:

```text
Authenticated requests are allowed.
Unauthenticated requests are blocked.
Backend API traffic is routed through Kong.
Authentication works with rate limiting and active blocking.
```

Final status:

```text
Kong API key authentication: Verified
Unauthenticated request blocking: Verified
Authentication context in risk engine: Verified
Production identity management: Not implemented
Future hardening: Future improvement
```

This is a strong and honest authentication layer for a local API security portfolio lab.

