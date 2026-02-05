# Manual Startup Instructions

Since the automated script is not showing progress, please run these commands manually in your terminal. This will show you exactly what is happening.

## 1. Fix Frontend Dependencies
Run this to install the missing UI libraries:
```powershell
cd C:\Users\varsh\.gemini\antigravity\scratch\MaverickAI
cd frontend
npm install @radix-ui/react-slot class-variance-authority clsx tailwind-merge lucide-react
cd ..
```

## 2. Start the Backend
Open a **new terminal** (or split the current one) and run:
```powershell
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
*Wait for it to say "Application startup complete".*

## 3. Start the Frontend
Open another **new terminal** and run:
```powershell
cd frontend
npm run dev
```
*Wait for it to say "Ready in ...ms".*

## 4. Open in Browser
Visit: http://localhost:3000
