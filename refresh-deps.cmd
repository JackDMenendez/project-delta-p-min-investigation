@echo off
REM Refresh the active environment against virtual-env-requirements.txt
REM after a pin change.  Use this when virtual-env-requirements.txt has
REM been edited -- in particular when the `dcl_core` git ref is bumped,
REM since pip will NOT re-fetch a same-named VCS dep on ref change
REM without --force-reinstall.
REM
REM Usage:
REM   refresh-deps.cmd
REM
REM Environment resolution (in order):
REM   1. If a venv is already activated (VIRTUAL_ENV set), use it.
REM   2. Otherwise, activate .venv at the repo root (the convention
REM      established by setup.cmd).
REM   3. Otherwise, fail with an explanatory message.
REM
REM This script intentionally does NOT hunt for shell-specific venv
REM names (.venv-ucrt64, .venv-wsl, etc.).  Activate your preferred
REM venv first, then run this.

setlocal
cd /d "%~dp0"

if not defined VIRTUAL_ENV (
    if exist ".venv\Scripts\activate.bat" (
        call ".venv\Scripts\activate.bat"
    ) else if exist ".venv\bin\activate.bat" (
        REM POSIX-layout venv that still ships activate.bat (e.g. UCRT64 Python).
        call ".venv\bin\activate.bat"
    ) else (
        echo refresh-deps.cmd: no venv active and no .venv at %CD%. 1>&2
        echo   Either run setup.cmd first, or activate your venv before running this. 1>&2
        exit /b 1
    )
)

REM --break-system-packages is the PEP 668 escape hatch.  We are inside
REM a venv (the guard above ensures this), so "system packages" here means
REM the venv's site-packages, not the OS Python -- the flag name is
REM misleading in this context.  Required on MSYS2 (UCRT64/MINGW64), where
REM repo venvs created with --system-site-packages still see the system's
REM EXTERNALLY-MANAGED marker via the shared stdlib path.  No-op on
REM platforms that don't enforce PEP 668, so harmless to keep in.
set "PIP_ARGS=--break-system-packages"

REM Extract the dcl_core requirement line so we can surgically
REM --force-reinstall it.  Without --force-reinstall, pip will NOT
REM re-fetch a same-named VCS dep when only the git ref changes
REM (pip compares package version, which is identical across refs of
REM the same release tag).  --no-deps avoids dragging numpy/scipy
REM into a needless reinstall.  Source of truth stays in
REM virtual-env-requirements.txt; we just findstr it back out.
set "DCL_CORE_SPEC="
for /f "usebackq tokens=*" %%i in (`findstr /b /r "^dcl_core[ 	]*@" virtual-env-requirements.txt`) do set "DCL_CORE_SPEC=%%i"
if not defined DCL_CORE_SPEC (
    echo refresh-deps.cmd: no 'dcl_core @ git+...' line in virtual-env-requirements.txt. 1>&2
    exit /b 1
)

python -m pip install --upgrade %PIP_ARGS% pip
if errorlevel 1 exit /b %errorlevel%

pip install --upgrade %PIP_ARGS% -r virtual-env-requirements.txt
if errorlevel 1 exit /b %errorlevel%

pip install --upgrade %PIP_ARGS% --force-reinstall --no-deps "%DCL_CORE_SPEC%"
if errorlevel 1 exit /b %errorlevel%

python -c "import dcl_core; print(f'dcl_core {dcl_core.__version__} OK')"
exit /b %errorlevel%
