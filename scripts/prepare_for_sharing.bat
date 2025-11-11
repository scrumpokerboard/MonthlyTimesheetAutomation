@echo off
REM Prepare Package for Sharing - Windows Version

echo ========================================
echo Preparing Package for Sharing
echo ========================================
echo.

REM Remove sensitive config file
if exist config.json (
    echo [OK] Removing config.json (contains sensitive data)
    del config.json
) else (
    echo [OK] config.json already removed
)

REM Remove log files
if exist scheduler.log (
    echo [OK] Removing scheduler.log
    del scheduler.log
)

if exist scheduler_error.log (
    echo [OK] Removing scheduler_error.log
    del scheduler_error.log
)

REM Remove Python cache
if exist __pycache__ (
    echo [OK] Removing __pycache__
    rmdir /s /q __pycache__
)

REM Check for template
if not exist config.template.json (
    echo [WARNING] config.template.json not found!
) else (
    echo [OK] config.template.json present
)

echo.
echo ========================================
echo Package Ready for Sharing!
echo ========================================
echo.
echo Files included:
echo   - All Python scripts
echo   - config.template.json (template)
echo   - README.md (full documentation)
echo   - QUICK_START.md (quick guide)
echo   - requirements.txt (dependencies)
echo   - setup scripts for Mac/Windows
echo.
echo Your config.json has been removed for security.
echo Recipients will create their own config.json
echo from config.template.json
echo.
echo You can now share this folder safely!
echo.

pause
