#!/usr/bin/env bash
# Các bước giai đoạn 3 chạy bằng công cụ (không gọi Claude): short (ghép intro + chương + outtro cho từng short), long (video dài 16:9).
# Dùng: s3_tools.sh short|long <ID>
# Chương lấy từ R2 <ID>/video/chNN/video.mp4. Kết quả lên R2: <ID>/publish/short/chuong_NN/video.mp4, <ID>/publish/long/video.mp4.
# Mỗi lần chạy thành công ghi dấu <ID>/publish/built-<bước>-<RUN_ID> để pha finish biết file là của lần chạy này (không phải bản cũ).
# Cần khoá R2, ffmpeg, uv, ~/lemo-opuscar (node). In dòng `RESULT kind=... secs=...` như run_step.py.
set -uo pipefail
cd "$(dirname "$0")/../../.."
step=${1:?short|long}; ID=${2:?ID tập}
R2="sh working-space/tools/ci/r2.sh"
SC="working-space/episodes/scenario/$ID/script"
MEDIA="working-space/publish/media/$ID"
RUN_ID=${RUN_ID:-${GITHUB_RUN_ID:-local}}
t0=$(date +%s)
REVIEW_MEDIA="${RUNNER_TEMP:-/tmp}/review-media"; mkdir -p "$REVIEW_MEDIA"
fail() { echo "x  $1" >&2; echo "RESULT kind=${2:-other} turns=0 cost_usd=0 secs=$(( $(date +%s) - t0 ))"; exit 1; }
ls -d "$SC"/section_* >/dev/null 2>&1 || fail "không có chương nào trong $SC"

for sec in "$SC"/section_*; do   # video chương từ R2 (không nằm trong git)
  n=${sec##*section_}
  [ -s "$sec/video.mp4" ] || $R2 get "$ID/video/ch$n/video.mp4" "$sec/video.mp4" >/dev/null 2>&1 || fail "chương $n chưa có video trên R2 ($ID/video/ch$n/video.mp4): giai đoạn 2 đã render chưa?"
done

sh working-space/tools/ci/assets.sh pull "$ID" >/dev/null 2>&1 || fail "không tải được ảnh evidence từ R2"
sh working-space/tools/ci/assets.sh module-pull >/dev/null 2>&1 || fail "không tải được intro/outtro từ R2"

case "$step" in
  short)
    [ -s "$MEDIA/taglines.json" ] || fail "thiếu $MEDIA/taglines.json (bước taglines chưa xong?)"
    uv run .agents/skills/channel-publish-short-video/scripts/join_short.py "$ID" 2>&1 | tail -n 20
    [ "${PIPESTATUS[0]}" = 0 ] || fail "ghép short lỗi"
    for sec in "$SC"/section_*; do
      c="chuong_${sec##*section_}"; f="$MEDIA/short/$c/video.mp4"
      [ -s "$f" ] || fail "không có $f sau khi ghép"
      $R2 put "$f" "$ID/publish/short/$c/video.mp4" >/dev/null 2>&1 || fail "không tải $c lên R2"
      cp "$f" "$REVIEW_MEDIA/short-$c.mp4"
    done ;;
  long)
    [ -s "working-space/episodes/scenario/$ID/side_scenes.py" ] || fail "thiếu side_scenes.py (bước side-scenes chưa xong?)"
    out="${RUNNER_TEMP:-/tmp}/build-long.out"
    uv run .agents/skills/channel-publish-long-video/scripts/build_long.py "$ID" > "$out" 2> "${out}.err"; rc=$?
    tail -n 5 "${out}.err" >&2
    [ $rc = 0 ] || fail "dựng video dài lỗi: $(tail -n 1 "${out}.err")"
    f="$MEDIA/long/video.mp4"
    [ -s "$f" ] || fail "không có $f sau khi dựng"
    $R2 put "$f" "$ID/publish/long/video.mp4" >/dev/null 2>&1 || fail "không tải video dài lên R2"
    $R2 put "$out" "$ID/publish/long/report-$RUN_ID.json" >/dev/null 2>&1 || true
    cp "$f" "$REVIEW_MEDIA/long-video.mp4"
    cs=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1])).get("check_sheet",""))' "$out" 2>/dev/null || true)
    [ -n "$cs" ] && [ -f "$cs" ] && $R2 put "$cs" "$ID/publish/long/check-sheet.${cs##*.}" >/dev/null 2>&1 || true
    head -c 1500 "$out" ;;
  *) fail "bước lạ: $step" ;;
esac
echo "built $step $RUN_ID" > "${RUNNER_TEMP:-/tmp}/built-$step"
$R2 put "${RUNNER_TEMP:-/tmp}/built-$step" "$ID/publish/built-$step-$RUN_ID" >/dev/null 2>&1 || fail "không ghi được dấu hoàn tất $step lên R2"
echo "RESULT kind=ok turns=0 cost_usd=0 secs=$(( $(date +%s) - t0 ))"
