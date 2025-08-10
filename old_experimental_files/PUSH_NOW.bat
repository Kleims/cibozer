@echo off
color 0A
echo ============================================
echo         PUSHING CIBOZER TO GITHUB
echo ============================================
echo.
echo Ready to push your code to GitHub!
echo.
echo When prompted:
echo   Username: Kleims
echo   Password: [Use your Personal Access Token]
echo.
echo To get a token:
echo   1. Go to github.com/settings/tokens
echo   2. Generate new token (classic)
echo   3. Check "repo" scope
echo   4. Copy and use as password
echo.
echo ============================================
echo.
echo Press any key to start pushing...
pause > nul
echo.
echo Pushing to GitHub now...
echo.
git push origin main --force
echo.
echo ============================================
if %ERRORLEVEL% == 0 (
    echo SUCCESS! Code is now on GitHub!
    echo.
    echo Next steps:
    echo 1. Go to github.com/Kleims/cibozer
    echo 2. Verify your files are there
    echo 3. Go to railway.app
    echo 4. Deploy from GitHub
) else (
    echo.
    echo If it failed, try:
    echo 1. Make sure you used a token, not password
    echo 2. Check token has "repo" scope
    echo 3. Try the PowerShell script instead
)
echo ============================================
echo.
echo Press any key to close...
pause > nul