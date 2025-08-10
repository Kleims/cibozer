@echo off
color 0A
echo ============================================
echo     UPLOADING CIBOZER TO GITHUB
echo ============================================
echo.
echo Since git push is blocked, we'll use GitHub's web upload
echo.
echo This will:
echo 1. Open GitHub upload page in your browser
echo 2. Open the Cibozer folder in Explorer
echo 3. You drag and drop the files
echo.
echo ============================================
echo.
echo Opening GitHub upload page...
start https://github.com/Kleims/cibozer/upload/main
timeout /t 2 >nul
echo.
echo Opening Cibozer folder...
explorer "C:\Empire\Cibozer"
echo.
echo ============================================
echo INSTRUCTIONS:
echo.
echo 1. In the browser window that opened:
echo    - You should see "Drag files here to add them"
echo.
echo 2. In the Explorer window that opened:
echo    - Press Ctrl+A to select ALL files
echo    - Hold Ctrl and click .git folder to DESELECT it
echo    - Drag all selected files to the browser
echo.
echo 3. On GitHub:
echo    - Scroll down
echo    - Add commit message: "Deploy Cibozer MVP - All features working"
echo    - Click "Commit changes"
echo.
echo 4. DONE! Your app will be on GitHub!
echo ============================================
echo.
echo Press any key after you've uploaded...
pause >nul