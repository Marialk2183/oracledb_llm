@echo off
echo ========================================
echo   COMPLETE FIX FOR ORACLE CONNECTION
echo ========================================
echo.

REM Check if running as admin
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ⚠️  WARNING: Not running as Administrator!
    echo Please right-click this file and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

echo ✅ Running as Administrator
echo.

REM Step 1: Start Oracle Services
echo [Step 1/4] Starting Oracle Services...
echo.

echo Starting OracleServiceXE...
net start OracleServiceXE 2>nul
if %errorLevel% equ 0 (
    echo ✅ OracleServiceXE started
) else (
    echo ⚠️  OracleServiceXE start failed (may already be running or not installed)
)

timeout /t 3 /nobreak >nul

echo Starting Oracle Listener...
net start OracleOraDB21Home2TNSListener 2>nul
if %errorLevel% equ 0 (
    echo ✅ Oracle Listener started
) else (
    echo ⚠️  Listener start failed (trying Home1...)
    net start OracleOraDB21Home1TNSListener 2>nul
    if %errorLevel% equ 0 (
        echo ✅ Oracle Listener (Home1) started
    )
)

timeout /t 5 /nobreak >nul

echo.
echo [Step 2/4] Checking service status...
sc query OracleServiceXE | findstr STATE
sc query OracleOraDB21Home2TNSListener | findstr STATE
sc query OracleOraDB21Home1TNSListener | findstr STATE

echo.
echo [Step 3/4] Waiting for services to initialize (10 seconds)...
timeout /t 10 /nobreak >nul

echo.
echo [Step 4/4] Testing connection...
echo.

REM Test with XEPDB1 first
echo Testing with service name: XEPDB1
python test_connection.py
if %errorLevel% equ 0 (
    echo.
    echo ✅ SUCCESS! Connection working with XEPDB1
    goto :end
)

echo.
echo ⚠️  XEPDB1 failed, trying XE...
echo.

REM Create temporary test with XE
echo Testing with service name: XE
python -c "import os; os.environ['ORACLE_SERVICE']='XE'; exec(open('test_connection.py').read())" 2>nul
if %errorLevel% equ 0 (
    echo.
    echo ✅ SUCCESS! Connection working with XE
    echo.
    echo ⚠️  Update your .env file: Change ORACLE_SERVICE=XEPDB1 to ORACLE_SERVICE=XE
    goto :end
)

echo.
echo ❌ Both service names failed. Checking .env file...
if not exist .env (
    echo.
    echo ⚠️  .env file not found! Creating template...
    (
        echo ORACLE_HOST=localhost
        echo ORACLE_PORT=1521
        echo ORACLE_SERVICE=XE
        echo ORACLE_USER=SYSTEM
        echo ORACLE_PASSWORD=YOUR_PASSWORD_HERE
        echo.
        echo OPENAI_API_KEY=sk-your-key-here
        echo OPENAI_MODEL=gpt-4
        echo LOG_QUERIES=true
    ) > .env
    echo ✅ Created .env file template
    echo.
    echo ⚠️  IMPORTANT: Edit .env file and set your ORACLE_PASSWORD!
    echo.
)

:end
echo.
echo ========================================
echo   DIAGNOSTIC COMPLETE
echo ========================================
echo.
echo Next steps:
echo 1. If services are running, test again: python test_connection.py
echo 2. If .env was created, edit it and set your password
echo 3. Try different service names: XE or XEPDB1
echo.
pause

