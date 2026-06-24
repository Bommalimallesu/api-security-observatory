@echo off
setlocal

cd /d D:\api-security-observatory-

echo ============================================================
echo API Security Observatory - Rate Limit Test
echo ============================================================
echo.

echo [INFO] Target:
echo http://localhost:8000/health
echo.

echo [INFO] Sending repeated authenticated requests...
echo [INFO] Expected result: first requests should return healthy, later requests may return rate limit exceeded.
echo.

for /L %%i in (1,1,30) do (
echo ------------------------------
echo Request %%i
curl -H "apikey: observatory-demo-key" http://localhost:8000/health
echo.
)

echo.
echo ============================================================
echo Rate limit test completed.
echo ============================================================
echo.
echo [INFO] Evidence meaning:
echo If output contains "API rate limit exceeded", rate limiting is working.
echo ============================================================

endlocal
pause

