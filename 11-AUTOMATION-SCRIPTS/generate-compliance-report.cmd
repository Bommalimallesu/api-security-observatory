@echo off
setlocal

echo ============================================================
echo API Security Observatory - Compliance Report Generator
echo ============================================================
echo.

cd /d C:\api-security-observatory

echo [INFO] Checking Python installation...
python --version >nul 2>&1

if errorlevel 1 (
    echo [ERROR] Python is not installed or not added to PATH.
    echo [ACTION] Install Python or enable "Add Python to PATH".
    echo.
    pause
    exit /b 1
)

echo [OK] Python found.
echo.

echo [INFO] Checking report generator file...

if not exist "09-COMPLIANCE-REPORTING\generate_report.py" (
    echo [ERROR] generate_report.py not found.
    echo [EXPECTED PATH] 09-COMPLIANCE-REPORTING\generate_report.py
    echo.
    pause
    exit /b 1
)

echo [OK] Report generator found.
echo.

echo [INFO] Running compliance report generator...
python "09-COMPLIANCE-REPORTING\generate_report.py"

echo.
echo [INFO] Checking generated report files...

if exist "09-COMPLIANCE-REPORTING\security-report.txt" (
    echo [OK] security-report.txt generated.
) else (
    echo [WARNING] security-report.txt not found.
)

if exist "09-COMPLIANCE-REPORTING\security-report.csv" (
    echo [OK] security-report.csv generated.
) else (
    echo [WARNING] security-report.csv not found.
)

echo.
echo ============================================================
echo Compliance report generation completed.
echo ============================================================
echo.
pause
endlocal
