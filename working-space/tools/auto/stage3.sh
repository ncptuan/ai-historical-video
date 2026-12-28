#!/usr/bin/env bash
# Giai đoạn 3 (xuất bản): gói đăng (tiêu đề, mô tả, thumbnail), hình rìa video dài, tagline short, ghép short, dựng video dài; đẩy lên R2; mở PR.
# Chạy trong .github/workflows/stage-3-publish.yml, tự chạy khi PR video (giai đoạn 2) được merge, hoặc chạy tay.
#
# Biến môi trường:
#   EPISODE_ID   tập cần chạy (bắt buộc, trừ DRY_RUN)
#   DRY_RUN=1    tập giả PS-99, R2 _dryrun/PS-99/, các bước ghi file giả, không gọi Claude/dựng
#   PHASE        all (mặc định) | claude | finish
#   REDO_STEPS   các bước làm lại (cách nhau dấu phẩy)      MARK_DONE   các bước đánh dấu đã xong
#   STOP_AFTER   dừng sau bước này, mở PR một phần         OWNER_NOTE  chỉ dẫn của chủ kênh cho các bước Claude
# PHASE: all = mọi bước tuần tự trong một job (chạy giả, chạy tay trên máy); claude = pack, side-scenes, taglines;
#        finish = kiểm short/video dài đã dựng trên R2 (job song song), chạy check_pack, mở PR.
set -uo pipefail
cd "$(dirname "$0")/../../.."
A=working-space/tools/auto
DRY=${DRY_RUN:-0}
RUN_ID=${RUN_ID:-${GITHUB_RUN_ID:-local}}
STAGE=3
PHASE=${PHASE:-all}
case "$PHASE" in all|claude|finish) ;; *) echo "PHASE phải là all, claude hoặc finish" >&2; exit 2 ;; esac
summary() { echo "$*" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"; }
die()     { summary "**Dừng:** $*"; exit 1; }
MAIN_SHA=$(git rev-parse HEAD)

# ---- 1. Tập
if [ "$DRY" = 1 ]; then
  ID=PS-99; PLAN=tests/auto/fixtures/dryrun_planning.md; TITLE="tập giả"
else
  [ -n "${EPISODE_ID:-}" ] || die "cần episode_id"
  sel=$(python3 $A/select_episode.py --episode "$EPISODE_ID"); rc=$?
  [ $rc -eq 0 ] || die "không tìm thấy $EPISODE_ID trong bảng planning (mã $rc): $sel"
  ID=$(printf '%s' "$sel" | python3 -c 'import json,sys; print(json.load(sys.stdin)["id"])')
  PLAN=$(printf '%s' "$sel" | python3 -c 'import json,sys; print(json.load(sys.stdin)["planning_file"])')
  TITLE=$(printf '%s' "$sel" | python3 -c 'import json,sys; print(json.load(sys.stdin)["title"])')
  [ -s "working-space/episodes/scenario/$ID/script/section_01/chapters.json" ] || die "main chưa có kế hoạch dựng của $ID (script/section_01/chapters.json). PR giai đoạn 2 đã merge chưa?"
fi
SUFFIX=$(python3 -c 'import json;print(json.load(open("'$A'/stages.json"))["3"]["branch_suffix"])')
DONE_STATUS=$(python3 -c 'import json;print(json.load(open("'$A'/stages.json"))["3"]["done_status"])')
lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
if [ "$DRY" = 1 ]; then BRANCH="dryrun-$lower/$SUFFIX"; PREFIX="_dryrun/$ID"; PRTAG="[DRY-RUN] "
else BRANCH="$lower/$SUFFIX"; PREFIX="$ID"; PRTAG=""; fi
summary "## Giai đoạn 3: $ID — $TITLE"
summary "- nhánh \`$BRANCH\`, R2 \`$PREFIX/\`, DRY_RUN=$DRY"

# ---- 2. Trạng thái trên R2
ST="${RUNNER_TEMP:-/tmp}/status-$ID.json"
sh working-space/tools/ci/r2.sh exists "$PREFIX/status.json"; ex=$?
[ $ex -eq 0 ] || die "không có hoặc không đọc được $PREFIX/status.json (mã $ex)"
sh working-space/tools/ci/r2.sh get "$PREFIX/status.json" "$ST" >/dev/null 2>&1 || die "không tải được status.json"
push_status() { sh working-space/tools/ci/r2.sh put "$ST" "$PREFIX/status.json" >/dev/null 2>&1 || die "không ghi được status.json lên R2"; }
[ "$(python3 $A/status.py get "$ST" --stage 2 --field state)" = done ] || die "giai đoạn 2 của $ID chưa chốt (merge PR video rồi chạy lại)"
python3 $A/status.py can-run "$ST" --stage $STAGE || die "giai đoạn 3 của $ID đang blocked (xem status.json). Gỡ bằng status.py unblock rồi chạy lại."

# ---- 3. Nhánh
if git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  mine=$(python3 $A/status.py get "$ST" --stage $STAGE --field branch)
  stt=$(python3 $A/status.py get "$ST" --stage $STAGE --field state)
  has_review=0
  if [ "$mine" = "$BRANCH" ] && [ "$stt" = awaiting_review ] && git fetch -q --depth 50 origin "$BRANCH" 2>/dev/null \
     && { git cat-file -e "origin/$BRANCH:working-space/episodes/scenario/$ID/owner-review.md" 2>/dev/null || [ -n "${REDO_STEPS:-}" ]; }; then has_review=1; fi
  if [ "$mine" = "$BRANCH" ] && { [ "$has_review" = 1 ] || { [ "$stt" != awaiting_review ] && [ "$stt" != done ]; }; }; then
    summary "- chạy tiếp trên nhánh dở dang \`$BRANCH\`"
    git fetch -q --depth 50 origin "$BRANCH" && git checkout -q -B "$BRANCH" "origin/$BRANCH" || die "không lấy được nhánh $BRANCH"
  else
    die "nhánh $BRANCH đã tồn tại (trạng thái $stt). Merge hoặc xoá nó trước; workflow không ghi đè."
  fi
else
  git checkout -q -b "$BRANCH" || die "không tạo được nhánh $BRANCH"
fi
# Công cụ, skill, luật luôn lấy từ bản main đang chạy; chỉ nội dung lấy từ nhánh. Không commit các file phủ.
overlay_tools() {
  local p keep=()
  for p in .agents .claude .github/actions CLAUDE.md working-space/tools working-space/rules working-space/docs/channel-spec.md working-space/publish/module; do
    git cat-file -e "$MAIN_SHA:$p" 2>/dev/null && keep+=("$p")
  done
  git checkout "$MAIN_SHA" -- "${keep[@]}" || die "không phủ được công cụ từ main ($MAIN_SHA)"
  git reset -q -- "${keep[@]}"
}
overlay_tools
# Ảnh evidence và intro/outtro nằm ở R2, không nằm trong git
if [ "$DRY" != 1 ]; then
  sh working-space/tools/ci/assets.sh pull "$ID" >/dev/null 2>&1 || die "không tải được ảnh evidence từ R2"
  sh working-space/tools/ci/assets.sh module-pull >/dev/null 2>&1 || die "không tải được intro/outtro từ R2"
fi
python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH" && push_status
. $A/git_save.sh
ensure_remote_branch

steps=$(python3 -c 'import json;print(" ".join(s["name"] for s in json.load(open("'$A'/stages.json"))["3"]["steps"]))')
if [ -n "${STOP_AFTER:-}" ]; then case " pack side-scenes taglines " in *" $STOP_AFTER "*) ;; *) die "stop_after chỉ nhận pack, side-scenes hoặc taglines (hai bước dựng short, long luôn chạy cùng nhau). Nhận: '$STOP_AFTER'" ;; esac; fi

