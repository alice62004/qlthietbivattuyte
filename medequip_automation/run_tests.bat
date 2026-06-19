@echo off
chcp 65001 >nul
echo ========================================================
echo   MedEquip UI Automation Test Suite
echo   Powered by Selenium + pytest (POM Pattern)
echo ========================================================
echo.

:: Chuyển về thư mục chứa file bat này
cd /d "%~dp0"

:: ── Bước 1: Cài đặt thư viện ─────────────────
echo [1/3] Kiem tra va cai dat thu vien Python...
pip install -r requirements.txt -q
if %errorlevel% neq 0 (
    echo [LOI] Khong the cai dat thu vien. Kiem tra Python va pip.
    pause
    exit /b 1
)
echo     OK - Da cai dat xong.
echo.

:: ── Bước 2: Tạo thư mục reports ──────────────
if not exist "reports" mkdir reports
echo [2/3] Thu muc reports/ san sang.
echo.

:: ── Bước 3: Chạy tests ───────────────────────
echo [3/3] Bat dau chay kiem thu...
echo.

:: Parse tham số dòng lệnh
set FLOW=%1

if "%FLOW%"=="" (
    echo >> Chay TAT CA 5 Flow...
    pytest tests\ -v --html=reports\report.html --self-contained-html
) else if "%FLOW%"=="login" (
    echo >> Chay Flow 1: Dang nhap...
    pytest tests\test_01_login.py -v --html=reports\report_login.html --self-contained-html -m flow_login
) else if "%FLOW%"=="register" (
    echo >> Chay Flow 2: Dang ky...
    pytest tests\test_02_register.py -v --html=reports\report_register.html --self-contained-html -m flow_register
) else if "%FLOW%"=="inventory" (
    echo >> Chay Flow 3: Ton kho...
    pytest tests\test_03_inventory.py -v --html=reports\report_inventory.html --self-contained-html -m flow_inventory
) else if "%FLOW%"=="imports" (
    echo >> Chay Flow 4: Nhap kho...
    pytest tests\test_04_imports.py -v --html=reports\report_imports.html --self-contained-html -m flow_imports
) else if "%FLOW%"=="returns" (
    echo >> Chay Flow 5: Tra thiet bi...
    pytest tests\test_05_returns.py -v --html=reports\report_returns.html --self-contained-html -m flow_returns
) else if "%FLOW%"=="smoke" (
    echo >> Chay Smoke Tests...
    pytest tests\ -v -m smoke --html=reports\report_smoke.html --self-contained-html
) else (
    echo [LOI] Flow khong hop le: %FLOW%
    echo Dung: run_tests.bat [login^|register^|inventory^|imports^|returns^|smoke]
    pause
    exit /b 1
)

echo.
echo ========================================================
echo   Hoan thanh! Mo report tai: reports\report.html
echo ========================================================
echo.
pause
