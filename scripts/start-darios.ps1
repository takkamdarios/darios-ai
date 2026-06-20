# DARIOS AI — Windows launcher
# Starts Docker services, backend API, and desktop UI

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

Write-Host "DARIOS AI — Clear the mist." -ForegroundColor Cyan

# Docker services (optional — continue if Docker unavailable)
Write-Host "`nStarting Docker services..."
try {
    docker compose -f docker/docker-compose.yml up -d 2>$null
} catch {
    Write-Host "Docker not running — continuing with local mode." -ForegroundColor Yellow
}

# Backend
Write-Host "`nStarting backend on http://localhost:8000 ..."
$backendJob = Start-Job -ScriptBlock {
    Set-Location $using:Root
    Set-Location backend
    if (-not (Test-Path ".venv")) {
        python -m venv .venv
        .\.venv\Scripts\Activate.ps1
        pip install -q -r requirements.txt
    } else {
        .\.venv\Scripts\Activate.ps1
    }
    uvicorn app.main:app --host 0.0.0.0 --port 8000
}

Start-Sleep -Seconds 3

# Frontend
Write-Host "Starting desktop UI on http://localhost:5173 ..."
Set-Location "$Root\desktop"
if (-not (Test-Path "node_modules")) {
    npm install
}
Start-Process "http://localhost:5173"
npm run dev

# Cleanup on exit
Stop-Job $backendJob -ErrorAction SilentlyContinue
Remove-Job $backendJob -ErrorAction SilentlyContinue
