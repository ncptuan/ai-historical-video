#!/usr/bin/env bash
# Soạn bản nháp owner-review cho một tập từ auto-reports (Claude đọc báo cáo, đề xuất xử lý khoảng trống).
# Cần: EPISODE_ID, GH_TOKEN (đẩy nhánh), CLAUDE_CODE_OAUTH_TOKEN. Không đụng status.json, không mở PR.
set -uo pipefail
A=working-space/tools/auto
die() { echo "x  $*" >&2; { echo "**Lỗi:** $*"; } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"; exit 1; }
ID="${EPISODE_ID:-}"
printf '%s' "$ID" | grep -Eq '^[A-Za-z]+-[0-9]+$' || die "episode_id sai định dạng (ví dụ PS-06)"
lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
BRANCH="$lower/stage-1-script"
MAIN_SHA=$(git rev-parse HEAD)
git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1 || die "chưa có nhánh $BRANCH"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git fetch -q --depth 50 origin "$BRANCH" && git checkout -q -B "$BRANCH" "origin/$BRANCH" || die "không lấy được nhánh $BRANCH"
# Công cụ, skill, luật lấy từ main đang chạy; nội dung tập lấy từ nhánh (cùng nguyên tắc với stage1.sh)
keep=()
for p in .agents .claude CLAUDE.md working-space/tools working-space/rules working-space/docs/channel-spec.md working-space/docs/templates; do
  git cat-file -e "$MAIN_SHA:$p" 2>/dev/null && keep+=("$p")
done
git checkout "$MAIN_SHA" -- "${keep[@]}" || die "không phủ được công cụ từ main"
git reset -q -- "${keep[@]}"
D="working-space/episodes/scenario/$ID"
ls "$D/auto-reports"/*.md >/dev/null 2>&1 || die "không có $D/auto-reports/ trên nhánh $BRANCH"
OUT="${RUNNER_TEMP:-/tmp}/draft-review.out"
python3 $A/run_step.py --stage 1 --step draft-review --episode "$ID" > "$OUT" 2>&1; rc=$?
res=$(grep '^RESULT ' "$OUT" | tail -1)
{ echo "## Bản nháp owner-review: $ID"; echo "- ${res:-không có dòng RESULT}"; } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
[ $rc -eq 0 ] || { tail -20 "$OUT"; die "Claude lỗi (mã $rc). $res"; }
[ -s "$D/owner-review.draft.md" ] || die "Claude không tạo $D/owner-review.draft.md"
# Kiểm định dạng ngay: tên mục phải đúng tên bước
steps_list=$(python3 -c 'import json;print(" ".join(s["name"] for s in json.load(open("'$A'/stages.json"))["1"]["steps"]))')
chk=$(python3 $A/owner_review.py plan "$D/owner-review.draft.md" --steps "$steps_list" 2>&1); crc=$?
[ $crc -eq 0 ] || [ $crc -eq 3 ] || { echo "$chk"; die "bản nháp sai định dạng: $chk"; }
git add -- "$D/owner-review.draft.md"
git diff --cached --quiet && die "không có thay đổi"
git commit -q -m "$ID: bản nháp owner-review (run ${GITHUB_RUN_ID:-local})" && git push -q origin "$BRANCH" || die "không đẩy được nhánh $BRANCH"
{ echo "**Xong.** Mở \`$D/owner-review.draft.md\` trên nhánh \`$BRANCH\`, sửa, điền cảm nhận kịch bản, rồi đổi tên thành \`owner-review.md\` và chạy stage-1-script."; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 3000; } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
