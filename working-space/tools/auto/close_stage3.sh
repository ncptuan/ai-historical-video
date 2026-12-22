#!/usr/bin/env bash
# Chốt giai đoạn 3 trên R2 (status.json: giai đoạn 3 = done) khi PR xuất bản đã được merge. Chạy khi PR xuất bản được merge.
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

[ "$(python3 $A/status.py get "$ST" --stage 3 --field state)" = done ] && { summary "- giai đoạn 3 của $ID đã chốt từ trước"; exit 0; }
[ "$(python3 $A/status.py get "$ST" --stage 2 --field state)" = done ] || { summary "**Dừng:** giai đoạn 2 của $ID chưa chốt."; exit 1; }

lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
merged=0
if [ "${MERGED:-0}" = 1 ] || [ "${DRY_RUN:-0}" = 1 ]; then merged=1
else
  n=$(gh pr list --head "$lower/stage-3-publish" --state merged --json number --jq length 2>/dev/null || echo 0)
  [ "${n:-0}" -gt 0 ] && merged=1
fi
[ $merged = 1 ] || { summary "**Dừng:** PR xuất bản (nhánh \`$lower/stage-3-publish\`) của $ID chưa được merge. Merge xong mới chốt (merge = duyệt gói đăng)."; exit 1; }

python3 $A/status.py finish "$ST" --stage 3 || exit 2
sh working-space/tools/ci/r2.sh put "$ST" "$PREFIX/status.json" >/dev/null 2>&1 || { summary "**Dừng:** không ghi được status.json"; exit 2; }
summary "- đã chốt giai đoạn 3 của $ID (PR đã merge = gói đăng được duyệt)"
