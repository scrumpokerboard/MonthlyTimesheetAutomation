@echo off
REM Timesheet Automation Scheduler for Windows
REM This script runs the automated scheduler in the background

echo ========================================
echo Timesheet Automation Scheduler
echo ========================================
echo.
echo Starting scheduler...
echo The automation will check daily at 6:00 PM
echo and send timesheet on last working day.
echo.
echo Press Ctrl+C to stop the scheduler.
echo ========================================
echo.

cd /d "%~dp0"
python auto_scheduler.py

pause
