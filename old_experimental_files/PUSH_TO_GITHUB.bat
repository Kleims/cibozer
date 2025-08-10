@echo off
echo ========================================
echo PUSHING CIBOZER TO GITHUB
echo ========================================
echo.
echo This will push your code to GitHub
echo Repository: https://github.com/Kleims/cibozer
echo.
echo IMPORTANT: You may need to:
echo 1. Enter your GitHub username
echo 2. Enter a Personal Access Token (NOT password)
echo.
echo To create a Personal Access Token:
echo - Go to GitHub Settings > Developer settings
echo - Personal access tokens > Generate new token
echo - Select 'repo' scope
echo - Copy the token and use it as password
echo.
pause
echo.
echo Pushing to GitHub...
git push origin main --force
echo.
echo ========================================
echo If successful, your code is now on GitHub!
echo Next: Go to Railway.app and deploy
echo ========================================
pause