# PowerShell script to push to GitHub with token
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "GITHUB PUSH HELPER" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Prompt for GitHub username
$username = Read-Host "Enter your GitHub username (Kleims)"
if ([string]::IsNullOrWhiteSpace($username)) {
    $username = "Kleims"
}

# Prompt for Personal Access Token
Write-Host ""
Write-Host "Enter your GitHub Personal Access Token" -ForegroundColor Yellow
Write-Host "(To create one: GitHub Settings > Developer settings > Personal access tokens)" -ForegroundColor Gray
$token = Read-Host "Token" -AsSecureString

# Convert secure string to plain text
$tokenPlain = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($token))

# Construct the URL with credentials
$remoteUrl = "https://${username}:${tokenPlain}@github.com/Kleims/cibozer.git"

Write-Host ""
Write-Host "Setting remote URL with authentication..." -ForegroundColor Green
git remote set-url origin $remoteUrl

Write-Host "Pushing to GitHub..." -ForegroundColor Green
git push origin main --force

# Clear the token from URL for security
Write-Host ""
Write-Host "Cleaning up credentials..." -ForegroundColor Yellow
git remote set-url origin https://github.com/Kleims/cibozer.git

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "DONE! Check https://github.com/Kleims/cibozer" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")