# Review bản xuất bản của chủ kênh (owner-review.md trên nhánh): làm lại bước sớm nhất được nêu và mọi bước sau nó.
REVIEW_PATH="working-space/episodes/scenario/$ID/owner-review.md"
REVIEW_ACTIVE=0; REVIEW_REDO=""
if [ -f "$REVIEW_PATH" ]; then
  OR_ARGS=(--steps "$steps" --groups "$steps")
  rplan=$(python3 $A/owner_review.py plan "$REVIEW_PATH" "${OR_ARGS[@]}"); rrc=$?
  case $rrc in
    0) REVIEW_ACTIVE=1; export REVIEW_SCOPE=1
       REVIEW_REDO=$(printf '%s' "$rplan" | python3 -c 'import json,sys;print(" ".join(json.load(sys.stdin)["redo"]))')
       rsum=$(sha1sum "$REVIEW_PATH" | cut -c1-12); rmark="$PREFIX/applied-review-$rsum-s3"
       if sh working-space/tools/ci/r2.sh exists "$rmark"; then
         summary "- owner-review.md này đã được áp dụng từ lần chạy trước: chỉ chạy tiếp các bước còn dở"
       else
         for r in $REVIEW_REDO; do python3 $A/status.py step-pending "$ST" --stage $STAGE --step "$r"; done
         push_status
         printf 'applied %s run %s\n' "$rsum" "$RUN_ID" > "${RUNNER_TEMP:-/tmp}/rmark" && sh working-space/tools/ci/r2.sh put "${RUNNER_TEMP:-/tmp}/rmark" "$rmark" >/dev/null 2>&1 || die "không ghi được dấu áp dụng review lên R2"
         summary "- **áp dụng owner-review.md**: làm lại từ \`${REVIEW_REDO%% *}\` đến hết ($REVIEW_REDO)"
       fi ;;
    3) summary "- owner-review.md không có mục nào có nội dung, bỏ qua" ;;
    *) die "owner-review.md sai định dạng: $rplan" ;;
  esac
