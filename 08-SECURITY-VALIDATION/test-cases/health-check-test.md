# Health Check Test

## 1. Test Case Name

```text
Health Check Validation
```

---

## 2. Purpose

This test verifies that the API Security Observatory backend service is reachable through Kong Gateway when a valid API key is provided.

The `/health` endpoint is used as the basic availability test for the protected API.

---

## 3. Test Scope

| Field                   | Value                          |
| ----------------------- | ------------------------------ |
| Test Type               | Functional API validation      |
| Gateway                 | Kong API Gateway               |
| Backend                 | Flask API                      |
| Endpoint                | `/health`                      |
| Method                  | GET                            |
| Authentication Required | Yes                            |
| API Key Header          | `apikey: observatory-demo-key` |

---

## 4. Test Command

Run this from Windows Command Prompt:

```cmd
cd /d D:\api-security-observatory-

curl -H "apikey: observatory-demo-key" http://localhost:8000/health
```

---

## 5. Expected Response

```json
{
  "status": "healthy"
}
```

---

## 6. Verified Result

The `/health` endpoint returned:

```json
{
  "status": "healthy"
}
```

---

## 7. Test Status

```text
PASS
```

---

## 8. What This Confirms

This test confirms that:

```text
Kong Gateway is reachable on localhost:8000.
The API key is accepted.
Kong routes the request to the Flask API service.
The backend API service is running.
The /health endpoint responds successfully.
```

---

## 9. Failure Conditions

This test fails if:

```text
The API returns no response.
The API returns 401/403 with a valid API key.
Kong returns no route matched.
Docker containers are stopped.
The backend Flask API is unavailable.
The API key is missing or incorrect.
```

---

## 10. Troubleshooting Commands

Check Docker containers:

```cmd
docker compose ps
```

Restart the stack:

```cmd
docker compose up -d
```

Check API logs:

```cmd
docker logs observatory-api --tail 50
```

Check Kong logs:

```cmd
docker logs observatory-kong --tail 50
```

---

## 11. Evidence to Capture

Recommended evidence file:

```text
10-EVIDENCE-VAULT\api\health-check-test-output.txt
```

Recommended screenshot:

```text
10-EVIDENCE-VAULT\api\health-check-test.png
```

---

## 12. Professional Summary

The health check test validates that the protected API is reachable through Kong Gateway using the configured demo API key.

This is the baseline test for confirming that the API Security Observatory stack is running correctly before performing deeper security validation.

