@echo off
echo ========================================
echo   Start Everything (Docker + App)
echo ========================================
echo.

REM Check if Docker is running
docker ps >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ⚠️  Docker Desktop is not running!
    echo Starting Docker Desktop...
    start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
    echo.
    echo Waiting 15 seconds for Docker to start...
    timeout /t 15 /nobreak >nul
    
    REM Check again
    docker ps >nul 2>&1
    if %ERRORLEVEL% neq 0 (
        echo ❌ Docker Desktop failed to start
        echo Please start Docker Desktop manually and try again
        pause
        exit /b 1
    )
    echo ✅ Docker Desktop is running
) else (
    echo ✅ Docker Desktop is already running
)

echo.
echo Starting Oracle container...
docker start oracle-xe >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo ✅ Oracle container started
) else (
    echo ⚠️  Oracle container might already be running
)

echo.
echo Waiting 10 seconds for database to initialize...
timeout /t 10 /nobreak >nul

REM Check if database is ready
docker logs oracle-xe --tail 5 2>nul | findstr "READY" >nul
if %ERRORLEVEL% equ 0 (
    echo ✅ Database is ready!
) else (
    echo ⏳ Database is still initializing...
    echo    Check status: docker logs -f oracle-xe
)

echo.
echo ========================================
echo   Starting Application
echo ========================================
echo.

echo Starting backend server...
start "Backend Server" cmd /k "python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak >nul

echo Starting frontend...
start "Frontend (Streamlit)" cmd /k "streamlit run frontend/app.py"

echo.
echo ========================================
echo   ✅ Everything is Starting!
echo ========================================
echo.
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Frontend: http://localhost:8501
echo.
echo Close this window after everything starts.
echo.
pause