fi

for r in $(printf '%s' "${REDO_STEPS:-}" | tr ',' ' '); do
  case " $steps " in *" $r "*) ;; *) die "redo_step: không có bước '$r'. Các bước: $steps" ;; esac
  python3 $A/status.py step-pending "$ST" --stage $STAGE --step "$r"; summary "- làm lại bước $r theo yêu cầu"
done
for m in $(printf '%s' "${MARK_DONE:-}" | tr ',' ' '); do
  case " $steps " in *" $m "*) ;; *) die "mark_done: không có bước '$m'. Các bước: $steps" ;; esac
  python3 $A/status.py step-done "$ST" --stage $STAGE --step "$m"; summary "- bước $m: đánh dấu đã xong theo yêu cầu"
done
[ -n "${REDO_STEPS:-}${MARK_DONE:-}" ] && { python3 $A/status.py unblock "$ST" --stage $STAGE; python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH"; push_status; }

r2has() { sh working-space/tools/ci/r2.sh exists "$1"; }
chapters_on_disk() { for d in working-space/episodes/scenario/$ID/script/section_*; do [ -d "$d" ] && printf '%s\n' "${d##*section_}"; done; }
# Video chương nằm ở R2 (không vào git). Các bước Claude cần chúng (chapter_marks, check_pack).
pull_videos() {
  [ "$DRY" = 1 ] && return 0
  local n d
  for n in $(chapters_on_disk); do
    d="working-space/episodes/scenario/$ID/script/section_$n"
    [ -s "$d/video.mp4" ] || sh working-space/tools/ci/r2.sh get "$ID/video/ch$n/video.mp4" "$d/video.mp4" >/dev/null 2>&1 || die "chương $n chưa có video trên R2 ($ID/video/ch$n/video.mp4)"
  done
}

BUILD_WARN=""
if [ "$PHASE" = finish ]; then
  for k in short long; do
    r2has "$PREFIX/publish/built-$k-$RUN_ID" || die "bước $k chưa dựng xong trong lần chạy này (job $k lỗi?)"
  done
  for n in $(chapters_on_disk); do r2has "$PREFIX/publish/short/chuong_$n/video.mp4" || die "short chương $n chưa có trên R2"; done
  r2has "$PREFIX/publish/long/video.mp4" || die "video dài chưa có trên R2"
  for k in short long; do python3 $A/status.py step-done "$ST" --stage $STAGE --step "$k"; done
  push_status
fi

git config user.name  "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
add_paths() { for p in "$@"; do [ -e "$p" ] && git add -- "$p"; done; return 0; }
# Chỉ văn bản và thumbnail (jpg) vào git; mp4 bị .gitignore chặn, nằm ở R2.
WIP_PATHS=("working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/publish/media/$ID")
save_wip() {
  add_paths "${WIP_PATHS[@]}"
  git diff --cached --quiet || git commit -q -m "${PRTAG}$ID giai đoạn 3: dở dang (run $RUN_ID)"
  push_or_backup "${WIP_PATHS[@]}"
}

# ---- 4. Các bước
LOGNAME="stage3-$RUN_ID-$PHASE.log"; LOG="${RUNNER_TEMP:-/tmp}/$LOGNAME"; : > "$LOG"
upload_log() { [ -s "$LOG" ] && sh working-space/tools/ci/r2.sh put "$LOG" "$PREFIX/logs/$LOGNAME" >/dev/null 2>&1; return 0; }
trap upload_log EXIT
ORIG_NOTE="${OWNER_NOTE:-}"
PARTIAL=0
case "$PHASE" in
  claude) loop_steps="pack side-scenes taglines" ;;
  finish) loop_steps="" ;;
  *)      loop_steps="$steps" ;;
