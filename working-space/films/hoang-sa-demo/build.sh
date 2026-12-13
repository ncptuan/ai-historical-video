#!/bin/sh
# One command: «Hoàng Sa (demo)», 9:16, 30 fps. Needs the lemo-opuscar library (LIB, default ~/lemo-opuscar).
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
LIB=${LIB:-$HOME/lemo-opuscar}
export LIB
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the library folder"; exit 1; }
PY="$LIB/.venv/bin/python"; NAME=hoang-sa-demo; SIZE=1080x1920; FPS=30
cd "$LIB"
[ -f "$HERE/out/voice/dur.json" ] || "$PY" core/tts/tts_zh.py "$HERE/lines.json" "$HERE/out/voice"
node core/render/events.mjs "$HERE" --size $SIZE
node core/render/video.mjs "$HERE" --size $SIZE --fps $FPS --workers 3 --out "$HERE/out/video.mp4"
"$PY" "$HERE/mix.py"
"$PY" - <<PYEOF
import json
V=json.load(open("$HERE/voice_times.json")); L={l['id']:l['text'] for l in json.load(open("$HERE/lines.json"))}
cues=[{"t0":round(v['t']-.2,2),"t1":round(max(v['t']+v['d']+.6,v['t']-.2+1.8),2),"text":L[v['id']]} for v in V]
json.dump(cues,open("$HERE/out/cues.json","w"),ensure_ascii=False)
PYEOF
"$PY" core/render/srt.py "$HERE/out/cues.json" "$HERE/$NAME.srt"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$HERE/$NAME.mp4" $FPS 0
node core/render/readcheck.mjs "$HERE" --size $SIZE > "$HERE/out/readcheck.txt" && echo "readcheck ok" || cat "$HERE/out/readcheck.txt"
