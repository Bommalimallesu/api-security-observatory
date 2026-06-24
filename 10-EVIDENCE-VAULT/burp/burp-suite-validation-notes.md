# Burp Suite Validation Evidence

This folder contains Burp Suite validation evidence for the API Security Observatory project.

## Scope

Target tested:

- `http://localhost:8000`

This validation was performed only against the local Docker-based lab environment.

## Validation Coverage

Burp Suite was used to manually validate:

- API health check through Kong Gateway
- Normal allowed API request
- SQL injection style payload blocking
- XSS style payload blocking
- Path traversal payload blocking
- Linux passwd access payload blocking
- External download command indicator blocking
- Missing API key behavior
- API risk-score event generation
- Kong BLOCKER log evidence
- API risk-score log evidence

## Expected Results

Malicious payloads sent to `/api/echo` should return:

- `HTTP 403 Forbidden`
- `{"message":"Request blocked by API Security Observatory"}`

Risk-score payloads sent to `/api/risk-score` should generate structured API risk logs containing:

- `event_type`
- `risk_score`
- `risk_level`
- `owasp_categories`

## Important Note

This project is a local portfolio-grade cybersecurity lab. It is not claimed as a production-grade WAF or enterprise SOC platform.