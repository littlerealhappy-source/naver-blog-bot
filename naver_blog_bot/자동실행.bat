@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
cd /d "%~dp0"

REM ============================================================
REM  Naver blog - unattended run, for Windows Task Scheduler.
REM
REM  Never asks anything, never waits for a key. Picks the newest
REM  post that has not been written yet, checks it, and saves it
REM  as a draft on Naver. Nothing is ever published.
REM
REM  Everything it does goes to debug_output\auto_run.log
REM  Posts already written are listed in debug_output\posted.txt
REM
REM  Run one specific post instead:  자동실행.bat run_11월3주_후비루.py
REM
REM  Task Scheduler must use "Run only when user is logged on".
REM  The script drives a visible Chrome window, so it needs a
REM  desktop session. "Run whether user is logged on or not" fails.
REM ============================================================

set "LOGDIR=debug_output"
if not exist "%LOGDIR%" mkdir "%LOGDIR%"
set "LOG=%LOGDIR%\auto_run.log"
set "DONE=%LOGDIR%\posted.txt"
set "VERIFY=%LOGDIR%\auto_verify.txt"

call :log "──────── start ────────"

if not exist "venv\Scripts\python.exe" (
    call :log "STOP  venv\Scripts\python.exe 가 없습니다. 이 PC 최초 설정이 필요합니다."
    exit /b 1
)
if not exist "verify_runs.py" (
    call :log "STOP  naver_blog_bot 폴더가 아닙니다."
    exit /b 1
)
if not exist "naver_session.json" (
    call :log "STOP  naver_session.json 이 없습니다. venv\Scripts\python login_setup.py 를 한 번 실행하세요."
    exit /b 1
)

REM ---- 새 원고 받기 (실패해도 계속) --------------------------------
call :log "git pull"
git pull --ff-only >> "%LOG%" 2>&1
if errorlevel 1 call :log "WARN  git pull 실패. 이 PC에 있는 파일로 진행합니다."

REM ---- 처음이면 기존 글을 전부 '완료'로 기록하고 끝낸다 -------------
REM 그래야 과거 글이 한꺼번에 다시 올라가는 일이 없다.
REM 단, 올릴 글을 직접 지정했으면 그 글은 올려야 하므로 목록만 비워 두고 계속한다.
if not exist "%DONE%" (
    type nul > "%DONE%"
    if "%~1"=="" (
        for /f "delims=" %%f in ('dir /b run_*.py 2^>nul') do echo %%f>> "%DONE%"
        call :log "INIT  기존 글을 완료 목록에 기록했습니다. 다음부터 새 글만 올립니다."
        call :log "──────── end ────────"
        exit /b 0
    )
    call :log "INIT  완료 목록을 새로 만들었습니다. 지정하신 글을 올립니다."
)

REM ---- 올릴 글 고르기 ----------------------------------------------
set "RUN="
if not "%~1"=="" (
    set "RUN=%~1"
) else (
    REM /o-d = 최근에 받은 파일부터. 완료 목록에 없는 첫 번째를 고른다.
    for /f "delims=" %%f in ('dir /b /o-d run_*.py 2^>nul') do (
        if not defined RUN (
            findstr /x /c:"%%f" "%DONE%" >nul || set "RUN=%%f"
        )
    )
)

if not defined RUN (
    call :log "올릴 새 글이 없습니다."
    call :log "──────── end ────────"
    exit /b 0
)
if not exist "%RUN%" (
    call :log "STOP  파일이 없습니다: %RUN%"
    exit /b 1
)
call :log "대상: %RUN%"

REM ---- 오프라인 검증 (통과해야만 브라우저를 연다) -------------------
venv\Scripts\python.exe verify_runs.py "%RUN%" > "%VERIFY%" 2>&1
type "%VERIFY%" >> "%LOG%"
REM verify_runs.py 는 문제가 있어도 종료 코드가 0이라, 출력에서 직접 읽는다.
findstr /c:"problems=0" "%VERIFY%" >nul
if errorlevel 1 (
    call :log "STOP  검증에서 문제가 나왔습니다. 네이버에 아무것도 보내지 않았습니다."
    call :log "      자세한 내용: %VERIFY%"
    exit /b 1
)
call :log "검증 통과"

REM ---- 네이버에 임시저장 -------------------------------------------
REM < NUL 이 중요하다. 세션이 만료되면 publisher.py 가 터미널에서
REM 로그인 확인 Enter 를 기다리는데(publisher.py 의 input()), 무인
REM 실행에서는 아무도 누를 수 없어 영원히 멈춘다. 표준입력을 막으면
REM 그 자리에서 EOFError 로 즉시 끝나고 아래 errorlevel 에 잡힌다.
call :log "네이버 임시저장 시작 (15~30분 걸립니다)"
venv\Scripts\python.exe "%RUN%" < NUL >> "%LOG%" 2>&1
if errorlevel 1 (
    call :log "FAIL  실행 중 중단되었습니다: %RUN%"
    call :log "      로그인 세션이 만료되었을 수 있습니다."
    call :log "      그 경우 venv\Scripts\python login_setup.py 를 직접 한 번 실행하세요."
    call :log "      화면과 오류: %LOGDIR%\error_screenshot.png, %LOGDIR%\error_traceback.txt"
    exit /b 1
)

echo %RUN%>> "%DONE%"
call :log "OK  임시저장 완료: %RUN%"
call :log "──────── end ────────"
exit /b 0


:log
echo [%date% %time%] %~1>> "%LOG%"
echo [%date% %time%] %~1
exit /b 0
