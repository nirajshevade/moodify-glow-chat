# Moodify-Glow-Chat Backend Setup Script
# Run this script to set up and start the backend

Write-Host "🎭 Moodify-Glow-Chat Backend Setup" -ForegroundColor Cyan
Write-Host "====================================`n" -ForegroundColor Cyan

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found! Please install Python 3.8+ first." -ForegroundColor Red
    exit 1
}

# Navigate to backend directory
Set-Location -Path $PSScriptRoot

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "`n✓ Virtual environment already exists" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`nActivating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
Write-Host "✓ Dependencies installed" -ForegroundColor Green

# Download NLTK data
Write-Host "`nDownloading NLP data..." -ForegroundColor Yellow
python -c "import nltk; nltk.download('brown', quiet=True); nltk.download('punkt', quiet=True)"
Write-Host "✓ NLP data downloaded" -ForegroundColor Green

# Create .env if it doesn't exist
if (-not (Test-Path ".env")) {
    Write-Host "`nCreating .env file..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
    Write-Host "✓ .env file created" -ForegroundColor Green
} else {
    Write-Host "`n✓ .env file already exists" -ForegroundColor Green
}

# Run tests
Write-Host "`nRunning quick tests..." -ForegroundColor Yellow
python quick_test.py

# Ask if user wants to start the server
Write-Host "`n====================================`n" -ForegroundColor Cyan
$response = Read-Host "Start the Flask server now? (Y/n)"

if ($response -eq "" -or $response -eq "Y" -or $response -eq "y") {
    Write-Host "`nStarting Flask server..." -ForegroundColor Yellow
    Write-Host "Server will run at http://localhost:5000" -ForegroundColor Cyan
    Write-Host "Press Ctrl+C to stop the server`n" -ForegroundColor Gray
    python app.py
} else {
    Write-Host "`nSetup complete! To start the server later, run:" -ForegroundColor Green
    Write-Host "  cd backend" -ForegroundColor White
    Write-Host "  .\venv\Scripts\Activate" -ForegroundColor White
    Write-Host "  python app.py`n" -ForegroundColor White
}
