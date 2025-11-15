# AI-Powered Oracle SQL Assistant - Auto Start Script
# This script automatically starts everything needed to run the project

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Starting Oracle SQL Assistant" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check Docker
Write-Host "[Step 1/7] Checking Docker..." -ForegroundColor Yellow
try {
    docker ps | Out-Null
    Write-Host "✅ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "⚠️  Docker is not running. Starting Docker Desktop..." -ForegroundColor Yellow
    Start-Process "C:\Program Files\Docker\Docker\Docker Desktop.exe" -ErrorAction SilentlyContinue
    Write-Host "⏳ Waiting 30 seconds for Docker to start..." -ForegroundColor Yellow
    Start-Sleep -Seconds 30
    
    # Check again
    $retries = 0
    while ($retries -lt 10) {
        try {
            docker ps | Out-Null
            Write-Host "✅ Docker is now running" -ForegroundColor Green
            break
        } catch {
            $retries++
            if ($retries -ge 10) {
                Write-Host "❌ Docker failed to start. Please start Docker Desktop manually." -ForegroundColor Red
                exit 1
            }
            Start-Sleep -Seconds 3
        }
    }
}

# Step 2: Check Oracle Container
Write-Host ""
Write-Host "[Step 2/7] Checking Oracle container..." -ForegroundColor Yellow
$containerExists = docker ps -a --filter "name=oracle-xe" --format "{{.Names}}" 2>$null

if ($containerExists -eq "oracle-xe") {
    $containerRunning = docker ps --filter "name=oracle-xe" --format "{{.Names}}" 2>$null
    if ($containerRunning -eq "oracle-xe") {
        Write-Host "✅ Oracle container is already running" -ForegroundColor Green
    } else {
        Write-Host "⏳ Starting Oracle container..." -ForegroundColor Yellow
        docker start oracle-xe | Out-Null
        Write-Host "✅ Oracle container started" -ForegroundColor Green
    }
} else {
    Write-Host "⚠️  Oracle container doesn't exist. Creating it..." -ForegroundColor Yellow
    Write-Host "   This will take 10-15 minutes on first run..." -ForegroundColor Yellow
    Write-Host "   Password will be set to: Oracle123!" -ForegroundColor Yellow
    Write-Host ""
    
    $password = "Oracle123!"
    
    docker run -d --name oracle-xe `
        -p 1521:1521 `
        -p 5500:5500 `
        -e ORACLE_PWD=$password `
        container-registry.oracle.com/database/express:latest 2>&1 | Out-Null
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Oracle container created and starting..." -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to create container. You may need to:" -ForegroundColor Red
        Write-Host "   1. Login to Oracle registry: docker login container-registry.oracle.com" -ForegroundColor Yellow
        Write-Host "   2. Pull the image: docker pull container-registry.oracle.com/database/express:latest" -ForegroundColor Yellow
        exit 1
    }
}

# Step 3: Wait for Database
Write-Host ""
Write-Host "[Step 3/7] Waiting for database to be ready..." -ForegroundColor Yellow
$maxWait = 300  # 5 minutes
$waited = 0
$checkInterval = 10
$isReady = $false

while ($waited -lt $maxWait -and -not $isReady) {
    Start-Sleep -Seconds $checkInterval
    $waited += $checkInterval
    $logs = docker logs oracle-xe --tail 20 2>$null
    
    if ($logs -match "DATABASE IS READY" -or $logs -match "READY TO USE") {
        Write-Host "✅ Database is ready!" -ForegroundColor Green
        $isReady = $true
        break
    }
    
    $minutes = [math]::Floor($waited / 60)
    $seconds = $waited % 60
    Write-Host "   Waiting... ($minutes min $seconds sec) - Check logs: docker logs -f oracle-xe" -ForegroundColor Gray
}

if (-not $isReady) {
    Write-Host "⚠️  Database may still be initializing. Continuing anyway..." -ForegroundColor Yellow
    Write-Host "   You can check logs with: docker logs -f oracle-xe" -ForegroundColor Yellow
}

# Step 4: Check/Create .env file
Write-Host ""
Write-Host "[Step 4/7] Checking .env file..." -ForegroundColor Yellow
if (-not (Test-Path ".env")) {
    Write-Host "⚠️  .env file not found. Creating it..." -ForegroundColor Yellow
    
    $envContent = @"
# Oracle Database Configuration (Docker)
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=Oracle123!

# OpenAI Configuration (Update with your key)
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
"@
    
    $envContent | Out-File -FilePath ".env" -Encoding utf8 -NoNewline
    Write-Host "✅ .env file created with default values" -ForegroundColor Green
    Write-Host "   ⚠️  IMPORTANT: Update OPENAI_API_KEY in .env file!" -ForegroundColor Yellow
} else {
    Write-Host "✅ .env file exists" -ForegroundColor Green
}

# Step 5: Test Database Connection
Write-Host ""
Write-Host "[Step 5/7] Testing database connection..." -ForegroundColor Yellow
try {
    python test_connection.py 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Database connection successful!" -ForegroundColor Green
    } else {
        Write-Host "⚠️  Database connection test failed, but continuing..." -ForegroundColor Yellow
    }
} catch {
    Write-Host "⚠️  Could not test connection, but continuing..." -ForegroundColor Yellow
}

# Step 6: Start Backend
Write-Host ""
Write-Host "[Step 6/7] Starting backend server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000"
Start-Sleep -Seconds 3
Write-Host "✅ Backend server starting in new window" -ForegroundColor Green
Write-Host "   Backend API: http://localhost:8000" -ForegroundColor Cyan
Write-Host "   API Docs: http://localhost:8000/docs" -ForegroundColor Cyan

# Step 7: Start Frontend
Write-Host ""
Write-Host "[Step 7/7] Starting frontend..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; streamlit run frontend/app.py"
Start-Sleep -Seconds 3
Write-Host "✅ Frontend starting in new window" -ForegroundColor Green
Write-Host "   Frontend: http://localhost:8501" -ForegroundColor Cyan

# Summary
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ✅ Everything is Starting!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Services:" -ForegroundColor Yellow
Write-Host "  • Oracle Database: Running in Docker" -ForegroundColor White
Write-Host "  • Backend API: http://localhost:8000" -ForegroundColor White
Write-Host "  • Frontend UI: http://localhost:8501" -ForegroundColor White
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Wait for backend to fully start (check new window)" -ForegroundColor White
Write-Host "  2. Open browser to http://localhost:8501" -ForegroundColor White
Write-Host "  3. If database needs schema, run: python setup_database.py" -ForegroundColor White
Write-Host ""
Write-Host "Useful Commands:" -ForegroundColor Yellow
Write-Host "  • View Oracle logs: docker logs -f oracle-xe" -ForegroundColor Cyan
Write-Host "  • Stop Oracle: docker stop oracle-xe" -ForegroundColor Cyan
Write-Host "  • Test connection: python test_connection.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to exit this window (services will keep running)..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")


