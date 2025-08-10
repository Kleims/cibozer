@echo off
color 0A
echo ============================================
echo     PUSHING TO NEW BRANCH (BYPASS ERROR)
echo ============================================
echo.
echo This will push to a NEW branch to bypass the error
echo.
echo When prompted:
echo   Username: Kleims
echo   Password: [Use your Personal Access Token]
echo.
echo ============================================
echo.
echo Pushing to new branch: deploy-branch
echo.
git push origin main:deploy-branch --force
echo.
echo ============================================
if %ERRORLEVEL% == 0 (
    echo SUCCESS! Code pushed to deploy-branch!
    echo.
    echo NEXT STEPS:
    echo 1. Go to: https://github.com/Kleims/cibozer
    echo 2. You'll see "deploy-branch had recent pushes"
    echo 3. Click "Compare & pull request"
    echo 4. Click "Create pull request"
    echo 5. Click "Merge pull request"
    echo.
    echo OR deploy directly from deploy-branch on Railway!
) else (
    echo.
    echo If this failed too, use the direct upload method:
    echo 1. Go to https://github.com/Kleims/cibozer
    echo 2. Click "+" then "Upload files"
    echo 3. Drag all files from C:\Empire\Cibozer
)
echo ============================================
echo.
echo Press any key to close...
pause > nul