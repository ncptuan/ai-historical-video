#!/usr/bin/env bash
# Các bước giai đoạn 2 chạy bằng công cụ (không gọi Claude): voice, align, audio (= voice rồi align), render.
# Dùng: s2_tools.sh voice|align|audio|render <ID>
# Biến: SECTION=01 chỉ làm chương đó (workflow chạy mỗi chương một job song song); bỏ trống = mọi chương, lần lượt.
#       FORCE_ALIGN=1 căn từ lại dù giọng không đổi; SKIP_ALIGN=1 (audio) chỉ gen giọng.
# Cần khoá VBEE_TOKEN, VBEE_APP_ID (voice) và khoá R2. File media (mp3, mp4) không vào git: lưu ở R2
#   <ID>/voice/chNN/ (voice.mp3, voice-parts/), <ID>/align/chNN/ (words.json, voice.sig), <ID>/video/chNN/video.mp4.
# Cuối cùng in dòng `RESULT kind=... secs=...` giống run_step.py để stage2.sh phân loại lỗi.
set -uo pipefail
cd "$(dirname "$0")/../../.."
step=${1:?voice|align|audio|render}; ID=${2:?ID tập}
R2="sh working-space/tools/ci/r2.sh"
SC="working-space/episodes/scenario/$ID/script"
PY_ALIGN="$HOME/.venvs/align/bin/python"
t0=$(date +%s)
fail() { echo "x  $1" >&2; echo "RESULT kind=${2:-other} turns=0 cost_usd=0 secs=$(( $(date +%s) - t0 ))"; exit 1; }
if [ -n "${SECTION:-}" ]; then sections="$SC/section_$SECTION"; [ -d "$sections" ] || sections=""
else sections=$(ls -d "$SC"/section_* 2>/dev/null) || true; fi
[ -n "$sections" ] || fail "không có chương nào trong $SC ${SECTION:+(chương $SECTION)} (kịch bản giai đoạn 1 đã merge chưa?)"
REVIEW_MEDIA="${RUNNER_TEMP:-/tmp}/review-media"; mkdir -p "$REVIEW_MEDIA"

cfg() { python3 -c 'import json,sys;print(json.load(open("working-space/channel_planning/auto-workflow.config.json"))["voice"][sys.argv[1]])' "$1"; }

# Lỗi Vbee: 401/token -> auth; hết credit -> quota
classify_vbee() {
  if grep -qiE 'Vbee 401|unauthori[sz]ed|token' "$1"; then echo auth
  elif grep -qiE 'credit|insufficient|balance|not enough|quota' "$1"; then echo quota
  else echo other; fi
}

# Chữ ký của giọng: sha1 của danh sách sha1 từng câu. Cùng chữ ký = cùng âm thanh = không cần căn từ lại.
voice_sig() { (cd "$1/voice-parts" && for f in s_*.mp3; do sha1sum "$f"; done | sha1sum | cut -c1-40); }

ensure_voice() {   # $1 = thư mục chương, $2 = chNN
  ls "$1"/voice-parts/s_*.mp3 >/dev/null 2>&1 || $R2 pull "$ID/voice/$2/voice-parts" "$1/voice-parts" >/dev/null 2>&1 || true
  [ -f "$1/voice.mp3" ] || $R2 get "$ID/voice/$2/voice.mp3" "$1/voice.mp3" >/dev/null 2>&1 || true
}

