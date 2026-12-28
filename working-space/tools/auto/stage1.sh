#!/usr/bin/env bash
# Giai đoạn 1 (kịch bản): chọn tập, tạo nhánh, chạy từng bước, đẩy lên R2, mở PR.
# Chạy trong workflow .github/workflows/stage-1-script.yml; cần khoá R2, GH_TOKEN, git đã có quyền đẩy.
#
# Biến môi trường:
#   DRY_RUN=1       dùng bảng giả tests/auto/fixtures/dryrun_planning.md (tập PS-99), các bước AI ghi file giả,
#                   trạng thái lưu ở R2 _dryrun/PS-99/, nhánh dryrun-ps-99/..., PR có tiền tố [DRY-RUN].
#   PLANNING_FILE   bảng planning cần đọc (mặc định theo auto-workflow.config.json)
#   EPISODE_ID      ép chạy một tập (bỏ qua ⏸ và kiểm tra nhánh đang mở)
#   REDO_STEPS      các bước cần làm lại, cách nhau bằng dấu phẩy (ví dụ research,evidence): đánh dấu chưa xong rồi chạy lại
#   MARK_DONE       các bước đánh dấu ĐÃ XONG mà không chạy lại (kết quả đã nằm trên nhánh); vẫn chạy lệnh kiểm tra của bước
#   STOP_AFTER      dừng sau bước này (ví dụ research) rồi mở PR "một phần"; dùng để thử một bước thật
#   RUN_ID          mã lần chạy (mặc định $GITHUB_RUN_ID)
set -uo pipefail
cd "$(dirname "$0")/../../.."
A=working-space/tools/auto
DRY=${DRY_RUN:-0}
RUN_ID=${RUN_ID:-${GITHUB_RUN_ID:-local}}
STAGE=1
summary() { echo "$*" | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"; }
die()     { summary "**Dừng:** $*"; exit 1; }

# Commit của main mà workflow này đang chạy. Công cụ, skill và luật luôn lấy từ commit này (xem overlay_tools).
MAIN_SHA=$(git rev-parse HEAD)

# ---- 1. Chọn tập
sel_args=()
if [ "$DRY" = 1 ]; then
  sel_args+=(--planning-file tests/auto/fixtures/dryrun_planning.md --episode PS-99)
else
  [ -n "${PLANNING_FILE:-}" ] && sel_args+=(--planning-file "$PLANNING_FILE")
  if [ -n "${EPISODE_ID:-}" ]; then sel_args+=(--episode "$EPISODE_ID"); else sel_args+=(--check-open); fi
fi
sel=$(python3 $A/select_episode.py "${sel_args[@]}"); rc=$?
case $rc in
  0) ;;
  3) die "không còn tập nào ở trạng thái ⬜ (hết tập hoặc đều ⏸). Thêm tập vào bảng hoặc chạy tay với episode_id." ;;
  4) # Chạy theo lịch (cron): còn tập chưa xong thì bỏ qua êm, không báo đỏ. Chạy tay thì dừng như cũ.
     if [ "${CRON_RUN:-0}" = 1 ]; then summary "**Bỏ qua lượt chạy theo lịch:** đang có tập chưa xong ($sel). Merge hoặc đóng PR của tập đó, lượt sau sẽ chạy tiếp. Không có gì sai."; exit 0; fi
     die "đang có nhánh giai đoạn mở dở: $sel. Merge hoặc đóng PR đó trước." ;;
  *) die "chọn tập lỗi (mã $rc): $sel" ;;
