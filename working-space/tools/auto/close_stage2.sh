#!/usr/bin/env bash
# Chốt giai đoạn 2 trên R2 (status.json: giai đoạn 2 = done) khi PR video đã được merge. Chạy trước giai đoạn 3.
# Biến: EPISODE_ID (bắt buộc), MERGED=1 (workflow chạy từ sự kiện merge PR), DRY_RUN=1.
# Mã thoát: 0 đã chốt (hoặc đã chốt từ trước), 1 chưa được phép chốt, 2 lỗi hệ thống.
set -uo pipefail
cd "$(dirname "$0")/../../.."
A=working-space/tools/auto
summary() { echo "$*" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"; }
ID=${EPISODE_ID:?cần EPISODE_ID}
PREFIX="$ID"; [ "${DRY_RUN:-0}" = 1 ] && PREFIX="_dryrun/$ID"
ST="${RUNNER_TEMP:-/tmp}/status-$ID.json"
sh working-space/tools/ci/r2.sh exists "$PREFIX/status.json"; ex=$?
[ $ex -eq 0 ] || { summary "**Dừng:** không có hoặc không đọc được $PREFIX/status.json trên R2 (mã $ex)."; exit 2; }
sh working-space/tools/ci/r2.sh get "$PREFIX/status.json" "$ST" >/dev/null 2>&1 || { summary "**Dừng:** không tải được status.json"; exit 2; }

[ "$(python3 $A/status.py get "$ST" --stage 2 --field state)" = done ] && { summary "- giai đoạn 2 của $ID đã chốt từ trước"; exit 0; }
[ "$(python3 $A/status.py get "$ST" --stage 1 --field state)" = done ] || { summary "**Dừng:** giai đoạn 1 của $ID chưa chốt."; exit 1; }

lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
merged=0
if [ "${MERGED:-0}" = 1 ] || [ "${DRY_RUN:-0}" = 1 ]; then merged=1
else
  n=$(gh pr list --head "$lower/stage-2-video" --state merged --json number --jq length 2>/dev/null || echo 0)
  [ "${n:-0}" -gt 0 ] && merged=1
fi
[ $merged = 1 ] || { summary "**Dừng:** PR video (nhánh \`$lower/stage-2-video\`) của $ID chưa được merge. Merge xong mới chạy giai đoạn 3 (merge = duyệt video)."; exit 1; }

python3 $A/status.py finish "$ST" --stage 2 || exit 2
sh working-space/tools/ci/r2.sh put "$ST" "$PREFIX/status.json" >/dev/null 2>&1 || { summary "**Dừng:** không ghi được status.json"; exit 2; }
summary "- đã chốt giai đoạn 2 của $ID (PR đã merge = video được duyệt)"
