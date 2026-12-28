#!/usr/bin/env bash
# Giai đoạn 2 (video): giọng Vbee, căn từ, kế hoạch dựng, review kế hoạch, chuẩn bị render, render; đẩy lên R2; mở PR.
# Chạy trong .github/workflows/stage-2-video.yml, tự chạy khi PR kịch bản (giai đoạn 1) được merge, hoặc chạy tay.
#
# Biến môi trường:
#   EPISODE_ID   tập cần chạy (bắt buộc, trừ DRY_RUN)
#   DRY_RUN=1    tập giả PS-99, R2 _dryrun/PS-99/, các bước ghi file giả, không gọi Vbee/Claude/render
#   PHASE        all (mặc định) | claude | prep | join | finish, xem bên dưới
#   SECTION      (PHASE=prep) chương cần chuẩn bị render, ví dụ 01
#   MERGED=1     workflow được kích hoạt bởi việc merge PR giai đoạn 1
#   FORCE=1      chạy dù cổng giai đoạn 1 báo chưa sẵn sàng
#   REDO_STEPS   các bước làm lại (cách nhau dấu phẩy)      MARK_DONE   các bước đánh dấu đã xong
#   STOP_AFTER   dừng sau bước này, mở PR một phần         OWNER_NOTE  chỉ dẫn của chủ kênh cho các bước Claude
set -uo pipefail
cd "$(dirname "$0")/../../.."
A=working-space/tools/auto
DRY=${DRY_RUN:-0}
RUN_ID=${RUN_ID:-${GITHUB_RUN_ID:-local}}
STAGE=2
# PHASE: all = mọi bước tuần tự trong một job (chạy giả, chạy tay trên máy);
#        claude = chỉ plan, plan-review (voice/align đã làm ở các job song song);
#        prep = bước render-prep của MỘT chương (SECTION), mỗi chương một job Claude song song; kết quả (văn bản) đóng gói đưa lên R2, không đụng git hay status.json;
#        join = gộp kết quả các job prep vào nhánh, chốt render-prep, cất owner-review.md đã áp dụng;
#        finish = kiểm video đã có trên R2, chốt bước render, mở PR. Workflow thật dùng claude, prep, join, (render song song), finish.
PHASE=${PHASE:-all}
case "$PHASE" in all|claude|prep|join|finish) ;; *) echo "PHASE phải là all, claude, prep, join hoặc finish" >&2; exit 2 ;; esac
PAR=0; case "$PHASE" in prep|join) PAR=1 ;; esac   # pha chạy song song: không ghi status.json
if [ "$PHASE" = prep ]; then [ -n "${SECTION:-}" ] || { echo "PHASE=prep cần SECTION" >&2; exit 2; }; fi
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
  [ -s "working-space/episodes/scenario/$ID/script/section_01/script.vi.txt" ] || die "main chưa có kịch bản của $ID (working-space/episodes/scenario/$ID/script/section_01/script.vi.txt). PR giai đoạn 1 đã merge chưa?"
fi
SUFFIX=$(python3 -c 'import json;print(json.load(open("'$A'/stages.json"))["2"]["branch_suffix"])')
DONE_STATUS=$(python3 -c 'import json;print(json.load(open("'$A'/stages.json"))["2"]["done_status"])')
lower=$(printf '%s' "$ID" | tr 'A-Z' 'a-z')
if [ "$DRY" = 1 ]; then BRANCH="dryrun-$lower/$SUFFIX"; PREFIX="_dryrun/$ID"; PRTAG="[DRY-RUN] "
else BRANCH="$lower/$SUFFIX"; PREFIX="$ID"; PRTAG=""; fi
summary "## Giai đoạn 2: $ID — $TITLE"
summary "- nhánh \`$BRANCH\`, R2 \`$PREFIX/\`, DRY_RUN=$DRY"

