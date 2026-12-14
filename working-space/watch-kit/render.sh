#!/usr/bin/env bash
# Render out/<model>/watch.svg to watch.png with headless Chrome (macOS). Usage: ./render.sh daytona
set -euo pipefail
cd "$(dirname "$0")"
M="${1:?model name, e.g. daytona}"
python3 watch_gen.py "models/$M.json"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
"$CHROME" --headless --disable-gpu --screenshot="$PWD/out/$M/watch.png" --window-size=1000,1500 "file://$PWD/out/$M/watch.svg" >/dev/null 2>&1
echo "out/$M/watch.png"
