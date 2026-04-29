# PowerShell Build Script for BuyList Helper
# Builds a standalone Windows executable (.exe)

$ErrorActionPreference = "Stop"

Write-Host "`n" -ForegroundColor Green
Write-Host "============================================================================" -ForegroundColor Cyan
Write-Host "  BuyList Helper - Building Executable" -ForegroundColor Cyan
Write-Host "============================================================================" -ForegroundColor Cyan
Write-Host "`n" -ForegroundColor Green

# Check if PyInstaller is installed
try {
    $output = python -m pip show pyinstaller 2>$null
    if (-not $output) { throw "Not installed" }
    Write-Host "[OK] PyInstaller already installed" -ForegroundColor Green
} catch {
    Write-Host "[*] Installing PyInstaller..." -ForegroundColor Yellow
    python -m pip install pyinstaller | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to install PyInstaller" -ForegroundColor Red
        exit 1
    }
    Write-Host "[OK] PyInstaller installed" -ForegroundColor Green
}

# Check for icon
$iconPath = "assets\GG.ico"
$iconFlag = ""
if (Test-Path $iconPath) {
    Write-Host "[OK] Found icon: $iconPath" -ForegroundColor Green
    $iconFlag = "--icon=$iconPath"
} else {
    Write-Host "[WARNING] Icon not found at $iconPath" -ForegroundColor Yellow
}

# Clean previous builds
if (Test-Path "build") {
    Write-Host "[*] Cleaning previous build..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force "build" 2>$null
}

if (Test-Path "dist") {
    Write-Host "[*] Cleaning previous distribution..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force "dist" 2>$null
}

Write-Host "`n[*] Building executable..." -ForegroundColor Yellow
Write-Host "[*] This may take 1-2 minutes...`n" -ForegroundColor Yellow

# Build
$args = @(
    "--onefile",
    "--windowed",
    "--name=BuyList Helper",
    $iconFlag,
    "--distpath=./dist",
    "--workpath=./build",
    "--specpath=.",
    "src/main.py"
)

& python -m PyInstaller $args

if ($LASTEXITCODE -ne 0) {
    Write-Host "`n[ERROR] Build failed!" -ForegroundColor Red
    exit 1
}

Write-Host "`n" -ForegroundColor Green
Write-Host "============================================================================" -ForegroundColor Green
Write-Host "  BUILD COMPLETE!" -ForegroundColor Green
Write-Host "============================================================================" -ForegroundColor Green
Write-Host "`n" -ForegroundColor Green

$exePath = "dist\BuyList Helper.exe"
Write-Host "[OK] Executable created: $exePath" -ForegroundColor Green
Write-Host "`n" -ForegroundColor Green
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "  1. Test the executable: $exePath" -ForegroundColor White
Write-Host "  2. Create a distribution folder" -ForegroundColor White
Write-Host "  3. Copy the .exe to distribution folder" -ForegroundColor White
Write-Host "  4. Include INSTALLATION_GUIDE.txt" -ForegroundColor White
Write-Host "  5. Share with users!" -ForegroundColor White
Write-Host "`n" -ForegroundColor Green