# ---- 2. Trạng thái trên R2
ST="${RUNNER_TEMP:-/tmp}/status-$ID.json"
sh working-space/tools/ci/r2.sh exists "$PREFIX/status.json"; ex=$?
[ $ex -eq 0 ] || die "không có hoặc không đọc được $PREFIX/status.json (mã $ex)"
sh working-space/tools/ci/r2.sh get "$PREFIX/status.json" "$ST" >/dev/null 2>&1 || die "không tải được status.json"
push_status() { sh working-space/tools/ci/r2.sh put "$ST" "$PREFIX/status.json" >/dev/null 2>&1 || die "không ghi được status.json lên R2"; }
[ "$(python3 $A/status.py get "$ST" --stage 1 --field state)" = done ] || die "giai đoạn 1 của $ID chưa chốt (merge PR kịch bản rồi chạy lại)"
python3 $A/status.py can-run "$ST" --stage $STAGE || die "giai đoạn 2 của $ID đang blocked (xem status.json). Gỡ bằng status.py unblock rồi chạy lại."

# ---- 3. Nhánh
if git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  mine=$(python3 $A/status.py get "$ST" --stage $STAGE --field branch)
  stt=$(python3 $A/status.py get "$ST" --stage $STAGE --field state)
  # Nhánh đang chờ duyệt được chạy lại chỉ khi chủ kênh đã để owner-review.md trên nhánh hoặc điền redo_step.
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
# Công cụ, skill, luật luôn lấy từ bản main đang chạy (nhánh có thể tạo từ main cũ); chỉ nội dung lấy từ nhánh. Không commit các file phủ.
overlay_tools() {
  local p keep=()
  for p in .agents .claude .github/actions CLAUDE.md working-space/tools working-space/rules working-space/docs/channel-spec.md; do
    git cat-file -e "$MAIN_SHA:$p" 2>/dev/null && keep+=("$p")
  done
  git checkout "$MAIN_SHA" -- "${keep[@]}" || die "không phủ được công cụ từ main ($MAIN_SHA)"
  git reset -q -- "${keep[@]}"
}
overlay_tools
# Ảnh evidence nằm ở R2, không nằm trong git
[ "$DRY" = 1 ] || sh working-space/tools/ci/assets.sh pull "$ID" "$PREFIX" >/dev/null 2>&1 || die "không tải được ảnh evidence từ R2"
[ "$PHASE" = prep ] || { python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH" && push_status; }
. $A/git_save.sh
[ "$PHASE" = prep ] || ensure_remote_branch

steps=$(python3 -c 'import json;print(" ".join(s["name"] for s in json.load(open("'$A'/stages.json"))["2"]["steps"]))')
if [ -n "${STOP_AFTER:-}" ]; then case " $steps " in *" $STOP_AFTER "*) ;; *) die "stop_after: không có bước '$STOP_AFTER'. Các bước: $steps" ;; esac; fi
# Review video của chủ kênh (owner-review.md trên nhánh): làm lại bước sớm nhất được nêu và mọi bước sau nó, theo chỉ dẫn trong file.
REVIEW_PATH="working-space/episodes/scenario/$ID/owner-review.md"
REVIEW_ACTIVE=0; REVIEW_REDO=""
if [ -f "$REVIEW_PATH" ]; then
  OR_ARGS=(--steps "$steps" --groups "$steps")
  rplan=$(python3 $A/owner_review.py plan "$REVIEW_PATH" "${OR_ARGS[@]}"); rrc=$?
  case $rrc in
    0) REVIEW_ACTIVE=1; export REVIEW_SCOPE=1
       REVIEW_REDO=$(printf '%s' "$rplan" | python3 -c 'import json,sys;print(" ".join(json.load(sys.stdin)["redo"]))')
       # Dấu trên R2 (theo nội dung file): chạy lại sau lỗi giữa chừng không đánh dấu lại các bước đã làm xong theo review này.
       rsum=$(sha1sum "$REVIEW_PATH" | cut -c1-12); rmark="$PREFIX/applied-review-$rsum-s2"
       if [ "$PAR" = 1 ] || sh working-space/tools/ci/r2.sh exists "$rmark"; then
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

[ "$PAR" = 1 ] && { REDO_STEPS=""; MARK_DONE=""; }
for r in $(printf '%s' "${REDO_STEPS:-}" | tr ',' ' '); do
  case " $steps " in *" $r "*) ;; *) die "redo_step: không có bước '$r'. Các bước: $steps" ;; esac
  python3 $A/status.py step-pending "$ST" --stage $STAGE --step "$r"; summary "- làm lại bước $r theo yêu cầu"
