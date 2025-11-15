# Oracle Docker Setup Script
# Run this to set up Oracle in Docker

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Oracle Docker Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check if image exists
Write-Host "[Step 1/5] Checking for Oracle image..." -ForegroundColor Yellow
$imageExists = docker images container-registry.oracle.com/database/express:latest --format "{{.Repository}}:{{.Tag}}" 2>$null

if ($imageExists) {
    Write-Host "✅ Oracle image found!" -ForegroundColor Green
} else {
    Write-Host "⚠️  Oracle image not found. You need to:" -ForegroundColor Yellow
    Write-Host "   1. Login to Oracle Container Registry:" -ForegroundColor Yellow
    Write-Host "      docker login container-registry.oracle.com" -ForegroundColor Cyan
    Write-Host "   2. Pull the image:" -ForegroundColor Yellow
    Write-Host "      docker pull container-registry.oracle.com/database/express:latest" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "   Note: You need a free Oracle account at:" -ForegroundColor Yellow
    Write-Host "   https://profile.oracle.com/myprofile/account/create-account.jsp" -ForegroundColor Cyan
    Write-Host ""
    $continue = Read-Host "Press Enter to continue (or Ctrl+C to exit and pull image first)"
}

# Step 2: Check if container already exists
Write-Host ""
Write-Host "[Step 2/5] Checking for existing container..." -ForegroundColor Yellow
$containerExists = docker ps -a --filter "name=oracle-xe" --format "{{.Names}}" 2>$null

if ($containerExists -eq "oracle-xe") {
    $containerStatus = docker ps -a --filter "name=oracle-xe" --format "{{.Status}}" 2>$null
    Write-Host "⚠️  Container 'oracle-xe' already exists!" -ForegroundColor Yellow
    Write-Host "   Status: $containerStatus" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Options:" -ForegroundColor Yellow
    Write-Host "  1. Remove and recreate (recommended if first time)" -ForegroundColor Yellow
    Write-Host "  2. Start existing container" -ForegroundColor Yellow
    Write-Host "  3. Exit" -ForegroundColor Yellow
    $choice = Read-Host "Enter choice (1/2/3)"
    
    if ($choice -eq "1") {
        Write-Host "Removing existing container..." -ForegroundColor Yellow
        docker stop oracle-xe 2>$null
        docker rm oracle-xe 2>$null
        Write-Host "✅ Container removed" -ForegroundColor Green
    } elseif ($choice -eq "2") {
        Write-Host "Starting existing container..." -ForegroundColor Yellow
        docker start oracle-xe
        Write-Host "✅ Container started" -ForegroundColor Green
        Write-Host ""
        Write-Host "Checking if database is ready..." -ForegroundColor Yellow
        Start-Sleep -Seconds 5
        $logs = docker logs oracle-xe --tail 20 2>$null
        if ($logs -match "DATABASE IS READY") {
            Write-Host "✅ Database is ready!" -ForegroundColor Green
        } else {
            Write-Host "⏳ Database is still initializing. Check logs with:" -ForegroundColor Yellow
            Write-Host "   docker logs -f oracle-xe" -ForegroundColor Cyan
        }
        exit
    } else {
        exit
    }
}

# Step 3: Set password
Write-Host ""
Write-Host "[Step 3/5] Setting up Oracle password..." -ForegroundColor Yellow
$defaultPassword = "Oracle123!"
Write-Host "Enter password for SYSTEM user (or press Enter for default: $defaultPassword)" -ForegroundColor Yellow
$password = Read-Host "Password"
if ([string]::IsNullOrWhiteSpace($password)) {
    $password = $defaultPassword
}
Write-Host "✅ Password set: $password" -ForegroundColor Green

# Step 4: Run container
Write-Host ""
Write-Host "[Step 4/5] Starting Oracle container..." -ForegroundColor Yellow
Write-Host "This will take 10-15 minutes on first run..." -ForegroundColor Yellow
Write-Host ""

docker run -d --name oracle-xe `
    -p 1521:1521 `
    -p 5500:5500 `
    -e ORACLE_PWD=$password `
    container-registry.oracle.com/database/express:latest

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Container started!" -ForegroundColor Green
    Write-Host ""
    Write-Host "⏳ Waiting for database initialization..." -ForegroundColor Yellow
    Write-Host "   This takes 10-15 minutes on first run." -ForegroundColor Yellow
    Write-Host "   You can check progress with: docker logs -f oracle-xe" -ForegroundColor Cyan
    Write-Host ""
    
    # Wait and check logs
    $maxWait = 900  # 15 minutes
    $waited = 0
    $checkInterval = 30  # Check every 30 seconds
    
    while ($waited -lt $maxWait) {
        Start-Sleep -Seconds $checkInterval
        $waited += $checkInterval
        $logs = docker logs oracle-xe --tail 10 2>$null
        
        if ($logs -match "DATABASE IS READY") {
            Write-Host "✅ DATABASE IS READY!" -ForegroundColor Green
            break
        }
        
        $minutes = [math]::Floor($waited / 60)
        $seconds = $waited % 60
        Write-Host "   Waiting... ($minutes min $seconds sec)" -ForegroundColor Gray
    }
    
    if ($waited -ge $maxWait) {
        Write-Host ""
        Write-Host "⚠️  Timeout waiting for database. Check logs:" -ForegroundColor Yellow
        Write-Host "   docker logs oracle-xe" -ForegroundColor Cyan
    }
} else {
    Write-Host "❌ Failed to start container!" -ForegroundColor Red
    Write-Host "Check if:" -ForegroundColor Yellow
    Write-Host "  1. Docker Desktop is running" -ForegroundColor Yellow
    Write-Host "  2. Port 1521 is not in use" -ForegroundColor Yellow
    Write-Host "  3. Oracle image is pulled" -ForegroundColor Yellow
    exit 1
}

# Step 5: Update .env file
Write-Host ""
Write-Host "[Step 5/5] Updating .env file..." -ForegroundColor Yellow

$envContent = @"
# Oracle Database Configuration (Docker)
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=$password

# OpenAI Configuration
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
"@

$envContent | Out-File -FilePath ".env" -Encoding utf8 -NoNewline
Write-Host "✅ .env file updated!" -ForegroundColor Green
Write-Host ""

# Summary
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Your Oracle database is running in Docker!" -ForegroundColor Green
Write-Host ""
Write-Host "Connection Details:" -ForegroundColor Yellow
Write-Host "  Host: localhost" -ForegroundColor White
Write-Host "  Port: 1521" -ForegroundColor White
Write-Host "  Service: XEPDB1" -ForegroundColor White
Write-Host "  User: SYSTEM" -ForegroundColor White
Write-Host "  Password: $password" -ForegroundColor White
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Test connection: python test_connection.py" -ForegroundColor Cyan
Write-Host "  2. Setup database schema: python setup_database.py" -ForegroundColor Cyan
Write-Host "  3. Start backend: python -m uvicorn backend.main:app --reload" -ForegroundColor Cyan
Write-Host "  4. Start frontend: streamlit run frontend/app.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "Useful Commands:" -ForegroundColor Yellow
Write-Host "  View logs: docker logs -f oracle-xe" -ForegroundColor Cyan
Write-Host "  Stop: docker stop oracle-xe" -ForegroundColor Cyan
Write-Host "  Start: docker start oracle-xe" -ForegroundColor Cyan
Write-Host "  Remove: docker rm -f oracle-xe" -ForegroundColor Cyan
Write-Host ""

