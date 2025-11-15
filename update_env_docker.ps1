# Update .env file with Docker Oracle password

$password = docker exec oracle-xe printenv ORACLE_PWD 2>$null

if ($password) {
    Write-Host "Found Oracle password from Docker container" -ForegroundColor Green
    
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
    Write-Host "✅ .env file updated with password!" -ForegroundColor Green
} else {
    Write-Host "⚠️  Could not get password from container" -ForegroundColor Yellow
    Write-Host "Using default password: Oracle123!" -ForegroundColor Yellow
    
    $envContent = @"
# Oracle Database Configuration (Docker)
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=Oracle123!

# OpenAI Configuration
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
"@
    
    $envContent | Out-File -FilePath ".env" -Encoding utf8 -NoNewline
    Write-Host "✅ .env file created with default password" -ForegroundColor Green
    Write-Host "⚠️  If connection fails, check the actual password in Docker logs" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "  1. Edit .env and add your OPENAI_API_KEY" -ForegroundColor White
Write-Host "  2. Test: python test_connection.py" -ForegroundColor White
Write-Host "  3. Setup schema: python setup_database.py" -ForegroundColor White

