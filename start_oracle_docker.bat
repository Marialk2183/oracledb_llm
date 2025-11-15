@echo off
echo ========================================
echo   Start Oracle Docker Container
echo ========================================
echo.

REM Check if container exists
docker ps -a --filter "name=oracle-xe" --format "{{.Names}}" | findstr "oracle-xe" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo Container exists. Checking status...
    docker ps --filter "name=oracle-xe" --format "{{.Names}}" | findstr "oracle-xe" >nul 2>&1
    if %ERRORLEVEL% EQU 0 (
        echo ✅ Oracle container is already RUNNING!
        echo.
        echo Checking if database is ready...
        timeout /t 3 /nobreak >nul
        docker logs oracle-xe --tail 5 | findstr "READY" >nul 2>&1
        if %ERRORLEVEL% EQU 0 (
            echo ✅ Database is ready!
        ) else (
            echo ⏳ Database is still initializing...
            echo    Check logs: docker logs -f oracle-xe
        )
    ) else (
        echo Starting existing container...
        docker start oracle-xe
        if %ERRORLEVEL% EQU 0 (
            echo ✅ Container started!
            echo.
            echo ⏳ Waiting for database to initialize...
            echo    This may take a few minutes. Check logs with:
            echo    docker logs -f oracle-xe
        ) else (
            echo ❌ Failed to start container
        )
    )
) else (
    echo ⚠️  Container 'oracle-xe' does not exist!
    echo.
    echo Creating new container...
    echo.
    echo This will:
    echo   - Create Oracle container
    echo   - Set password to: Oracle123!
    echo   - Expose port 1521
    echo   - Take 10-15 minutes to initialize (first time)
    echo.
    pause
    
    docker run -d --name oracle-xe ^
      -p 1521:1521 ^
      -p 5500:5500 ^
      -e ORACLE_PWD=Oracle123! ^
      container-registry.oracle.com/database/express:latest
    
    if %ERRORLEVEL% EQU 0 (
        echo ✅ Container created and started!
        echo.
        echo ⏳ Initializing database (this takes 10-15 minutes)...
        echo    You can check progress with:
        echo    docker logs -f oracle-xe
        echo.
        echo ⚠️  IMPORTANT: Update your .env file:
        echo    ORACLE_PASSWORD=Oracle123!
    ) else (
        echo ❌ Failed to create container
        echo.
        echo Check:
        echo   - Docker Desktop is running
        echo   - Port 1521 is not in use
    )
)

echo.
echo ========================================
echo   Next Steps
echo ========================================
echo.
echo 1. Wait for database to be ready (check logs)
echo 2. Update .env file with password: Oracle123!
echo 3. Test: python test_connection.py
echo 4. Setup schema: python setup_database.py
echo.
pause

