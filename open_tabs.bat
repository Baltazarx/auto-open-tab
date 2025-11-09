@echo off
REM Batch file untuk membuka tabs di Chrome
REM Usage: open_tabs.bat urls.txt

if "%~1"=="" (
    echo.
    echo 🔧 Tool untuk Membuka Multiple Tab di Chrome
    echo.
    echo Cara Pakai:
    echo   open_tabs.bat urls.txt
    echo.
    echo   atau dengan URL langsung:
    echo   open_tabs.bat "https://google.com" "https://github.com"
    echo.
    exit /b 1
)

REM Cek apakah Python terinstall
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python tidak ditemukan! Pastikan Python sudah terinstall.
    exit /b 1
)

REM Jalankan script Python
python open_chrome_tabs.py %*

