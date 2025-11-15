# Update .env file to use Groq API

Write-Host "Updating .env file for Groq API..." -ForegroundColor Yellow

# Get existing Oracle settings
$oraclePassword = docker exec oracle-xe printenv ORACLE_PWD 2>$null
if (-not $oraclePassword) {
    $oraclePassword = "Oracle123!"
}

Write-Host ""
Write-Host "Enter your Groq API key:" -ForegroundColor Cyan
Write-Host "(You can get it from: https://console.groq.com/)" -ForegroundColor Gray
$groqKey = Read-Host "Groq API Key"

if ([string]::IsNullOrWhiteSpace($groqKey)) {
    Write-Host "⚠️  No API key provided. Using placeholder." -ForegroundColor Yellow
    $groqKey = "your-groq-api-key-here"
}

Write-Host ""
Write-Host "Select Groq model (default: llama-3.1-8b-instant):" -ForegroundColor Cyan
Write-Host "  1. llama-3.1-8b-instant (fastest, recommended)" -ForegroundColor White
Write-Host "  2. llama-3.1-70b-versatile (more powerful)" -ForegroundColor White
Write-Host "  3. mixtral-8x7b-32768" -ForegroundColor White
Write-Host "  4. gemma2-9b-it" -ForegroundColor White
$modelChoice = Read-Host "Choice (1-4, default: 1)"

$modelMap = @{
    "1" = "llama-3.1-8b-instant"
    "2" = "llama-3.1-70b-versatile"
    "3" = "mixtral-8x7b-32768"
    "4" = "gemma2-9b-it"
}

if ($modelMap.ContainsKey($modelChoice)) {
    $groqModel = $modelMap[$modelChoice]
} else {
    $groqModel = "llama-3.1-8b-instant"
}

$envContent = @"
# Oracle Database Configuration (Docker)
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=$oraclePassword

# Groq API Configuration (Primary LLM Provider)
GROQ_API_KEY=$groqKey
GROQ_MODEL=$groqModel

# OpenAI Configuration (Optional - fallback if Groq not available)
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
"@

$envContent | Out-File -FilePath ".env" -Encoding utf8 -NoNewline

Write-Host ""
Write-Host "✅ .env file updated with Groq configuration!" -ForegroundColor Green
Write-Host ""
Write-Host "Configuration:" -ForegroundColor Cyan
Write-Host "  Provider: Groq (will be used preferentially)" -ForegroundColor White
Write-Host "  Model: $groqModel" -ForegroundColor White
Write-Host "  API Key: $($groqKey.Substring(0, [Math]::Min(10, $groqKey.Length)))..." -ForegroundColor White
Write-Host ""
Write-Host "Note: The application will use Groq if available, otherwise fallback to OpenAI." -ForegroundColor Gray
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Test connection: python test_connection.py" -ForegroundColor Cyan
Write-Host "  2. Setup schema: python setup_database.py" -ForegroundColor Cyan
Write-Host "  3. Start backend: python -m uvicorn backend.main:app --reload" -ForegroundColor Cyan