esac
ID=$(printf '%s' "$sel" | python3 -c 'import json,sys; print(json.load(sys.stdin)["id"])')
PLAN=$(printf '%s' "$sel" | python3 -c 'import json,sys; print(json.load(sys.stdin)["planning_file"])')
TITLE=$(printf '%s' "$sel" | python3 -c 'import json,sys; print(json.load(sys.stdin)["title"])')
SUFFIX=$(python3 -c 'import json;print(json.load(open("'$A'/stages.json"))["1"]["branch_suffix"])')
DONE_STATUS=$(python3 -c 'import json;print(json.load(open("'$A'/stages.json"))["1"]["done_status"])')
lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
if [ "$DRY" = 1 ]; then BRANCH="dryrun-$lower/$SUFFIX"; PREFIX="_dryrun/$ID"; PRTAG="[DRY-RUN] "
else BRANCH="$lower/$SUFFIX"; PREFIX="$ID"; PRTAG=""; fi
summary "## Giai đoạn 1: $ID — $TITLE"
summary "- nhánh \`$BRANCH\`, R2 \`$PREFIX/\`, DRY_RUN=$DRY"

# ---- 2. Trạng thái trên R2 (phân biệt "chưa có" với "không hỏi được")
ST="${RUNNER_TEMP:-/tmp}/status-$ID.json"
sh working-space/tools/ci/r2.sh exists "$PREFIX/status.json"; ex=$?
case $ex in
  0) sh working-space/tools/ci/r2.sh get "$PREFIX/status.json" "$ST" >/dev/null 2>&1 || die "không tải được status.json" ;;
  1) python3 $A/status.py init "$ST" --episode "$ID" --planning-file "$PLAN" ;;
  *) die "không hỏi được R2 (lỗi mạng hoặc khoá). Không tạo status mới để tránh ghi đè." ;;
esac
push_status() { sh working-space/tools/ci/r2.sh put "$ST" "$PREFIX/status.json" >/dev/null 2>&1 || die "không ghi được status.json lên R2"; }
python3 $A/status.py can-run "$ST" --stage $STAGE || die "giai đoạn 1 của $ID đang blocked (xem status.json). Gỡ bằng status.py unblock rồi chạy lại."

# ---- 3. Nhánh. Nhánh đã có: chỉ chạy tiếp nếu đó đúng là nhánh dở dang của chính giai đoạn này (status ghi nhớ), không thì dừng.
if git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  mine=$(python3 $A/status.py get "$ST" --stage $STAGE --field branch)
  stt=$(python3 $A/status.py get "$ST" --stage $STAGE --field state)
  REVIEW_PATH="working-space/episodes/scenario/$ID/owner-review.md"
  has_review=0
  if [ "$mine" = "$BRANCH" ] && [ "$stt" = awaiting_review ] && git fetch -q --depth 50 origin "$BRANCH" 2>/dev/null \
     && { git cat-file -e "origin/$BRANCH:$REVIEW_PATH" 2>/dev/null || { [ "${SCOPE:-full}" = review ] && [ -n "${REDO_STEPS:-}" ]; }; }; then has_review=1; fi
  if [ "$mine" = "$BRANCH" ] && { [ "$has_review" = 1 ] || { [ "$stt" != awaiting_review ] && [ "$stt" != done ]; }; }; then
    summary "- chạy tiếp trên nhánh dở dang \`$BRANCH\`"
    git fetch -q --depth 50 origin "$BRANCH" && git checkout -q -B "$BRANCH" "origin/$BRANCH" || die "không lấy được nhánh $BRANCH"
  else
    die "nhánh $BRANCH đã tồn tại trên GitHub (trạng thái $stt). Merge hoặc xoá nó trước; workflow không ghi đè."
  fi
else
  git checkout -q -b "$BRANCH" || die "không tạo được nhánh $BRANCH"
