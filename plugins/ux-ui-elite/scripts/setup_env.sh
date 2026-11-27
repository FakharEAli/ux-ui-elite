#!/usr/bin/env bash
# Create the UX UI Elite tool venv outside the plugin folder (plugins are re-copied on update).
set -euo pipefail
VENV="${UX_UI_ELITE_VENV:-$HOME/.cache/ux-ui-elite/venv}"
mkdir -p "$(dirname "$VENV")"
[ -x "$VENV/bin/python" ] || python3 -m venv "$VENV"
"$VENV/bin/python" -m pip install --quiet --upgrade pip
"$VENV/bin/python" -m pip install --quiet pillow playwright
"$VENV/bin/python" -m playwright install chromium
echo "UX UI Elite venv ready at $VENV"
