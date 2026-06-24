@echo off
setlocal

cd /d D:\api-security-observatory-

echo ============================================================
echo API Security Observatory - Start Stack
echo ============================================================
echo.

echo [INFO] Starting Docker Compose stack...
docker compose up -d

echo.
echo [INFO] Waiting for services to initialize...
timeout /t 10 /nobreak > nul

echo.
echo [INFO] Current container status:
docker compose ps

echo.
echo ============================================================
echo Service URLs
echo ============================================================
echo Kong Gateway:     http://localhost:8000
echo Kong Admin API:   http://localhost:8001
echo Grafana:          http://localhost:3000
echo Prometheus:       http://localhost:9090
echo Loki:             http://localhost:3100
echo ============================================================

echo.
echo [INFO] Health check through Kong:
curl -H "apikey: observatory-demo-key" http://localhost:8000/health

echo.
echo ============================================================
echo Stack startup completed.
echo ============================================================

endlocal
pause