fi
# Nhánh giai đoạn có thể tạo từ một bản main CŨ. Phủ lại công cụ, skill, luật kênh từ bản main đang chạy để các sửa đổi mới có hiệu lực;
# chỉ nội dung (nghiên cứu, kịch bản...) lấy từ nhánh. Các file phủ không bị commit (chỉ thêm đường dẫn nội dung).
overlay_tools() {
  local p keep=()
  for p in .agents .claude CLAUDE.md working-space/tools working-space/rules working-space/docs/channel-spec.md; do
    git cat-file -e "$MAIN_SHA:$p" 2>/dev/null && keep+=("$p")
  done
  # Bảng phiên âm chung (tools/voice/pronounce.json) là bảng chủ kênh dùng khi gen audio: các bước Claude được thêm tên riêng vào đó,
  # nên giữ bản đang có trên đĩa (của nhánh, kèm phần Claude vừa thêm) thay vì phủ bằng main; nó được commit cùng PR.
  local pj=working-space/tools/voice/pronounce.json pjsave="${RUNNER_TEMP:-/tmp}/pronounce.keep.json"
  [ -f "$pj" ] && cp "$pj" "$pjsave"
  git checkout "$MAIN_SHA" -- "${keep[@]}" || die "không phủ được công cụ từ main ($MAIN_SHA)"
  [ -f "$pjsave" ] && cp "$pjsave" "$pj" && rm -f "$pjsave"
  git reset -q -- "${keep[@]}"   # bỏ khỏi index: chỉ để trên đĩa, không commit
}
overlay_tools
# Ảnh evidence nằm ở R2, không nằm trong git
pull_images() { [ "$DRY" = 1 ] || sh working-space/tools/ci/assets.sh pull "$ID" "$PREFIX" >/dev/null 2>&1 || die "không tải được ảnh evidence từ R2"; }
push_images() { [ "$DRY" = 1 ] || sh working-space/tools/ci/assets.sh push "$ID" "$PREFIX" >/dev/null 2>&1; }
pull_images
python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH" && push_status
# Tạo nhánh trên GitHub NGAY khi main chưa đổi. Nếu đợi tới cuối run mà main đã đổi .github/workflows/ trong lúc chạy,
# GitHub từ chối đẩy nhánh mới ("without `workflows` permission") và mất kết quả. Nhánh đã có thì không bị.
git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1 || git push -q origin "$BRANCH" || die "không tạo được nhánh $BRANCH trên GitHub"

# Phạm vi chạy: full = mọi bước trừ bước chỉ dùng ở review; review = chỉ evidence và kịch bản (không làm lại research, outline), theo owner-review.md.
SCOPE="${SCOPE:-full}"
case "$SCOPE" in full|review) ;; *) die "SCOPE phải là full hoặc review" ;; esac
scope_steps=$(python3 $A/steps_for_scope.py "$SCOPE" names) || die "không đọc được danh sách bước"
OR_ARGS=(--steps "$scope_steps")
if [ "$SCOPE" = review ]; then
  export REVIEW_SCOPE=1
  [ -f "working-space/episodes/scenario/$ID/owner-review.md" ] || [ -n "${REDO_STEPS:-}" ] || die "chế độ review cần working-space/episodes/scenario/$ID/owner-review.md trên nhánh $BRANCH (hoặc điền redo_step để làm lại một bước)"
  OR_ARGS+=(--groups "$(python3 $A/steps_for_scope.py review groups)" --ignore "$(python3 $A/steps_for_scope.py review skipped)" --alias "write=script")
  # Các bước ngoài phạm vi review (research, outline, write...) coi như đã xong: kết quả của chúng đã nằm trên nhánh.
  for k in $(python3 $A/steps_for_scope.py review skipped); do
    python3 $A/status.py is-done "$ST" --stage $STAGE --step "$k" || python3 $A/status.py step-done "$ST" --stage $STAGE --step "$k"
  done
  push_status
  summary "- **chế độ review**: chỉ chạy $scope_steps (research, outline, write coi như đã xong)"
fi

# stop_after sai tên thì vòng lặp sẽ không bao giờ dừng và chạy hết mọi bước (tốn quota): chặn từ đầu.
if [ -n "${STOP_AFTER:-}" ]; then
  valid_stop="$scope_steps"
  case " $valid_stop " in *" $STOP_AFTER "*) ;; *) die "stop_after: không có bước '$STOP_AFTER'. Các bước: $valid_stop" ;; esac
fi

