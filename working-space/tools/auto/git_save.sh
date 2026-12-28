# Lưu kết quả lên nhánh giai đoạn. Được `source` từ stage1.sh, stage2.sh, stage3.sh.
# Cần sẵn: A, ID, BRANCH, PREFIX, ST, STAGE, RUN_ID, PRTAG, DRY, MAIN_SHA, hàm summary và die.
# Nguyên tắc: kết quả nào chưa lên được GitHub (hoặc bản dự phòng trên R2) thì không coi là xong.

# Tạo nhánh trên GitHub ngay đầu run, khi main chưa đổi. Đợi tới cuối mà main đã đổi .github/workflows/,
# GitHub từ chối đẩy nhánh mới ("without `workflows` permission").
ensure_remote_branch() {
  git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1 && return 0
  # Nhánh không còn mà status ghi đã có bước xong: chạy tiếp sẽ bỏ qua các bước đó và không có file. Dừng, không tốn token.
  if [ "$DRY" != 1 ] && python3 -c 'import json,sys; s=json.load(open(sys.argv[1]))["stages"][sys.argv[2]]; sys.exit(0 if s.get("state")!="done" and any(v.get("done") for v in s.get("steps",{}).values()) else 1)' "$ST" "$STAGE"; then
    die "nhánh $BRANCH không có trên GitHub nhưng status.json ghi đã có bước xong. Khôi phục và đẩy nhánh (bản dự phòng: R2 $PREFIX/logs/), hoặc xoá $PREFIX/status.json trên R2 để làm lại từ đầu."
  fi
  git push -q origin "$BRANCH" || die "không tạo được nhánh $BRANCH trên GitHub"
}

# Push nhánh; hỏng thì đóng gói file chữ của tập lên R2 để không mất công đã chạy. Tham số: các đường dẫn cần sao lưu.
push_or_backup() {
  git push -q origin "$BRANCH" && return 0
  local t="${RUNNER_TEMP:-/tmp}/wip-stage$STAGE-$RUN_ID.tgz" p have=()
  for p in "$@"; do [ -e "$p" ] && have+=("$p"); done
  if [ ${#have[@]} -gt 0 ] && tar czf "$t" --exclude='*.png' --exclude='*.jpg' --exclude='*.jpeg' --exclude='*.webp' --exclude='*.mp3' --exclude='*.mp4' "${have[@]}" \
     && sh working-space/tools/ci/r2.sh put "$t" "$PREFIX/logs/${t##*/}" >/dev/null 2>&1; then
    summary "**Không đẩy được lên $BRANCH.** Bản dự phòng: R2 \`$PREFIX/logs/${t##*/}\`"
  else
    summary "**Không đẩy được lên $BRANCH và cũng không sao lưu được lên R2.**"
  fi
  return 1
}

# Nhánh đã có commit nào so với main chưa (các bước đã commit dần thì cuối run có thể không còn gì để commit).
has_branch_commits() { [ "$(git rev-list --count "$MAIN_SHA..HEAD")" -gt 0 ]; }