done
for m in $(printf '%s' "${MARK_DONE:-}" | tr ',' ' '); do
  case " $steps " in *" $m "*) ;; *) die "mark_done: không có bước '$m'. Các bước: $steps" ;; esac
  python3 $A/status.py step-done "$ST" --stage $STAGE --step "$m"; summary "- bước $m: đánh dấu đã xong theo yêu cầu"
done
[ -n "${REDO_STEPS:-}${MARK_DONE:-}" ] && { python3 $A/status.py unblock "$ST" --stage $STAGE; python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH"; push_status; }

# Các job song song (voice, align, render) ghi kết quả lên R2 và không đụng status.json; ở đây kiểm đủ rồi mới chốt bước.
r2has() { sh working-space/tools/ci/r2.sh exists "$1"; }
chapters_on_disk() { for d in working-space/episodes/scenario/$ID/script/section_*; do [ -d "$d" ] && printf '%s\n' "${d##*section_}"; done; }
if [ "$PHASE" = claude ]; then
  for n in $(chapters_on_disk); do
    r2has "$PREFIX/voice/ch$n/voice.mp3" || die "chương $n chưa có voice.mp3 trên R2 (job voice/align lỗi?)"
    r2has "$PREFIX/align/ch$n/words.json" || die "chương $n chưa có words.json trên R2 (job voice/align lỗi?)"
    sh working-space/tools/ci/r2.sh get "$PREFIX/align/ch$n/words.json" "working-space/episodes/scenario/$ID/script/section_$n/words.json" >/dev/null 2>&1 || die "không tải được words.json chương $n"
  done
  for k in voice align; do python3 $A/status.py step-done "$ST" --stage $STAGE --step "$k"; done
  push_status
elif [ "$PHASE" = join ]; then
  for n in $(chapters_on_disk); do
    r2has "$PREFIX/prep/ch$n/prep-$RUN_ID.tgz" || die "chương $n chưa có kết quả chuẩn bị render trên R2 (job prep chương $n lỗi?)"
    T="${RUNNER_TEMP:-/tmp}/prep-ch$n.tgz"
    sh working-space/tools/ci/r2.sh get "$PREFIX/prep/ch$n/prep-$RUN_ID.tgz" "$T" >/dev/null 2>&1 || die "không tải được kết quả chuẩn bị chương $n"
    tar xzf "$T" || die "kết quả chuẩn bị chương $n bị hỏng"
    for f in decision-log gaps; do
      if sh working-space/tools/ci/r2.sh get "$PREFIX/prep/ch$n/prep-$RUN_ID.$f.txt" "${RUNNER_TEMP:-/tmp}/add.txt" >/dev/null 2>&1 && [ -s "${RUNNER_TEMP:-/tmp}/add.txt" ]; then
        cat "${RUNNER_TEMP:-/tmp}/add.txt" >> "working-space/episodes/scenario/$ID/$f.md"
      fi
    done
  done
  [ "${STOP_AFTER:-}" = render-prep ] && PARTIAL_JOIN=1
elif [ "$PHASE" = finish ]; then
  for n in $(chapters_on_disk); do r2has "$PREFIX/video/ch$n/video.mp4" || die "chương $n chưa có video trên R2 (job render lỗi?)"; done
  python3 $A/status.py step-done "$ST" --stage $STAGE --step render
  push_status
fi

git config user.name  "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
add_paths() { for p in "$@"; do [ -e "$p" ] && git add -- "$p"; done; return 0; }
# Chỉ văn bản vào git (kế hoạch, words.json, doodles.py...). mp3/mp4/video-parts bị .gitignore chặn; media nằm trên R2.
WIP_PATHS=("working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/episodes/evidences/$ID")
save_wip() {
  add_paths "${WIP_PATHS[@]}"
  git diff --cached --quiet || git commit -q -m "${PRTAG}$ID giai đoạn 2: dở dang (run $RUN_ID)"
  push_or_backup "${WIP_PATHS[@]}"
}

# Runner mới thì voice-parts/*.mp3 không còn trên đĩa (không nằm trong git): lấy lại từ R2 trước mọi bước cần giọng.
pull_voice() {
  [ "$DRY" = 1 ] && return 0
  local sec n
  for sec in working-space/episodes/scenario/$ID/script/section_*; do
    [ -d "$sec" ] || continue
    n=${sec##*section_}
    ls "$sec"/voice-parts/s_*.mp3 >/dev/null 2>&1 && continue
    sh working-space/tools/ci/r2.sh pull "$PREFIX/voice/ch$n/voice-parts" "$sec/voice-parts" >/dev/null 2>&1 || true
    [ -f "$sec/voice.mp3" ] || sh working-space/tools/ci/r2.sh get "$PREFIX/voice/ch$n/voice.mp3" "$sec/voice.mp3" >/dev/null 2>&1 || true
  done
}

# ---- 4. Các bước
LOGNAME="stage2-$RUN_ID-$PHASE${SECTION:+-ch$SECTION}.log"; LOG="${RUNNER_TEMP:-/tmp}/$LOGNAME"; : > "$LOG"
upload_log() { [ -s "$LOG" ] && sh working-space/tools/ci/r2.sh put "$LOG" "$PREFIX/logs/$LOGNAME" >/dev/null 2>&1; return 0; }
trap upload_log EXIT
ORIG_NOTE="${OWNER_NOTE:-}"
PARTIAL=${PARTIAL_JOIN:-0}
case "$PHASE" in
  claude) loop_steps="plan plan-review" ;;
  prep)   loop_steps="render-prep" ;;
  join|finish) loop_steps="" ;;
  *)      loop_steps="$steps" ;;