esac
[ -n "$loop_steps" ] && pull_videos
for s in $loop_steps; do
  if python3 $A/status.py is-done "$ST" --stage $STAGE --step "$s"; then summary "- $s: đã xong từ trước, bỏ qua"
  else
    OUT="${RUNNER_TEMP:-/tmp}/step-$s.out"; echo "== $s ==" >> "$LOG"
    runcmd=$(python3 -c 'import json,sys;print(next((x.get("run","") for x in json.load(open("'$A'/stages.json"))["3"]["steps"] if x["name"]==sys.argv[1]),""))' "$s")
    export OWNER_NOTE="$ORIG_NOTE"
    if [ "$REVIEW_ACTIVE" = 1 ]; then
      case " $REVIEW_REDO " in *" $s "*) export OWNER_NOTE="$(python3 $A/owner_review.py note "$REVIEW_PATH" "$s" "${OR_ARGS[@]}")${ORIG_NOTE:+
$ORIG_NOTE}" ;; esac
    fi
    export TRANSCRIPT="${RUNNER_TEMP:-/tmp}/transcript-$s.jsonl"
    if [ -n "$runcmd" ] && [ "$DRY" != 1 ]; then
      bash -c "${runcmd//\{ID\}/$ID}" > "$OUT" 2>&1; src=$?
    else
      DRY_RUN=$DRY REDO=0 python3 $A/run_step.py --stage $STAGE --step "$s" --episode "$ID" > "$OUT" 2>&1; src=$?
    fi
    cat "$OUT" >> "$LOG"
    overlay_tools
    [ -s "$TRANSCRIPT" ] && sh working-space/tools/ci/r2.sh put "$TRANSCRIPT" "$PREFIX/logs/transcript3-$s-$RUN_ID.jsonl" >/dev/null 2>&1
    res=$(grep '^RESULT ' "$OUT" | tail -1)
    if [ $src -ne 0 ]; then
      kind=$(printf '%s' "$res" | sed -n 's/.*kind=\([a-z]*\).*/\1/p'); kind=${kind:-other}
      out=$(python3 $A/status.py fail "$ST" --stage $STAGE --kind "$kind" --message "bước $s mã $src: $(tail -c 300 "$OUT")")
      push_status; upload_log; save_wip
      die "bước $s lỗi (mã $src, loại $kind, $out): $(tail -n 4 "$OUT" | tr '\n' ' ')"
    fi
    summary "- $s: xong ${res:+($res)}"
    if [ "$DRY" != 1 ]; then
      rd="working-space/episodes/scenario/$ID/auto-reports-stage3"; mkdir -p "$rd"
      { echo "# Báo cáo giai đoạn 3: bước $s (${res:-không rõ})"; echo; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 20000; } > "$rd/$s.md"
      { echo "<details><summary>Báo cáo: $s</summary>"; echo; echo '```'; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 6000; echo '```'; echo "</details>"; } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
    fi
    den=$(grep '^PERMISSION_DENIALS ' "$OUT" | tail -1); [ -n "$den" ] && summary "  - **Bị từ chối quyền:** ${den#PERMISSION_DENIALS }"
    save_wip || die "bước $s: không lưu được lên $BRANCH"
    python3 $A/status.py step-done "$ST" --stage $STAGE --step "$s" && push_status
  fi
  if [ -n "${STOP_AFTER:-}" ] && [ "$s" = "$STOP_AFTER" ]; then PARTIAL=1; summary "- dừng sau bước $s theo yêu cầu (STOP_AFTER)"; break; fi
done

# Review đã áp dụng xong phần Claude thì cất vào owner-reviews/ (các bước dựng sau không đọc file này).
if [ "$REVIEW_ACTIVE" = 1 ] && [ "$PARTIAL" != 1 ] && [ "$PHASE" != finish ]; then
  mkdir -p "working-space/episodes/scenario/$ID/owner-reviews"
  mv "$REVIEW_PATH" "working-space/episodes/scenario/$ID/owner-reviews/review-publish-$RUN_ID.md"
  summary "- owner-review.md đã áp dụng, cất ở owner-reviews/review-publish-$RUN_ID.md"
fi

# Pha claude xong: lưu văn bản và thumbnail lên nhánh, các job short/long song song lấy từ đó; PR do pha finish mở.
if [ "$PHASE" = claude ] && [ "$PARTIAL" != 1 ]; then
  save_wip || die "không lưu được lên $BRANCH"; summary "- đã lưu gói đăng lên nhánh \`$BRANCH\`, chờ các job ghép short và dựng video dài"; exit 0
fi

