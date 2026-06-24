# OWASP API Top 10 Evidence Notes

## Evidence File

owasp-api-top10-validation-results.txt

## Validation Type

Safe local validation against the API Security Observatory Docker lab.

## Confirmed Evidence

The generated validation output confirms:

- Docker stack was running during validation
- API2 Broken Authentication was tested through missing API key validation
- API4 Unrestricted Resource Consumption was tested through rate limiting
- Active blocking was tested for:
  - UNION payload
  - Path traversal payload
  - XSS script tag payload

## Important Observation

During the OWASP validation run, the rate limit control was triggered.

Because of this, some later validation sections returned:

```text
API rate limit exceeded
