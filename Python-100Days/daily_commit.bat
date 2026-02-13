@echo off
REM Quick Daily Workflow Script for Windows
REM Usage: daily_commit.bat [day_number] "[topic_name]"
REM Example: daily_commit.bat 3 "Variables and Data Types"

if "%~1"=="" (
    echo Usage: daily_commit.bat [day_number] "[topic_name]"
    echo Example: daily_commit.bat 3 "Variables and Data Types"
    exit /b 1
)

if "%~2"=="" (
    echo Usage: daily_commit.bat [day_number] "[topic_name]"
    echo Example: daily_commit.bat 3 "Variables and Data Types"
    exit /b 1
)

set DAY=%~1
set TOPIC=%~2

echo.
echo ========================================
echo   100 Days of Python - Day %DAY%
echo ========================================
echo.

REM Pad day number with zero if needed
if %DAY% LSS 10 (
    set FOLDER=Day0%DAY%
) else (
    set FOLDER=Day%DAY%
)

echo 📁 Working on %FOLDER%...
echo.

REM Run the practice file
echo 🐍 Running practice code...
python %FOLDER%\practice.py
echo.

REM Git operations
echo 📤 Committing to Git...
git add .
git commit -m "Day %DAY% - %TOPIC% + practice completed"
echo.

echo 🚀 Pushing to GitHub...
git push
echo.

echo ✅ Day %DAY% complete! Great job! 🎉
echo.
