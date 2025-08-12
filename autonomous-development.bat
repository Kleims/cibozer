@echo off
REM Single Command Autonomous Sprint Development for Windows
REM This systematically works toward the business target of 10,000 paying users

echo ========================================
echo    CIBOZER AUTONOMOUS DEVELOPMENT
echo    Target: 10,000 Paying Users
echo ========================================

python scripts/autonomous_sprint.py %*

if errorlevel 1 (
    echo.
    echo Error running autonomous sprint development
    echo Make sure Python and required dependencies are installed
    pause
    exit /b 1
)

echo.
echo Autonomous sprint development completed successfully!
pause