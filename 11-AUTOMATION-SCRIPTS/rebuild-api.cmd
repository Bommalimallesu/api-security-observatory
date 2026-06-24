@echo off
setlocal

cd /d D:\api-security-observatory-

echo ============================================================
echo API Security Observatory - Rebuild API Service
echo ============================================================
echo.

echo [INFO] Rebuilding API Docker image...
docker compose build api

echo.
echo [INFO] Restarting API container...
docker compose up -d api

echo.
echo [INFO] Waiting for API to initialize...
timeout /t 5 /nobreak > nul

echo.
echo [INFO] Current container status:
docker compose ps

echo.
echo [INFO] Testing API health through Kong:
curl -H "apikey: observatory-demo-key" http://localhost:8000/health

echo.
echo ============================================================
echo API rebuild completed.
echo ============================================================

endlocal
pause