# Pha finish: kiểm tra gói đăng bằng check_pack.py (lỗi không chặn PR nhưng được ghi vào mô tả PR để chủ kênh thấy)
CHECK_NOTE=""
if [ "$DRY" != 1 ] && { [ "$PHASE" = finish ] || [ "$PHASE" = all ]; }; then
  pull_videos
  chk=$(uv run .agents/skills/channel-publish-pack/scripts/check_pack.py "$ID" 2>&1); crc=$?
  if [ $crc -ne 0 ]; then CHECK_NOTE="**check_pack.py báo lỗi (mã $crc):**
\`\`\`
$(printf '%s' "$chk" | tail -n 25)
\`\`\`"; summary "$CHECK_NOTE"; else summary "- check_pack.py: đạt"; fi
  if sh working-space/tools/ci/r2.sh get "$PREFIX/publish/long/report-$RUN_ID.json" "${RUNNER_TEMP:-/tmp}/long-report.json" >/dev/null 2>&1; then
    BUILD_WARN=$(python3 - "${RUNNER_TEMP:-/tmp}/long-report.json" <<'PY' 2>/dev/null || true
import json, sys
j = json.load(open(sys.argv[1]))
w = j.get("description_warnings") or []
if w:
    print("**Mô tả video dài chưa khớp mốc chương:**\n" + "\n".join("- " + str(x) for x in w))
PY
)
    [ -n "$BUILD_WARN" ] && summary "$BUILD_WARN"
  fi
fi

# ---- 5. Status trong bảng, commit, đẩy nhánh, mở PR
[ "$PARTIAL" = 1 ] || python3 $A/set_status.py "$PLAN" "$ID" "$DONE_STATUS" || die "không đổi được cột Status của $ID trong $PLAN"
add_paths "$PLAN" "working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/publish/media/$ID"
if ! git diff --cached --quiet; then
  git commit -q -m "${PRTAG}$ID giai đoạn 3: xuất bản (run $RUN_ID)" || die "commit lỗi"
elif ! has_branch_commits; then
  if [ "$PARTIAL" = 1 ]; then summary "**Không có gì mới để commit.**"; exit 0; fi
  [ "$PHASE" = finish ] || die "không có thay đổi nào để commit"
fi
push_or_backup "${WIP_PATHS[@]}" || die "không đẩy được nhánh $BRANCH"

body="Giai đoạn 3 (xuất bản) của **$ID — $TITLE**.

- Gói đăng (tiêu đề, mô tả, thumbnail, caption) nằm trong \`working-space/publish/media/$ID/\` (xem README.md trong đó). Video short và video dài nằm ở R2 \`$ID/publish/\`; xem bằng link tạm: chạy \`sh working-space/tools/ci/r2.sh review-links $ID\` trên máy.
- Merge PR này = duyệt gói đăng. Việc đăng lên YouTube, TikTok, Reels do chủ kênh làm tay.
- Báo cáo từng bước: \`working-space/episodes/scenario/$ID/auto-reports-stage3/\`. Quyết định tự chọn của Claude: \`working-space/episodes/scenario/$ID/decision-log.md\`.
- Chưa ưng: chép \`working-space/docs/templates/owner-review-publish.md\` thành \`working-space/episodes/scenario/$ID/owner-review.md\` trên nhánh \`$BRANCH\`, viết ý kiến vào mục của từng bước, rồi chạy lại workflow stage-3-publish với episode_id=$ID. Hoặc sửa thẳng file trên nhánh.
${CHECK_NOTE:+
$CHECK_NOTE}
${BUILD_WARN:+
$BUILD_WARN}
${PRTAG:+
**Đây là chạy thử (DRY-RUN): file là file giả. Đóng PR và xoá nhánh, đừng merge.**}"
PARTTAG=""; [ "$PARTIAL" = 1 ] && PARTTAG="(một phần: tới bước $STOP_AFTER) "
if url=$(gh pr view "$BRANCH" --json url --jq .url 2>/dev/null); then
  gh pr edit "$BRANCH" --title "${PRTAG}${PARTTAG}$ID: xuất bản (giai đoạn 3)" --body "$body" >/dev/null 2>&1 || summary "(cảnh báo: không cập nhật được tiêu đề PR)"
fi
[ -n "${url:-}" ] || url=$(gh pr create --base main --head "$BRANCH" --title "${PRTAG}${PARTTAG}$ID: xuất bản (giai đoạn 3)" --body "$body") || die "không tạo được PR"
if [ "$PARTIAL" = 1 ]; then python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH"; else python3 $A/status.py review "$ST" --stage $STAGE --branch "$BRANCH" --pr "$url"; fi
push_status
upload_log
summary "**Xong.** PR: $url"
