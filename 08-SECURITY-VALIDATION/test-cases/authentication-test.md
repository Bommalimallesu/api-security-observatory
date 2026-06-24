# Authentication Test

## 1. Test Case Name

```text
API Key Authentication Validation
```

---

## 2. Purpose

This test verifies that Kong Gateway protects the API by requiring a valid API key before allowing access to protected endpoints.

The test confirms both negative and positive authentication behavior:

```text
Request without API key -> blocked
Request with valid API key -> allowed
```

---

## 3. Test Scope

| Field                    | Value                             |
| ------------------------ | --------------------------------- |
| Test Type                | Gateway authentication validation |
| Gateway                  | Kong API Gateway                  |
| Backend                  | Flask API                         |
| Endpoint                 | `/health`                         |
| Method                   | GET                               |
| Authentication Mechanism | API key                           |
| Valid API Key            | `observatory-demo-key`            |

---

## 4. Negative Test: Request Without API Key

### Command

```cmd
cd /d D:\api-security-observatory-

curl http://localhost:8000/health
```

### Verified Response

```text
No API key found in request
```

### Test Result

```text
PASS
```

### Explanation

This confirms that Kong blocks unauthenticated requests before they reach the backend API service.

---

## 5. Positive Test: Request With Valid API Key

### Command

```cmd
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

### Verified Response

```json
{
  "status": "healthy"
}
```

### Test Result

```text
PASS
```

### Explanation

This confirms that Kong allows authenticated requests when the correct API key is supplied.

---

## 6. Authentication Header Used

The valid API key was sent using this header:

```text
apikey: observatory-demo-key
```

---

## 7. What This Confirms

This test confirms that:

```text
Kong API key authentication is enabled.
Unauthenticated requests are blocked.
Authenticated requests are allowed.
The backend API is not directly exposed through this test path.
Kong acts as the security control point in front of the API.
```

---

## 8. Failure Conditions

This test fails if:

```text
A request without an API key reaches the backend API.
A request without an API key returns {"status":"healthy"}.
A valid API key is rejected unexpectedly.
Kong returns "no Route matched" for the protected endpoint.
The API service is unavailable.
```

---

## 9. Troubleshooting Commands

Check running containers:

```cmd
docker compose ps
```

Check Kong logs:

```cmd
docker logs observatory-kong --tail 50
```

Check API logs:

```cmd
docker logs observatory-api --tail 50
```

Restart Kong:

```cmd
docker compose restart kong
```

Restart the full stack:

```cmd
docker compose up -d
```

---

## 10. Evidence to Capture

Recommended evidence file:

```text
10-EVIDENCE-VAULT\api\authentication-test-output.txt
```

Recommended screenshots:

```text
10-EVIDENCE-VAULT\api\authentication-without-api-key.png
10-EVIDENCE-VAULT\api\authentication-with-valid-api-key.png
```

---

## 11. Security Value

Authentication validation is important because APIs should not allow unrestricted access to protected endpoints.

In this project, API key authentication demonstrates a gateway-level access control layer before requests reach the backend Flask API.

---

## 12. Honest Limitations

This project uses a demo API key for local lab validation.

Limitations:

```text
This is not enterprise identity management.
This does not implement OAuth2.
This does not implement JWT authentication.
This does not include user-level authorization.
This validates API key enforcement only in the local Docker lab.
```

---

## 13. Professional Summary

The authentication test confirms that Kong Gateway enforces API key authentication for the API Security Observatory.

Unauthenticated requests are blocked, and authenticated requests using the configured demo API key are allowed through to the backend API service.

