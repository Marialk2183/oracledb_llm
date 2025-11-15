@echo off
echo ========================================
echo   Stop Everything
echo ========================================
echo.

echo Stopping Oracle container...
docker stop oracle-xe >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ✅ Oracle container stopped
) else (
    echo ℹ️  Oracle container was already stopped
)

echo.
echo ========================================
echo   ✅ Stopped
echo ========================================
echo.
echo Note: Your data is saved and will persist.
echo Next time, just run: start_everything.bat
echo.
pause

