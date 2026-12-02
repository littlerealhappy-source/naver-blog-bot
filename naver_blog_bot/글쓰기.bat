@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
title Naver Blog - Write a post
cd /d "%~dp0"

echo ============================================
echo   Naver Blog - write a post (draft only)
echo ============================================
echo.

if not exist "venv\Scripts\python.exe" goto NOVENV
if not exist "verify_runs.py" goto WRONGFOLDER
if not exist "naver_session.json" goto NOLOGIN

REM ---- 1. Get the latest posts from GitHub -------------------------
echo [1/4] Getting the latest posts from GitHub...
git pull --ff-only 2>nul
if errorlevel 1 (
    echo       Could not pull. Using what is already on this PC.
)
echo.

REM ---- 2. Pick a post ----------------------------------------------
echo [2/4] Pick a post (newest first):
echo.
set i=0
for /f "delims=" %%f in ('dir /b /o-d run_*.py 2^>nul') do (
    if !i! lss 12 (
        set /a i+=1
        set "r!i!=%%f"
        echo    !i!^) %%f
    )
)
if %i%==0 goto NORUNS
echo.
set /p PICK="Number (or Enter to cancel): "
if "%PICK%"=="" goto ABORT
call set "RUN=%%r%PICK%%%"
if "%RUN%"=="" goto BADPICK
if not exist "%RUN%" goto BADPICK

echo.
echo Selected: %RUN%
echo.

REM ---- 3. Offline check before opening any browser -----------------
echo [3/4] Checking the manuscript (no browser yet)...
echo.
venv\Scripts\python.exe verify_runs.py "%RUN%" > "%TEMP%\nbb_verify.txt" 2>&1
type "%TEMP%\nbb_verify.txt"
REM verify_runs.py always exits 0, so read the problems count from its output.
findstr /c:"problems=0" "%TEMP%\nbb_verify.txt" >nul
if errorlevel 1 goto CHECKFAILED
echo.
echo       Check passed.
echo.

REM ---- 4. Type it into Naver ---------------------------------------
echo [4/4] Ready to write it into the Naver editor.
echo.
echo   A Chrome window will open and type the post in.
echo   Do NOT close it and do NOT click inside it while it works.
echo   A long post takes 15-30 minutes.
echo   It stops at SAVED AS DRAFT - nothing is published.
echo.
pause

venv\Scripts\python.exe "%RUN%"
if errorlevel 1 goto RUNFAILED

echo.
echo ============================================
echo   Done. Saved as a draft on Naver.
echo   Open the Naver editor, replace the
echo   placeholder photos, then publish.
echo ============================================
echo.
pause
exit /b 0


:CHECKFAILED
echo.
echo [STOPPED] The check above found problems.
echo           Nothing was sent to Naver. Fix those first.
echo.
pause
exit /b 1

:RUNFAILED
echo.
echo [ERROR] It stopped partway. Look in the debug_output folder:
echo             error_screenshot.png
echo             error_traceback.txt
echo         Send those if you need help.
echo.
pause
exit /b 1

:NOLOGIN
echo [ERROR] naver_session.json not found.
echo         This PC has not logged in to Naver yet. Run this once:
echo.
echo             venv\Scripts\python login_setup.py
echo.
echo         A browser opens - log in there yourself, then press
echo         Enter back in that window.
echo.
pause
exit /b 1

:NOVENV
echo [ERROR] venv\Scripts\python.exe not found.
echo         First time on this PC? Run these once, in this folder:
echo.
echo             python -m venv venv
echo             venv\Scripts\pip install -r requirements.txt
echo             venv\Scripts\playwright install chromium
echo             venv\Scripts\python login_setup.py
echo.
pause
exit /b 1

:WRONGFOLDER
echo [ERROR] verify_runs.py not found next to this file.
echo         Keep this .bat inside the naver_blog_bot folder.
echo.
pause
exit /b 1

:NORUNS
echo [ERROR] No run_*.py files in this folder.
echo.
pause
exit /b 1

:BADPICK
echo.
echo [ERROR] No post with that number.
echo.
pause
exit /b 1

:ABORT
echo.
echo Cancelled. Nothing was sent.
echo.
pause
exit /b 0
