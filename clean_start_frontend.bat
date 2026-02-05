@echo off
echo ==========================================
echo    MaverickAI Clean Frontend Startup
echo ==========================================

echo [1/4] Checking Directory...
cd /d "%~dp0"
echo Current Directory: %CD%

echo.
echo [2/4] Cleaning old cache and modules...
if exist "frontend\.next" rmdir /s /q "frontend\.next"
if exist "frontend\node_modules" rmdir /s /q "frontend\node_modules"
echo Clean complete.

echo.
echo [3/4] Installing dependencies (fresh)...
cd frontend
call npm install --legacy-peer-deps
call npm install --save-dev cross-env

echo.
echo [4/4] Starting Frontend with MORE MEMORY...
echo (This sets --max-old-space-size=4096 to prevent crashes)
npm run dev