esac
for s in $loop_steps; do
  if python3 $A/status.py is-done "$ST" --stage $STAGE --step "$s"; then summary "- $s: đã xong từ trước, bỏ qua"
  elif [ "$PHASE" = prep ] && sh working-space/tools/ci/r2.sh exists "$PREFIX/prep/ch$SECTION/prep-$RUN_ID.tgz"; then summary "- $s chương $SECTION: đã xong trong lần chạy này, bỏ qua"
  else
    OUT="${RUNNER_TEMP:-/tmp}/step-$s.out"; echo "== $s ==" >> "$LOG"
    [ "$s" = voice ] || pull_voice
    runcmd=$(python3 -c 'import json,sys;print(next((x.get("run","") for x in json.load(open("'$A'/stages.json"))["2"]["steps"] if x["name"]==sys.argv[1]),""))' "$s")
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
    [ "$DRY" = 1 ] || sh working-space/tools/ci/assets.sh push "$ID" "$PREFIX" >/dev/null 2>&1 || die "không đưa được ảnh evidence lên R2 sau bước $s"
    SUF=""; [ "$PHASE" = prep ] && SUF="-ch$SECTION"
    [ -s "$TRANSCRIPT" ] && sh working-space/tools/ci/r2.sh put "$TRANSCRIPT" "$PREFIX/logs/transcript-$s$SUF-$RUN_ID.jsonl" >/dev/null 2>&1
    res=$(grep '^RESULT ' "$OUT" | tail -1)
    if [ $src -ne 0 ]; then
      kind=$(printf '%s' "$res" | sed -n 's/.*kind=\([a-z]*\).*/\1/p'); kind=${kind:-other}
      if [ "$PHASE" = prep ]; then   # job song song: không ghi status.json, không đẩy nhánh
        upload_log; die "bước $s chương $SECTION lỗi (mã $src, loại $kind): $(tail -n 4 "$OUT" | tr '\n' ' ')"
      fi
      out=$(python3 $A/status.py fail "$ST" --stage $STAGE --kind "$kind" --message "bước $s mã $src: $(tail -c 300 "$OUT")")
      push_status; upload_log; save_wip
      die "bước $s lỗi (mã $src, loại $kind, $out): $(tail -n 4 "$OUT" | tr '\n' ' ')"
    fi
    summary "- $s${SUF:+ chương $SECTION}: xong ${res:+($res)}"
    if [ "$DRY" != 1 ]; then
      rd="working-space/episodes/scenario/$ID/auto-reports-stage2"; mkdir -p "$rd"
      { echo "# Báo cáo giai đoạn 2: bước $s${SUF:+ chương $SECTION} (${res:-không rõ})"; echo; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 20000; } > "$rd/$s$SUF.md"
      { echo "<details><summary>Báo cáo: $s${SUF:+ chương $SECTION}</summary>"; echo; echo '```'; grep -v '^RESULT \|^PERMISSION_DENIALS \|^TOOL_ERROR ' "$OUT" | head -c 6000; echo '```'; echo "</details>"; } >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
    fi
    den=$(grep '^PERMISSION_DENIALS ' "$OUT" | tail -1); [ -n "$den" ] && summary "  - **Bị từ chối quyền:** ${den#PERMISSION_DENIALS }"
    if [ "$PHASE" != prep ]; then   # job song song không đụng git hay status.json
      save_wip || die "bước $s: không lưu được lên $BRANCH"
      python3 $A/status.py step-done "$ST" --stage $STAGE --step "$s" && push_status
    fi
  fi
  if [ -n "${STOP_AFTER:-}" ] && [ "$s" = "$STOP_AFTER" ]; then PARTIAL=1; summary "- dừng sau bước $s theo yêu cầu (STOP_AFTER)"; break; fi
