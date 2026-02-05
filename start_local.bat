@echo off
setlocal
echo ==========================================
echo       MaverickAI Local Startup
echo ==========================================

cd backend
echo.
echo [1/5] Installing Backend Dependencies...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b %errorlevel%
)
python -m pip install Faker
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install Faker.
    pause
    exit /b %errorlevel%
)

echo.
echo [2/5] Running Database Migrations...
rem Initialize alembic if needed (ignore error if exists)
python -m alembic revision --autogenerate -m "init" 2>NUL
python -m alembic upgrade head
if %errorlevel% neq 0 (
    echo [WARNING] Migration issue. Ensure database is clean.
)

echo.
echo [3/5] Seeding Synthetic Data...
cd ..
python scripts/seed_data.py
cd backend

echo.
echo [4/5] Starting Backend Server...
start "MaverickAI Backend" cmd /k "python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

echo.
echo [5/5] Starting Frontend Server...
cd ..\frontend
echo Installing Frontend Dependencies (this may take a minute)...
call npm install
start "MaverickAI Frontend" cmd /k "npm run dev"

echo.
echo ==========================================
echo        Services Launched!
echo ==========================================
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000/docs
echo.
echo Keep this window open or close to exit completely.
pause
