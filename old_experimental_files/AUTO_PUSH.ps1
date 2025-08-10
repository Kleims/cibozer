# Automated GitHub Push Script
Write-Host "=== AUTOMATED GITHUB PUSH ===" -ForegroundColor Green
Write-Host ""

# Try multiple push strategies
Write-Host "Attempting push to production branch..." -ForegroundColor Yellow

# Strategy 1: Push to production branch
git push origin main:production --force 2>&1 | Out-String

if ($LASTEXITCODE -eq 0) {
    Write-Host "SUCCESS! Pushed to production branch" -ForegroundColor Green
    Write-Host "Visit: https://github.com/Kleims/cibozer/tree/production" -ForegroundColor Cyan
    exit 0
}

# Strategy 2: Push to deploy branch
Write-Host "Trying deploy branch..." -ForegroundColor Yellow
git push origin main:deploy --force 2>&1 | Out-String

if ($LASTEXITCODE -eq 0) {
    Write-Host "SUCCESS! Pushed to deploy branch" -ForegroundColor Green
    Write-Host "Visit: https://github.com/Kleims/cibozer/tree/deploy" -ForegroundColor Cyan
    exit 0
}

# Strategy 3: Push to timestamped branch
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$branchName = "release-$timestamp"
Write-Host "Trying timestamped branch: $branchName..." -ForegroundColor Yellow
git push origin main:$branchName --force 2>&1 | Out-String

if ($LASTEXITCODE -eq 0) {
    Write-Host "SUCCESS! Pushed to $branchName" -ForegroundColor Green
    Write-Host "Visit: https://github.com/Kleims/cibozer/tree/$branchName" -ForegroundColor Cyan
    exit 0
}

Write-Host ""
Write-Host "All automated attempts failed." -ForegroundColor Red
Write-Host "Opening manual upload instructions..." -ForegroundColor Yellow
Start-Process "https://github.com/Kleims/cibozer/upload/main"