do_voice() {
  local sec=$1 n=${1##*section_} log
  local ch="ch$n" engine mode voice speed pause
  engine=$(cfg engine); mode=$(cfg mode); voice=$(cfg voice); speed=$(cfg speed); pause=$(cfg pause)
  [ "$engine" = vbee ] || fail "giai đoạn 2 tự động chỉ hỗ trợ engine vbee (config ghi $engine)"
  [ -s "$sec/script.vi.txt" ] || fail "thiếu $sec/script.vi.txt"
  mkdir -p "$sec/voice-parts"
  # Lấy lại mp3 đã gen trước đó từ R2 để chạy lại không tốn thêm credit Vbee (cache theo chữ, giọng, tốc độ)
  $R2 pull "$ID/voice/$ch/voice-parts" "$sec/voice-parts" >/dev/null 2>&1 || true
  log=$(mktemp)
  echo "== voice chương $n =="
  if ! python3 working-space/tools/voice/render_voice.py "$sec/script.vi.txt" --engine "$engine" --vbee-mode "$mode" \
        --vbee-voice "$voice" --speed "$speed" --pause "$pause" --out "$sec/voice.mp3" >"$log" 2>&1; then
    tail -n 15 "$log" >&2
    $R2 push "$sec/voice-parts" "$ID/voice/$ch/voice-parts" >/dev/null 2>&1 || true   # câu đã xong lưu lại cho lần sau
    fail "gen giọng chương $n lỗi" "$(classify_vbee "$log")"
  fi
  tail -n 3 "$log"
  [ -s "$sec/voice.mp3" ] || fail "không có voice.mp3 sau khi gen chương $n"
  $R2 put "$sec/voice.mp3" "$ID/voice/$ch/voice.mp3" >/dev/null 2>&1 || fail "không tải voice.mp3 chương $n lên R2"
  $R2 push "$sec/voice-parts" "$ID/voice/$ch/voice-parts" >/dev/null 2>&1 || fail "không tải voice-parts chương $n lên R2"
  cp "$sec/voice.mp3" "$REVIEW_MEDIA/ch$n-voice.mp3"
  echo "chương $n: $(ls "$sec"/voice-parts/s_*.mp3 | wc -l) câu, $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$sec/voice.mp3") giây"
}

do_align() {
  local sec=$1 n=${1##*section_}; local ch="ch$n" sig old
  [ -x "$PY_ALIGN" ] || fail "chưa có $PY_ALIGN (chạy setup-env.sh align)"
  ls "$sec"/voice-parts/s_*.mp3 >/dev/null 2>&1 || fail "chương $n chưa có voice-parts/s_*.mp3"
  sig=$(voice_sig "$sec")
  old=""; local sigf; sigf=$(mktemp)
  $R2 get "$ID/align/$ch/voice.sig" "$sigf" >/dev/null 2>&1 && old=$(tr -d '\n' < "$sigf"); rm -f "$sigf"
  if [ "${FORCE_ALIGN:-0}" != 1 ] && [ "$old" = "$sig" ] && $R2 get "$ID/align/$ch/words.json" "$sec/words.json" >/dev/null 2>&1 && [ -s "$sec/words.json" ]; then
    echo "chương $n: giọng không đổi từ lần căn trước, dùng words.json cũ trên R2"; return 0
  fi
  echo "== căn từ chương $n =="
  "$PY_ALIGN" working-space/tools/align/transcribe_words.py "$sec" | tail -n 3
  [ -s "$sec/words.json" ] || fail "căn từ chương $n không ra words.json"
  printf '%s' "$sig" > "$sec/.voice.sig"
  $R2 put "$sec/words.json" "$ID/align/$ch/words.json" >/dev/null 2>&1 || fail "không tải words.json chương $n lên R2"
  $R2 put "$sec/.voice.sig" "$ID/align/$ch/voice.sig" >/dev/null 2>&1 || fail "không tải voice.sig chương $n lên R2"
  rm -f "$sec/.voice.sig"
}

do_render() {
  local sec=$1 n=${1##*section_}; local ch="ch$n" v a
  [ -s "$sec/chapters.json" ] || fail "chương $n chưa có chapters.json (bước plan chưa xong?)"
  ensure_voice "$sec" "$ch"
  [ -s "$sec/voice.mp3" ] || fail "chương $n chưa có voice.mp3"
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
  cp "$sec/video.mp4" "$REVIEW_MEDIA/ch$n-video.mp4"
  echo "chương $n: video $v giây (giọng $a giây), đã lên R2 $ID/video/$ch/video.mp4"
}

case "$step" in
  voice)  for sec in $sections; do do_voice "$sec"; done ;;
  align)  for sec in $sections; do ensure_voice "$sec" "ch${sec##*section_}"; do_align "$sec"; done ;;
  audio)  for sec in $sections; do do_voice "$sec"; [ "${SKIP_ALIGN:-0}" = 1 ] || do_align "$sec"; done ;;
  render) sh working-space/tools/ci/assets.sh pull "$ID" >/dev/null 2>&1 || fail "không tải được ảnh evidence từ R2"
          for sec in $sections; do do_render "$sec"; done ;;
  *) fail "bước lạ: $step" ;;
esac
echo "RESULT kind=ok turns=0 cost_usd=0 secs=$(( $(date +%s) - t0 ))"