done

# Pha prep: đóng gói phần văn bản đã đổi của chương này (đúng thứ git sẽ giữ) lên R2; pha join gộp vào nhánh.
if [ "$PHASE" = prep ]; then
  P="$PREFIX/prep/ch$SECTION"; T="${RUNNER_TEMP:-/tmp}/prep-ch$SECTION.tgz"
  if ! sh working-space/tools/ci/r2.sh exists "$P/prep-$RUN_ID.tgz"; then
    for f in decision-log gaps; do   # file dùng chung: chỉ lấy các dòng chương này thêm vào
      F="working-space/episodes/scenario/$ID/$f.md"; AD="${RUNNER_TEMP:-/tmp}/add-$f.txt"; : > "$AD"
      if [ -f "$F" ]; then git show "HEAD:$F" > "${RUNNER_TEMP:-/tmp}/old-$f.txt" 2>/dev/null || : > "${RUNNER_TEMP:-/tmp}/old-$f.txt"
        diff "${RUNNER_TEMP:-/tmp}/old-$f.txt" "$F" | sed -n 's/^> //p' > "$AD"; fi
      sh working-space/tools/ci/r2.sh put "$AD" "$P/prep-$RUN_ID.$f.txt" >/dev/null 2>&1 || die "không tải được ghi chú $f lên R2"
    done
    git -c core.quotepath=false status --porcelain --untracked-files=all -- "working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/episodes/evidences/$ID" \
      | cut -c4- | grep -v -e "/decision-log.md$" -e "/gaps.md$" -e "/owner-review.md$" > "${RUNNER_TEMP:-/tmp}/prep-files.txt" || true
    if [ -s "${RUNNER_TEMP:-/tmp}/prep-files.txt" ]; then tar czf "$T" -T "${RUNNER_TEMP:-/tmp}/prep-files.txt"; else tar czf "$T" --files-from /dev/null; fi
    sh working-space/tools/ci/r2.sh put "$T" "$P/prep-$RUN_ID.tgz" >/dev/null 2>&1 || die "không tải kết quả chuẩn bị lên R2"
    summary "- đã đóng gói $(wc -l < "${RUNNER_TEMP:-/tmp}/prep-files.txt" | tr -d ' ') file của chương $SECTION lên R2"
  fi
  exit 0
fi

# Review đã áp dụng xong phần Claude thì cất vào owner-reviews/ để không bị áp lại (dừng giữa chừng thì giữ nguyên).
if [ "$REVIEW_ACTIVE" = 1 ] && [ "$PARTIAL" != 1 ] && [ "$PHASE" != finish ] && [ "$PHASE" != claude ]; then
  mkdir -p "working-space/episodes/scenario/$ID/owner-reviews"
  mv "$REVIEW_PATH" "working-space/episodes/scenario/$ID/owner-reviews/review-video-$RUN_ID.md"
  summary "- owner-review.md đã áp dụng, cất ở owner-reviews/review-video-$RUN_ID.md"
fi

if [ "$PHASE" = join ]; then   # chỉ đánh dấu render-prep xong khi phần gộp đã lên nhánh
  save_wip || die "không lưu được phần gộp lên $BRANCH"
  python3 $A/status.py step-done "$ST" --stage $STAGE --step render-prep && push_status
fi

