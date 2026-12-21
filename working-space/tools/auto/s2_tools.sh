#!/usr/bin/env bash
# Các bước giai đoạn 2 chạy bằng công cụ (không gọi Claude): voice, align, render.
# Dùng: s2_tools.sh voice|align|render <ID>
# Cần khoá VBEE_TOKEN, VBEE_APP_ID (bước voice) và khoá R2. File media (mp3, mp4) không vào git: lưu ở R2 <ID>/voice/chNN, <ID>/video/chNN.
# Cuối cùng in dòng `RESULT kind=... secs=...` giống run_step.py để stage2.sh phân loại lỗi.
set -uo pipefail
cd "$(dirname "$0")/../../.."
step=${1:?voice|align|render}; ID=${2:?ID tập}
R2="sh working-space/tools/ci/r2.sh"
SC="working-space/episodes/scenario/$ID/script"
PY_ALIGN="$HOME/.venvs/align/bin/python"
t0=$(date +%s)
fail() { echo "x  $*" >&2; echo "RESULT kind=${2:-other} turns=0 cost_usd=0 secs=$(( $(date +%s) - t0 ))"; exit 1; }
sections=$(ls -d "$SC"/section_* 2>/dev/null) || true
[ -n "$sections" ] || fail "không có chương nào trong $SC (kịch bản giai đoạn 1 đã merge chưa?)"

cfg() { python3 -c 'import json,sys;print(json.load(open("working-space/channel_planning/auto-workflow.config.json"))["voice"][sys.argv[1]])' "$1"; }

# Kết quả lỗi Vbee: 401/token -> auth; hết credit -> quota
classify_vbee() {
  if grep -qiE 'Vbee 401|unauthori[sz]ed|token' "$1"; then echo auth
  elif grep -qiE 'credit|insufficient|balance|not enough|quota' "$1"; then echo quota
  else echo other; fi
}

case "$step" in
  voice)
    engine=$(cfg engine); mode=$(cfg mode); voice=$(cfg voice); speed=$(cfg speed); pause=$(cfg pause)
    [ "$engine" = vbee ] || fail "giai đoạn 2 tự động chỉ hỗ trợ engine vbee (config ghi $engine)"
    for sec in $sections; do
      n=${sec##*section_}; ch="ch$n"
      [ -s "$sec/script.vi.txt" ] || fail "thiếu $sec/script.vi.txt"
      mkdir -p "$sec/voice-parts"
      # Lấy lại mp3 đã gen trước đó từ R2 để chạy lại không tốn thêm credit Vbee (cache theo chữ, giọng, tốc độ)
      $R2 pull "$ID/voice/$ch/voice-parts" "$sec/voice-parts" >/dev/null 2>&1 || true
      log=$(mktemp)
      echo "== voice chương $n =="
      if ! python3 working-space/tools/voice/render_voice.py "$sec/script.vi.txt" --engine "$engine" --vbee-mode "$mode" \
            --vbee-voice "$voice" --speed "$speed" --pause "$pause" --out "$sec/voice.mp3" >"$log" 2>&1; then
        tail -n 15 "$log" >&2
        # Câu đã xong vẫn được lưu để lần chạy sau lấy từ cache
        $R2 push "$sec/voice-parts" "$ID/voice/$ch/voice-parts" >/dev/null 2>&1 || true
        fail "gen giọng chương $n lỗi" "$(classify_vbee "$log")"
      fi
      tail -n 3 "$log"
      [ -s "$sec/voice.mp3" ] || fail "không có voice.mp3 sau khi gen chương $n"
      $R2 put "$sec/voice.mp3" "$ID/voice/$ch/voice.mp3" >/dev/null 2>&1 || fail "không tải voice.mp3 chương $n lên R2"
      $R2 push "$sec/voice-parts" "$ID/voice/$ch/voice-parts" >/dev/null 2>&1 || fail "không tải voice-parts chương $n lên R2"
      echo "chương $n: $(ls "$sec"/voice-parts/s_*.mp3 | wc -l) câu, $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$sec/voice.mp3") giây"
    done ;;
  align)
    [ -x "$PY_ALIGN" ] || fail "chưa có $PY_ALIGN (chạy setup-env.sh align)"
    for sec in $sections; do
      n=${sec##*section_}
      ls "$sec"/voice-parts/s_*.mp3 >/dev/null 2>&1 || fail "chương $n chưa có voice-parts/s_*.mp3"
      echo "== căn từ chương $n =="
      "$PY_ALIGN" working-space/tools/align/transcribe_words.py "$sec" | tail -n 3 || fail "căn từ chương $n lỗi"
      [ -s "$sec/words.json" ] || fail "không có words.json chương $n"
    done ;;
  render)
    for sec in $sections; do
      n=${sec##*section_}; ch="ch$n"
      [ -s "$sec/chapters.json" ] || fail "chương $n chưa có chapters.json (bước plan chưa xong?)"
      [ -s "$sec/voice.mp3" ]     || fail "chương $n chưa có voice.mp3"
      echo "== render chương $n =="
      python3 working-space/tools/render/build_part.py "$sec" --all 2>&1 | tail -n 5
      [ -s "$sec/video.mp4" ] || fail "render chương $n không ra video.mp4"
      v=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$sec/video.mp4")
      a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$sec/voice.mp3")
      # Theo skill: video dài bằng voice.mp3 cộng 0,8 giây giữ khung cuối (sai số 0,05 giây)
      python3 - "$v" "$a" <<'PY' || fail "độ dài video chương $n lệch so với giọng (video $v giây, giọng $a giây, kỳ vọng giọng + 0,8)"
import sys
v, a = float(sys.argv[1]), float(sys.argv[2])
sys.exit(0 if abs(v - (a + 0.8)) <= 0.05 else 1)
PY
      ffprobe -v error -select_streams a -show_entries stream=codec_type -of csv=p=0 "$sec/video.mp4" | grep -q audio || fail "video chương $n không có luồng tiếng"
      $R2 put "$sec/video.mp4" "$ID/video/$ch/video.mp4" >/dev/null 2>&1 || fail "không tải video chương $n lên R2"
      echo "chương $n: video $v giây (giọng $a giây), đã lên R2 $ID/video/$ch/video.mp4"
    done ;;
  *) fail "bước lạ: $step" ;;
esac
echo "RESULT kind=ok turns=0 cost_usd=0 secs=$(( $(date +%s) - t0 ))"
