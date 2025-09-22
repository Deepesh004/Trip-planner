@echo off
REM AI Agent Task Planner Setup Script for Windows

echo 🚀 Setting up AI Agent Task Planner...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js 16 or higher.
    pause
    exit /b 1
)

echo ✅ Dependencies check passed

REM Setup backend
echo 📦 Setting up backend...
cd backend
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo ✅ Backend setup complete

REM Setup frontend
echo 📦 Setting up frontend...
cd ../frontend
npm install
echo ✅ Frontend setup complete

echo.
echo 🎉 Setup complete!
echo.
echo To start the application:
echo 1. Backend: cd backend && venv\Scripts\activate && python main.py
echo 2. Frontend: cd frontend && npm run dev
echo.
echo 📚 For more information, see README.md
pause
