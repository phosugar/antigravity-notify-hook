<#
.SYNOPSIS
    Uninstalls antigravity-notify-hook from Google Antigravity.
#>

$targetDir = "$HOME\.gemini\config\plugins\antigravity-notify-hook"

if (Test-Path $targetDir) {
    Remove-Item $targetDir -Recurse -Force
    Write-Host "[SUCCESS] antigravity-notify-hook has been removed from global plugins." -ForegroundColor Green
} else {
    Write-Host "[INFO] antigravity-notify-hook is not installed in global plugins." -ForegroundColor Yellow
}