# Review của chủ kênh (owner-review.md trên nhánh): làm lại bước sớm nhất được nêu và mọi bước sau nó, theo chỉ dẫn trong file.
REVIEW_PATH="working-space/episodes/scenario/$ID/owner-review.md"
REVIEW_ACTIVE=0
if [ -f "$REVIEW_PATH" ]; then
  steps_list="$scope_steps"
  rplan=$(python3 $A/owner_review.py plan "$REVIEW_PATH" "${OR_ARGS[@]}"); rrc=$?
  case $rrc in
    0) REVIEW_ACTIVE=1
       ign=$(printf '%s' "$rplan" | python3 -c 'import json,sys;print(" ".join(json.load(sys.stdin).get("ignored",[])))')
       [ -n "$ign" ] && summary "- mục bị bỏ qua ở chế độ review (không chạy lại): $ign"
       REVIEW_REDO=$(printf '%s' "$rplan" | python3 -c 'import json,sys;print(" ".join(json.load(sys.stdin)["redo"]))')
       # Dấu trên R2 (theo nội dung file) để chạy lại sau lỗi giữa chừng không đánh dấu lại các bước đã làm xong theo review này.
       rsum=$(sha1sum "$REVIEW_PATH" | cut -c1-12); rmark="$PREFIX/applied-review-$rsum-$SCOPE"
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
ORIG_NOTE="${OWNER_NOTE:-}"

# Làm lại bước theo yêu cầu: đánh dấu chưa xong để vòng lặp bên dưới chạy lại. Chỉ bước nêu tên, không đụng bước khác.
if [ -n "${REDO_STEPS:-}" ]; then
  valid="$scope_steps"
  for r in $(printf '%s' "$REDO_STEPS" | tr ',' ' '); do
    case " $valid " in *" $r "*) ;; *) die "redo_step: không có bước '$r'. Các bước: $valid" ;; esac
    python3 $A/status.py step-pending "$ST" --stage $STAGE --step "$r"
    summary "- làm lại bước $r theo yêu cầu"
  done
  push_status
fi

# Lưu phần đã làm lên nhánh khi dừng giữa chừng, để chạy tiếp không mất file của các bước đã xong.
git config user.name  "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
# Chỉ thêm đường dẫn đã tồn tại (git add dừng cả lệnh nếu một đường dẫn không có).
add_paths() { for p in "$@"; do [ -e "$p" ] && git add -- "$p"; done; return 0; }
save_wip() {
  push_images || summary "(cảnh báo: không đưa được ảnh evidence lên R2)"
  add_paths "working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/episodes/evidences/$ID" "working-space/tools/voice/pronounce.json"
  git diff --cached --quiet || git commit -q -m "${PRTAG}$ID giai đoạn 1: dở dang (run $RUN_ID)"
  git push -q origin "$BRANCH" 2>/dev/null || summary "(cảnh báo: không đẩy được phần dở dang lên $BRANCH)"
}

