<#
.SYNOPSIS
    Installs antigravity-notify-hook into Google Antigravity globally.
.DESCRIPTION
    Copies the plugin files into ~/.gemini/config/plugins/antigravity-notify-hook
    and verifies the installation.
#>

$ErrorActionPreference = "Stop"

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  Antigravity Notify Hook - Installer    " -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

$targetDir = "$HOME\.gemini\config\plugins\antigravity-notify-hook"
$sourceDir = $PSScriptRoot

Write-Host "`n[1/3] Creating global plugin directory..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "$targetDir\scripts" | Out-Null

Write-Host "[2/3] Copying plugin files..." -ForegroundColor Yellow
Copy-Item "$sourceDir\plugin.json" "$targetDir\plugin.json" -Force
Copy-Item "$sourceDir\hooks.json" "$targetDir\hooks.json" -Force
Copy-Item "$sourceDir\scripts\*" "$targetDir\scripts\" -Recurse -Force

Write-Host "[3/3] Testing notification..." -ForegroundColor Yellow
try {
    python "$targetDir\scripts\notify_hook.py" --event test | Out-Null
    Write-Host "`n[SUCCESS] Antigravity Notify Hook has been installed globally!" -ForegroundColor Green
    Write-Host "Restart or continue using Antigravity in any workspace.`n" -ForegroundColor Green
} catch {
    Write-Host "`n[WARNING] Files copied, but python test failed. Please verify Python is on PATH." -ForegroundColor Yellow
}
