#!/usr/bin/env bash
# Chốt giai đoạn 1 trên R2 (status.json: giai đoạn 1 = done) khi PR kịch bản đã được merge. Chạy trước giai đoạn 2.
# Biến: EPISODE_ID (bắt buộc), MERGED=1 (workflow chạy từ sự kiện merge PR), FORCE=1 (bỏ qua cổng "chưa sẵn sàng"), DRY_RUN=1.
# Mã thoát: 0 đã chốt (hoặc đã chốt từ trước), 1 chưa được phép chốt, 2 lỗi hệ thống.
set -uo pipefail
cd "$(dirname "$0")/../../.."
A=working-space/tools/auto
summary() { echo "$*" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"; }
ID=${EPISODE_ID:?cần EPISODE_ID}
PREFIX="$ID"; [ "${DRY_RUN:-0}" = 1 ] && PREFIX="_dryrun/$ID"
ST="${RUNNER_TEMP:-/tmp}/status-$ID.json"
sh working-space/tools/ci/r2.sh exists "$PREFIX/status.json"; ex=$?
[ $ex -eq 0 ] || { summary "**Dừng:** không có hoặc không đọc được $PREFIX/status.json trên R2 (mã $ex). Giai đoạn 1 của $ID đã chạy chưa?"; exit 2; }
sh working-space/tools/ci/r2.sh get "$PREFIX/status.json" "$ST" >/dev/null 2>&1 || { summary "**Dừng:** không tải được status.json"; exit 2; }

state=$(python3 $A/status.py get "$ST" --stage 1 --field state)
if [ "$state" = done ]; then summary "- giai đoạn 1 của $ID đã chốt từ trước"; exit 0; fi

# Chỉ chốt khi PR kịch bản đã merge
lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
merged=0
if [ "${MERGED:-0}" = 1 ] || [ "${DRY_RUN:-0}" = 1 ]; then merged=1
else
  n=$(gh pr list --head "$lower/stage-1-script" --state merged --json number --jq length 2>/dev/null || echo 0)
  [ "${n:-0}" -gt 0 ] && merged=1
fi
[ $merged = 1 ] || { summary "**Dừng:** PR kịch bản (nhánh \`$lower/stage-1-script\`) của $ID chưa được merge. Merge xong mới chạy giai đoạn 2 (merge = duyệt kịch bản)."; exit 1; }

# Cổng "sẵn sàng sang giai đoạn 2" do workflow review ghi: chưa sẵn sàng thì không tự gen audio (tốn credit Vbee)
ready=$(python3 - "$ST" <<'PY'
import json, sys
g = json.load(open(sys.argv[1]))["stages"]["1"].get("ready_for_next")
print("unknown" if g is None else ("yes" if g.get("ok") else "no"))
PY
)
case "$ready" in
  yes) summary "- cổng sẵn sàng giai đoạn 2: đạt" ;;
  unknown) summary "- (cảnh báo) status.json không ghi cổng sẵn sàng; chạy tiếp vì PR đã merge" ;;
  no)
    if [ "${FORCE:-0}" = 1 ]; then summary "- (cảnh báo) cổng báo CHƯA sẵn sàng nhưng force=1 nên chạy tiếp"
    else summary "**Dừng:** cổng của giai đoạn 1 báo CHƯA SẴN SÀNG (xem auto-reports/ready-for-stage-2.md). Sửa rồi chạy lại, hoặc chạy tay với force=true nếu chủ kênh chấp nhận."; exit 1; fi ;;
esac

python3 $A/status.py finish "$ST" --stage 1 || exit 2
sh working-space/tools/ci/r2.sh put "$ST" "$PREFIX/status.json" >/dev/null 2>&1 || { summary "**Dừng:** không ghi được status.json"; exit 2; }
summary "- đã chốt giai đoạn 1 của $ID (PR đã merge = kịch bản được duyệt)"