# ---- 4. Các bước AI, bỏ qua bước đã xong
steps="$scope_steps"
LOG="${RUNNER_TEMP:-/tmp}/stage1-$RUN_ID.log"
: > "$LOG"
# Luôn tải log lên R2 khi kết thúc, dù thành công, lỗi hay "không có gì mới".
upload_log() { [ -s "$LOG" ] && sh working-space/tools/ci/r2.sh put "$LOG" "$PREFIX/logs/stage1-$RUN_ID.log" >/dev/null 2>&1; return 0; }
trap upload_log EXIT
run_check() {   # $1 = tên bước. Mã 0 nếu bước không có kiểm tra hoặc kiểm tra đạt.
  local chk
  chk=$(python3 -c 'import json,sys;print(next((x.get("check","") for x in json.load(open("'$A'/stages.json"))["1"]["steps"] if x["name"]==sys.argv[1]),""))' "$1")
  [ -n "$chk" ] && [ "$DRY" != 1 ] || return 0
  chk=${chk//\{ID\}/$ID}
  chkout=$(bash -c "$chk" 2>&1); crc=$?
  echo "== kiểm tra $1 ==" >> "$LOG"; echo "$chkout" >> "$LOG"
  if [ $crc -ne 0 ]; then
    out=$(python3 $A/status.py fail "$ST" --stage $STAGE --kind other --message "kiểm tra $1 không đạt: $(printf '%s' "$chkout" | tail -c 300)")
    push_status; save_wip
    die "kiểm tra sau bước $1 KHÔNG ĐẠT ($out): $(printf '%s' "$chkout" | tail -n 5 | tr '\n' ' ')"
  fi
  summary "  - kiểm tra $1: đạt ($(printf '%s' "$chkout" | tail -n 1))"
}

# Đánh dấu xong không chạy lại: dùng khi kết quả của bước đã nằm trên nhánh (ví dụ bước xong nhưng khâu xử lý sau đó lỗi).
if [ -n "${MARK_DONE:-}" ]; then
  for m in $(printf '%s' "$MARK_DONE" | tr ',' ' '); do
    case " $steps " in *" $m "*) ;; *) die "mark_done: không có bước '$m'. Các bước: $steps" ;; esac
    run_check "$m"
    python3 $A/status.py step-done "$ST" --stage $STAGE --step "$m"
    summary "- bước $m: đánh dấu đã xong theo yêu cầu (không chạy lại)"
  done
  python3 $A/status.py unblock "$ST" --stage $STAGE      # xoá bộ đếm lỗi
  python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH"
  push_status
fi

PARTIAL=0
for s in $steps; do
  if python3 $A/status.py is-done "$ST" --stage $STAGE --step "$s"; then summary "- $s: đã xong từ trước, bỏ qua"
  else
    OUT="${RUNNER_TEMP:-/tmp}/step-$s.out"
    echo "== $s ==" >> "$LOG"
    redo=0; case ",${REDO_STEPS:-}," in *",$s,"*) redo=1 ;; esac
    export OWNER_NOTE="$ORIG_NOTE"
    if [ "$REVIEW_ACTIVE" = 1 ]; then
      case " $REVIEW_REDO " in *" $s "*) redo=1; export OWNER_NOTE="$(python3 $A/owner_review.py note "$REVIEW_PATH" "$s" "${OR_ARGS[@]}")${ORIG_NOTE:+
$ORIG_NOTE}" ;; esac
    fi
    [ "$SCOPE" = review ] && redo=0     # review: chỉ làm theo chỉ dẫn của chủ kênh, không dùng lời nhắc "làm lại cho đủ"
    export TRANSCRIPT="${RUNNER_TEMP:-/tmp}/transcript-$s.jsonl"
    DRY_RUN=$DRY REDO=$redo python3 $A/run_step.py --stage $STAGE --step "$s" --episode "$ID" > "$OUT" 2>&1; src=$?
    cat "$OUT" >> "$LOG"
    overlay_tools      # Claude không được để lại sửa đổi trong công cụ/skill/bảng phiên âm chung: trả về đúng bản main sau mỗi bước
    [ -s "$TRANSCRIPT" ] && sh working-space/tools/ci/r2.sh put "$TRANSCRIPT" "$PREFIX/logs/transcript-$s-$RUN_ID.jsonl" >/dev/null 2>&1
    res=$(grep '^RESULT ' "$OUT" | tail -1)
    if [ $src -ne 0 ]; then
      kind=$(printf '%s' "$res" | sed -n 's/.*kind=\([a-z]*\).*/\1/p'); kind=${kind:-other}
      out=$(python3 $A/status.py fail "$ST" --stage $STAGE --kind "$kind" --message "bước $s mã $src: $(tail -c 300 "$OUT")")
      push_status
      sh working-space/tools/ci/r2.sh put "$LOG" "$PREFIX/logs/stage1-$RUN_ID.log" >/dev/null 2>&1 || true
      save_wip
      die "bước $s lỗi (mã $src, loại $kind, $out). Xem log trên R2 $PREFIX/logs/."
    fi
    run_check "$s"
    push_images || die "không đưa được ảnh evidence lên R2 sau bước $s"
    python3 $A/status.py step-done "$ST" --stage $STAGE --step "$s" && push_status
    summary "- $s: xong ${res:+($res)}"
    # Báo cáo của Claude cho bước này (để chủ kênh đọc ngay trong Summary, khỏi mở log trên R2)
    if [ "$DRY" != 1 ] && [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
      { echo "<details><summary>Báo cáo của Claude: $s</summary>"; echo; echo '```'; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 6000; echo '```'; echo "</details>"; } >> "$GITHUB_STEP_SUMMARY"
    fi
    # Lưu báo cáo vào nhánh để chủ kênh đọc ở PR sau khi chạy hết (không chỉ trong Summary)
    if [ "$DRY" != 1 ]; then
      rd="working-space/episodes/scenario/$ID/auto-reports"; mkdir -p "$rd"
      { echo "# Báo cáo của Claude: bước $s (${res:-không rõ})"; echo; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 20000; } > "$rd/$s.md"
    fi
    errs=$(grep '^TOOL_ERROR ' "$OUT" | head -8)
    if [ -n "$errs" ]; then { echo "<details><summary>Lệnh của Claude bị lỗi ($s)</summary>"; echo; echo '```'; echo "${errs//TOOL_ERROR /}"; echo '```'; echo "</details>"; } | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}" >/dev/null; fi
    den=$(grep '^PERMISSION_DENIALS ' "$OUT" | tail -1); [ -n "$den" ] && summary "  - **Bị từ chối quyền:** ${den#PERMISSION_DENIALS }"
  fi
  if [ -n "${STOP_AFTER:-}" ] && [ "$s" = "$STOP_AFTER" ]; then PARTIAL=1; summary "- dừng sau bước $s theo yêu cầu (STOP_AFTER)"; break; fi
