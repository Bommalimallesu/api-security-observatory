@echo off
setlocal

cd /d D:\api-security-observatory-

echo ============================================================
echo API Security Observatory - Stop Stack
echo ============================================================
echo.

echo [INFO] Current container status before stopping:
docker compose ps

echo.
echo [INFO] Stopping Docker Compose stack...
docker compose down

echo.
echo [INFO] Current container status after stopping:
docker compose ps

echo.
echo ============================================================
echo Stack stopped successfully.
echo ============================================================

endlocal
pause
