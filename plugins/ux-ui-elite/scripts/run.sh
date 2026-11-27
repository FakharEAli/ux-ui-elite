#!/usr/bin/env bash
# Run a UX UI Elite script with its venv python if it exists, else the system python.
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="python3"
for V in "${UX_UI_ELITE_VENV:-$HOME/.cache/ux-ui-elite/venv}"; do
  if [ -x "$V/bin/python" ]; then PY="$V/bin/python"; break; fi
done
SCRIPT="$1"; shift
exec "$PY" "$DIR/$SCRIPT" "$@"
