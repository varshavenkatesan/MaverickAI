@echo off
echo ==========================================
echo       MaverickAI Docker Startup
echo ==========================================

echo [1/3] Checking Project Directory...
cd /d "%~dp0"
echo Current Directory: %CD%

echo.
echo [2/3] Checking Docker Availability...
where docker >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] 'docker' command not found!
    echo.
    echo 1. If you just installed Docker, you MUST restart your terminal (or Computer).
    echo 2. Make sure Docker Desktop is running in the background.
    echo.
    echo If you cannot get Docker working, try running 'start_local.bat' instead.
    pause
    exit /b 1
)

echo Docker found. Starting services...
echo.
echo [3/3] Launching Docker Compose...
docker compose up -d --build

if %errorlevel% neq 0 (
    echo [ERROR] Docker Compose failed to start.
    pause
    exit /b %errorlevel%
)

echo.
echo ==========================================
echo        Services Launched!
echo ==========================================
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000/docs
echo n8n:      http://localhost:5678
echo.
pause