done

# Review đã áp dụng xong cả chuỗi thì cất vào owner-reviews/ để không bị áp lại. Dừng giữa chừng (STOP_AFTER) thì giữ nguyên.
if [ "$REVIEW_ACTIVE" = 1 ] && [ "$PARTIAL" != 1 ]; then
  mkdir -p "working-space/episodes/scenario/$ID/owner-reviews"
  mv "$REVIEW_PATH" "working-space/episodes/scenario/$ID/owner-reviews/review-$RUN_ID.md"
  summary "- owner-review.md đã áp dụng, cất ở owner-reviews/review-$RUN_ID.md"
fi

# Cổng "sẵn sàng sang giai đoạn 2 (gen audio)": kiểm mọi bước và chất lượng, ghi auto-reports/ready-for-stage-2.md và status.json.
# Không chặn workflow (PR vẫn được mở), nhưng PR mang nhãn rõ nếu chưa sẵn sàng.
READYTAG=""; READY_LINE=""
if [ "$PARTIAL" != 1 ] && [ "$DRY" != 1 ]; then
  rd="working-space/episodes/scenario/$ID/auto-reports"; mkdir -p "$rd"
  python3 $A/check_voice_ready.py "$ID" --out "$rd/voice-ready.md" >/dev/null
  gate_steps=$(python3 $A/steps_for_scope.py full names)
  [ "$SCOPE" = review ] && gate_steps="$gate_steps $(python3 $A/steps_for_scope.py review names)"
  gate=$(python3 $A/check_stage1_ready.py "$ID" --status "$ST" --steps "$gate_steps" --out "$rd/ready-for-stage-2.md"); grc=$?
  if [ $grc -eq 0 ]; then
    python3 $A/status.py ready "$ST" --stage $STAGE --value yes --message "cổng đạt (run $RUN_ID)"
    summary "- **cổng giai đoạn 2:** SẴN SÀNG gen audio"
    READY_LINE="- **Cổng giai đoạn 2: SẴN SÀNG** (xem \`$rd/ready-for-stage-2.md\`)."
  else
    python3 $A/status.py ready "$ST" --stage $STAGE --value no --message "$(printf '%s' "$gate" | grep -c '❌') mục chặn (run $RUN_ID)"
    READYTAG="[CHƯA SẴN SÀNG GĐ2] "
    summary "- **cổng giai đoạn 2:** CHƯA SẴN SÀNG, xem bên dưới"
    READY_LINE="- **Cổng giai đoạn 2: CHƯA SẴN SÀNG.** Xem \`$rd/ready-for-stage-2.md\`, ghi ý kiến vào \`owner-review.md\` rồi chạy lại Stage 1 review. Đừng merge cho tới khi sẵn sàng."
  fi
  { echo "<details open><summary>Cổng giai đoạn 2</summary>"; echo; printf '%s\n' "$gate"; echo; echo "</details>"; } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
