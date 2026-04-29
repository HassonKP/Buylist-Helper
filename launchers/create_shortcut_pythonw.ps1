# PowerShell script to create desktop shortcut using pythonw.exe (no console window)
# This is the most reliable method for hiding the console on Windows

$DesktopPath = [Environment]::GetFolderPath("Desktop")
$ShortcutPath = "$DesktopPath\BuyList Helper.lnk"

# Get the Python installation path
$PythonPath = (Get-Command python.exe -ErrorAction SilentlyContinue).Source
if (-not $PythonPath) {
    Write-Host "Python not found in PATH!" -ForegroundColor Red
    exit 1
}

# Find pythonw.exe (windowless version) in same directory as python.exe
$PythonDir = Split-Path -Parent $PythonPath
$PythonwPath = Join-Path $PythonDir "pythonw.exe"

if (-not (Test-Path $PythonwPath)) {
    Write-Host "Warning: pythonw.exe not found at $PythonwPath" -ForegroundColor Yellow
    Write-Host "Falling back to standard python.exe" -ForegroundColor Yellow
    $PythonwPath = $PythonPath
}

$ParentDir = Split-Path -Parent $PSScriptRoot
$SrcDir = Join-Path $ParentDir "src"
$MainPyPath = Join-Path $SrcDir "main.py"
$AssetsDir = Join-Path $ParentDir "assets"
$IconPath = Join-Path $AssetsDir "GG.ico"

# Create WScript.Shell COM object
$WshShell = New-Object -ComObject WScript.Shell

# Create the shortcut
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $PythonwPath
$Shortcut.Arguments = "`"$MainPyPath`""
$Shortcut.WorkingDirectory = $ParentDir
$Shortcut.Description = "BuyList Helper - Trading Card Inventory Manager"
$Shortcut.IconLocation = $IconPath
$Shortcut.WindowStyle = 7  # Minimized

# Save the shortcut
$Shortcut.Save()

Write-Host "Shortcut created successfully!" -ForegroundColor Green
Write-Host "Python executable: $PythonwPath" -ForegroundColor Cyan
Write-Host "Location: $ShortcutPath" -ForegroundColor Green
