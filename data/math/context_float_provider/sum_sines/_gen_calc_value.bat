@echo off
rem Double-click launcher for _gen_calc_value.py (asks for N in this window)
chcp 65001 >nul
cd /d "%~dp0"

where python >nul 2>nul
if %errorlevel%==0 (
    python "_gen_calc_value.py"
    goto :done
)

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "_gen_calc_value.py"
    goto :done
)

set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if exist "%PYEXE%" (
    "%PYEXE%" "_gen_calc_value.py"
    goto :done
)

echo [ERROR] Python 3 not found. Install it or add it to PATH.
pause
exit /b 1

:done
echo.
pause