fi

# ---- 5. Cập nhật cột Status trong bảng, commit, đẩy nhánh, mở PR
[ "$PARTIAL" = 1 ] || python3 $A/set_status.py "$PLAN" "$ID" "$DONE_STATUS" || die "không đổi được cột Status của $ID trong $PLAN"
add_paths "$PLAN" "working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/episodes/evidences/$ID" "working-space/tools/voice/pronounce.json"
if git diff --cached --quiet; then
  if [ "$PARTIAL" = 1 ]; then summary "**Không có gì mới để commit** (các bước đã xong từ trước). Muốn làm lại một bước thì điền redo_step."; exit 0; fi
  die "không có thay đổi nào để commit"
fi
git commit -q -m "${PRTAG}$ID giai đoạn 1: kịch bản (run $RUN_ID)" || die "commit lỗi"
git push -q origin "$BRANCH" || die "không đẩy được nhánh $BRANCH"

body="Giai đoạn 1 (kịch bản) của **$ID — $TITLE**.

- Merge PR này = duyệt kịch bản; giai đoạn 2 (video) bắt đầu sau đó.
- Chưa ưng: sửa thẳng trên nhánh \`$BRANCH\`, hoặc chép \`working-space/docs/templates/owner-review.md\` thành \`working-space/episodes/scenario/$ID/owner-review.md\` trên nhánh này, viết ý kiến vào mục của từng bước, rồi chạy lại workflow stage-1-script với episode_id=$ID (không cần điền ô nào khác).
- **Đọc trước khi merge:** báo cáo từng bước (mục \"Quyết định của chủ kênh\", nguồn chưa mở, claim bị bỏ) ở \`working-space/episodes/scenario/$ID/auto-reports/\`.
${READY_LINE:+$READY_LINE
}- Quyết định tự chọn của Claude ở \`working-space/episodes/scenario/$ID/decision-log.md\`.
- Log và trạng thái: R2 \`$PREFIX/\`.
${PRTAG:+
**Đây là chạy thử (DRY-RUN): file là file giả. Đóng PR và xoá nhánh, đừng merge.**}"
PARTTAG=""; [ "$PARTIAL" = 1 ] && PARTTAG="(một phần: tới bước $STOP_AFTER) "
if url=$(gh pr view "$BRANCH" --json url --jq .url 2>/dev/null); then
  # PR đã có (thường là PR "một phần" từ lần trước): cập nhật tiêu đề và mô tả theo trạng thái hiện tại
  gh pr edit "$BRANCH" --title "${PRTAG}${READYTAG}${PARTTAG}$ID: kịch bản (giai đoạn 1)" --body "$body" >/dev/null 2>&1 || summary "(cảnh báo: không cập nhật được tiêu đề PR)"
fi
[ -n "${url:-}" ] || url=$(gh pr create --base main --head "$BRANCH" --title "${PRTAG}${READYTAG}${PARTTAG}$ID: kịch bản (giai đoạn 1)" --body "$body") || die "không tạo được PR (kiểm quyền tạo PR của Actions)"

if [ "$PARTIAL" = 1 ]; then python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH"; else python3 $A/status.py review "$ST" --stage $STAGE --branch "$BRANCH" --pr "$url"; fi
push_status
sh working-space/tools/ci/r2.sh put "$LOG" "$PREFIX/logs/stage1-$RUN_ID.log" >/dev/null 2>&1 || true
summary "**Xong.** PR: $url"
