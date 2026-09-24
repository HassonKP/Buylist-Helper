# PowerShell script to create a desktop shortcut for BuyList Helper
# Run this once to create the shortcut on your desktop

$DesktopPath = [Environment]::GetFolderPath("Desktop")
$ShortcutPath = "$DesktopPath\BuyList Helper.lnk"
$VBScriptPath = "$PSScriptRoot\run_silent.vbs"
$ProjectRoot = Split-Path -Parent $PSScriptRoot

# Create WScript.Shell COM object
$WshShell = New-Object -ComObject WScript.Shell

# Create the shortcut
$Shortcut = $WshShell.CreateShortcut($ShortcutPath)
$Shortcut.TargetPath = $VBScriptPath
$Shortcut.WorkingDirectory = $ProjectRoot
$Shortcut.Description = "BuyList Helper - Trading Card Inventory Manager"
$Shortcut.IconLocation = "$ProjectRoot\assets\GG.ico"

# Save the shortcut
$Shortcut.Save()

Write-Host "Shortcut created successfully!" -ForegroundColor Green
Write-Host "Location: $ShortcutPath" -ForegroundColor Green
