@echo off
echo Starting Oracle Services...
echo.
echo This requires Administrator privileges!
echo.

REM Start Oracle Database Service
echo Starting OracleServiceXE...
net start OracleServiceXE
if %ERRORLEVEL% EQU 0 (
    echo ✅ OracleServiceXE started successfully
) else (
    echo ⚠️  Could not start OracleServiceXE (may need admin rights or service may not exist)
)

timeout /t 3 /nobreak >nul

REM Start Oracle Listener
echo Starting OracleOraDB21Home2TNSListener...
net start OracleOraDB21Home2TNSListener
if %ERRORLEVEL% EQU 0 (
    echo ✅ Oracle Listener started successfully
) else (
    echo ⚠️  Could not start Oracle Listener (may need admin rights)
)

echo.
echo Waiting 5 seconds for services to initialize...
timeout /t 5 /nobreak >nul

echo.
echo Checking service status...
sc query OracleServiceXE | findstr STATE
sc query OracleOraDB21Home2TNSListener | findstr STATE

echo.
echo ✅ Done! Try running: python test_connection.py
pause