# Pha claude xong mà không dừng giữa chừng: chỉ lưu văn bản lên nhánh, các job render song song sẽ lấy từ đó; PR do pha finish mở.
if { [ "$PHASE" = claude ] || [ "$PHASE" = join ]; } && [ "$PARTIAL" != 1 ]; then
  save_wip || die "không lưu được lên $BRANCH"; summary "- đã lưu lên nhánh \`$BRANCH\` (pha $PHASE), chờ job kế tiếp"; exit 0
fi

# Gom giọng và video để chủ kênh nghe/xem ngay (workflow tải lên Artifacts, giữ 7 ngày). Bản gốc nằm ở R2.
if [ "$DRY" != 1 ] && [ "$PHASE" = all ]; then
  M="${RUNNER_TEMP:-/tmp}/review-media"; rm -rf "$M"; mkdir -p "$M"
  for sec in working-space/episodes/scenario/$ID/script/section_*; do
    n=${sec##*section_}
    [ -f "$sec/voice.mp3" ] && cp "$sec/voice.mp3" "$M/ch$n-voice.mp3"
    [ -f "$sec/video.mp4" ] && cp "$sec/video.mp4" "$M/ch$n-video.mp4"
  done
fi

# ---- 5. Status trong bảng, commit, đẩy nhánh, mở PR
[ "$PARTIAL" = 1 ] || python3 $A/set_status.py "$PLAN" "$ID" "$DONE_STATUS" || die "không đổi được cột Status của $ID trong $PLAN"
add_paths "$PLAN" "working-space/channel_planning" "working-space/episodes/scenario/$ID" "working-space/episodes/evidences/$ID"
if ! git diff --cached --quiet; then
  git commit -q -m "${PRTAG}$ID giai đoạn 2: video (run $RUN_ID)" || die "commit lỗi"
elif ! has_branch_commits; then
  if [ "$PARTIAL" = 1 ]; then summary "**Không có gì mới để commit.**"; exit 0; fi
  [ "$PHASE" = finish ] || die "không có thay đổi nào để commit"
fi
push_or_backup "${WIP_PATHS[@]}" || die "không đẩy được nhánh $BRANCH"

body="Giai đoạn 2 (video) của **$ID — $TITLE**.

- Giọng và video nằm ở R2 \`$ID/voice/\`, \`$ID/video/\`; nghe/xem bằng link tạm: chạy \`sh working-space/tools/ci/r2.sh review-links $ID\` trên máy. Git chỉ chứa văn bản (kế hoạch dựng, words.json, doodles.py).
- Merge PR này = duyệt video; giai đoạn 3 (xuất bản) bắt đầu sau đó (chưa có workflow).
- Báo cáo từng bước: \`working-space/episodes/scenario/$ID/auto-reports-stage2/\`. Quyết định tự chọn của Claude: \`working-space/episodes/scenario/$ID/decision-log.md\`.
- Chưa ưng: chép \`working-space/docs/templates/owner-review-video.md\` thành \`working-space/episodes/scenario/$ID/owner-review.md\` trên nhánh \`$BRANCH\`, viết ý kiến vào mục của từng bước (ghi rõ chương, câu), rồi chạy lại workflow stage-2-video với episode_id=$ID (không cần điền ô nào khác). Hoặc sửa thẳng chapters.json, doodles.py trên nhánh.
${PRTAG:+
**Đây là chạy thử (DRY-RUN): file là file giả. Đóng PR và xoá nhánh, đừng merge.**}"
PARTTAG=""; [ "$PARTIAL" = 1 ] && PARTTAG="(một phần: tới bước $STOP_AFTER) "
if url=$(gh pr view "$BRANCH" --json url --jq .url 2>/dev/null); then
  gh pr edit "$BRANCH" --title "${PRTAG}${PARTTAG}$ID: video (giai đoạn 2)" --body "$body" >/dev/null 2>&1 || summary "(cảnh báo: không cập nhật được tiêu đề PR)"
fi
[ -n "${url:-}" ] || url=$(gh pr create --base main --head "$BRANCH" --title "${PRTAG}${PARTTAG}$ID: video (giai đoạn 2)" --body "$body") || die "không tạo được PR"
if [ "$PARTIAL" = 1 ]; then python3 $A/status.py start "$ST" --stage $STAGE --branch "$BRANCH"; else python3 $A/status.py review "$ST" --stage $STAGE --branch "$BRANCH" --pr "$url"; fi
push_status
upload_log
summary "**Xong.** PR: $url"
