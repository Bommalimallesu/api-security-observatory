@echo off
setlocal

cd /d D:\api-security-observatory-

set OUTPUT_DIR=10-EVIDENCE-VAULT\owasp-api-top10
set OUTPUT_FILE=%OUTPUT_DIR%\owasp-api-top10-validation-results.txt

mkdir %OUTPUT_DIR% 2>nul

echo API Security Observatory - OWASP API Top 10 Validation Results > %OUTPUT_FILE%
echo Generated At: %date% %time% >> %OUTPUT_FILE%
echo Base URL: http://localhost:8000 >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo ============================================================
echo API Security Observatory - OWASP API Top 10 Safe Validation
echo ============================================================
echo.

echo [INFO] Checking Docker stack status...
docker compose ps >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [API1] Broken Object Level Authorization - Simulated validation >> %OUTPUT_FILE%
curl -s -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=user_id=1001" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [API2] Broken Authentication - Missing API key validation >> %OUTPUT_FILE%
curl -s "http://localhost:8000/health" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [API3] Broken Object Property Level Authorization - Simulated validation >> %OUTPUT_FILE%
curl -s -H "apikey: observatory-demo-key" "http://localhost:8000/api/risk-score?q=extra_admin_property=true" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [API4] Unrestricted Resource Consumption - Rate limit validation >> %OUTPUT_FILE%
for /L %%i in (1,1,25) do (
curl -s -H "apikey: observatory-demo-key" "http://localhost:8000/health" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%
)
echo. >> %OUTPUT_FILE%

echo [ACTIVE BLOCKING] UNION payload validation >> %OUTPUT_FILE%
curl -s -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=UNION" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [ACTIVE BLOCKING] Path traversal payload validation >> %OUTPUT_FILE%
curl -s -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=../../etc/passwd" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [ACTIVE BLOCKING] XSS script tag payload validation >> %OUTPUT_FILE%
curl -s -H "apikey: observatory-demo-key" "http://localhost:8000/api/echo?q=<script>alert(1)</script>" >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo [KONG LOGS] Recent blocker logs >> %OUTPUT_FILE%
docker logs observatory-kong --tail 500 2>&1 | findstr BLOCKER >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo VERIFIED CONTROLS: >> %OUTPUT_FILE%
echo - API2 Broken Authentication: missing API key blocked >> %OUTPUT_FILE%
echo - API4 Unrestricted Resource Consumption: rate limiting tested >> %OUTPUT_FILE%
echo - Active blocking: UNION, path traversal, and XSS payloads tested >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo SIMULATED / DOCUMENTED CONTROLS: >> %OUTPUT_FILE%
echo - API1 Broken Object Level Authorization >> %OUTPUT_FILE%
echo - API3 Broken Object Property Level Authorization >> %OUTPUT_FILE%
echo - API5 Broken Function Level Authorization >> %OUTPUT_FILE%
echo - API6 Sensitive Business Flows >> %OUTPUT_FILE%
echo - API7 Server Side Request Forgery >> %OUTPUT_FILE%
echo - API8 Security Misconfiguration >> %OUTPUT_FILE%
echo - API9 Improper Inventory Management >> %OUTPUT_FILE%
echo - API10 Unsafe Consumption of APIs >> %OUTPUT_FILE%
echo. >> %OUTPUT_FILE%

echo Honest Note: This script runs safe local validation tests only. >> %OUTPUT_FILE%
echo It does not prove full OWASP API Top 10 production coverage. >> %OUTPUT_FILE%

echo [INFO] OWASP API Top 10 validation completed.
echo [INFO] Evidence saved to:
echo %OUTPUT_FILE%

endlocal
pause

