#!/usr/bin/env bash
# Refresh the active environment against virtual-env-requirements.txt
# after a pin change.  Use this when virtual-env-requirements.txt has
# been edited -- in particular when the `dcl_core` git ref is bumped,
# since pip will NOT re-fetch a same-named VCS dep on ref change
# without --force-reinstall.
#
# Usage:
#   ./refresh-deps.sh
#
# Environment resolution (in order):
#   1. If a venv is already activated (VIRTUAL_ENV set), use it.
#   2. Otherwise, activate .venv at the repo root (the convention
#      established by ./setup.sh).
#   3. Otherwise, fail with an explanatory message.
#
# This script intentionally does NOT hunt for shell-specific venv
# names (.venv-ucrt64, .venv-wsl, etc.).  Activate your preferred
# venv first, then run this.

set -euo pipefail
cd "$(dirname "$0")"

if [[ -z "${VIRTUAL_ENV:-}" ]]; then
    if [[ -f .venv/bin/activate ]]; then
        # POSIX-layout venv (UCRT64 / MSYS2 Python, Linux, macOS).
        # shellcheck disable=SC1091
        source .venv/bin/activate
    elif [[ -f .venv/Scripts/activate ]]; then
        # Windows-Python layout venv invoked from a POSIX shell.
        # shellcheck disable=SC1091
        source .venv/Scripts/activate
    else
        echo "refresh-deps.sh: no venv active and no .venv at $(pwd)." >&2
        echo "  Either run ./setup.sh first, or activate your venv before running this." >&2
        exit 1
    fi
fi

# --break-system-packages is the PEP 668 escape hatch.  We are inside
# a venv (the guard above ensures this), so "system packages" here means
# the venv's site-packages, not the OS Python -- the flag name is
# misleading in this context.  Required on MSYS2 (UCRT64/MINGW64), where
# repo venvs created with --system-site-packages still see the system's
# EXTERNALLY-MANAGED marker via the shared stdlib path.  No-op on
# platforms that don't enforce PEP 668, so harmless to keep in.
PIP_ARGS=(--break-system-packages)

# Extract the dcl_core requirement line so we can surgically
# --force-reinstall it.  Without --force-reinstall, pip will NOT
# re-fetch a same-named VCS dep when only the git ref changes
# (pip compares package version, which is identical across refs of
# the same release tag).  --no-deps avoids dragging numpy/scipy
# into a needless reinstall.  Source of truth stays in
# virtual-env-requirements.txt; we just grep it back out.
dcl_core_spec=$(grep -E '^dcl_core[[:space:]]*@' virtual-env-requirements.txt | head -n 1)
if [[ -z "$dcl_core_spec" ]]; then
    echo "refresh-deps.sh: no 'dcl_core @ git+...' line in virtual-env-requirements.txt." >&2
    exit 1
fi

python -m pip install --upgrade "${PIP_ARGS[@]}" pip
pip install --upgrade "${PIP_ARGS[@]}" -r virtual-env-requirements.txt
pip install --upgrade "${PIP_ARGS[@]}" --force-reinstall --no-deps "$dcl_core_spec"

python -c "import dcl_core; print(f'dcl_core {dcl_core.__version__} OK')"
