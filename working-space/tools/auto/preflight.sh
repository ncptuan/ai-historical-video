#!/usr/bin/env bash
# Kiểm tra trước khi chạy một giai đoạn, KHÔNG tốn token Claude (trừ khi bật CHECK_CLAUDE=1, tốn rất ít).
# Gặp mục lỗi thì dừng toàn bộ (mã thoát 1). Mục bỏ qua được in rõ là "bỏ qua".
#
# Biến môi trường:
#   STAGE            1|2|3 (mặc định 1). Giai đoạn 2, 3 kiểm thêm file của giai đoạn trước.
#   EPISODE          ID tập (cần cho giai đoạn 2, 3).
#   CHECK_VBEE=1     gọi Vbee async với 10 ký tự (cần VBEE_TOKEN, VBEE_APP_ID). Bắt buộc ở giai đoạn 2.
#   CHECK_CLAUDE=1   gọi Claude một câu ngắn để phát hiện hết quota / sai token (cần CLAUDE_CODE_OAUTH_TOKEN).
#   MIN_FREE_GB      dung lượng đĩa trống tối thiểu (mặc định 6).
#   R2_*             khoá R2, xem working-space/tools/ci/r2.sh.
# Không in khoá ra log.
set -u
cd "$(dirname "$0")/../../.."
STAGE=${STAGE:-1}
MIN_FREE_GB=${MIN_FREE_GB:-6}
fail=0
ok()   { echo "ok   $*"; }
bad()  { echo "LỖI $*"; fail=1; }
skip() { echo "bỏ qua $*"; }
has()  { eval "[ -n \"\${$1:-}\" ]"; }

echo "== Preflight giai đoạn $STAGE ${EPISODE:+(tập $EPISODE)} =="

# 1. Công cụ
for c in git python3 node ffmpeg ffprobe rclone; do
  command -v "$c" >/dev/null && ok "có $c" || { [ "$c" = node ] && [ "$STAGE" = 1 ] && skip "node (không cần ở giai đoạn 1)" || bad "thiếu $c"; }
done

# 2. Đĩa trống
free_gb=$(df -Pk . | awk 'NR==2{printf "%d", $4/1024/1024}')
[ "$free_gb" -ge "$MIN_FREE_GB" ] && ok "đĩa trống ${free_gb} GB" || bad "đĩa trống ${free_gb} GB, cần >= ${MIN_FREE_GB} GB"

# 3. Secret có mặt (chỉ kiểm có hay không, không in giá trị)
for v in R2_ACCOUNT_ID R2_ACCESS_KEY_ID R2_SECRET_ACCESS_KEY R2_BUCKET; do
  has "$v" && ok "có $v" || bad "thiếu $v"
done

# 4. R2 ghi, đọc lại, xoá
if has R2_ACCOUNT_ID && has R2_ACCESS_KEY_ID && has R2_SECRET_ACCESS_KEY && has R2_BUCKET && command -v rclone >/dev/null; then
  if sh working-space/tools/ci/r2.sh check >/dev/null 2>&1; then ok "R2 ghi/đọc/xoá được"; else bad "R2 không ghi/đọc được (chạy: sh working-space/tools/ci/r2.sh check)"; fi
fi

# 5. Quyền ghi lên GitHub (chỉ khi chạy trên GitHub): đẩy một nhánh tạm rồi xoá ngay.
#    Không đụng main. Việc tạo PR không thử được nếu không tạo PR thật, nên chỉ kiểm quyền đẩy nhánh.
if [ -n "${GITHUB_ACTIONS:-}" ]; then
  canary="preflight-canary-${GITHUB_RUN_ID:-0}"
  if git push -q origin "HEAD:refs/heads/$canary" 2>/dev/null; then
    if git push -q origin --delete "$canary" 2>/dev/null; then ok "đẩy và xoá được nhánh tạm trên GitHub"; else bad "đẩy được nhưng không xoá được nhánh $canary (xoá tay)"; fi
  else
    bad "không đẩy được nhánh lên GitHub (kiểm permissions: contents: write trong workflow)"
  fi
fi

# 6. Vbee: 10 ký tự, async, có giới hạn thời gian
if [ "$STAGE" = 2 ] || [ "${CHECK_VBEE:-}" = 1 ]; then
  if has VBEE_TOKEN && has VBEE_APP_ID; then
    tmp=$(mktemp -d)
    if timeout 240 python3 working-space/tools/voice/vbee_tts.py "Xin chào bạn" --mode async --out "$tmp/t.mp3" >/dev/null 2>&1 && [ -s "$tmp/t.mp3" ]; then
      ok "Vbee async tạo được giọng"
    else
      bad "Vbee async lỗi hoặc quá 240 giây (token/app id sai, hết gói, hoặc dịch vụ chậm)"
    fi
    rm -rf "$tmp"
  else
    [ "$STAGE" = 2 ] && bad "thiếu VBEE_TOKEN/VBEE_APP_ID (bắt buộc ở giai đoạn 2)" || skip "Vbee (thiếu VBEE_TOKEN/VBEE_APP_ID)"
  fi
else
  skip "Vbee (không phải giai đoạn 2, CHECK_VBEE chưa bật)"
fi

# 7. Claude: một câu ngắn
if [ "${CHECK_CLAUDE:-}" = 1 ]; then
  if has CLAUDE_CODE_OAUTH_TOKEN && command -v claude >/dev/null; then
    cfg=$(python3 -c 'import json;c=json.load(open("working-space/channel_planning/auto-workflow.config.json")).get("claude",{});print(c.get("model","claude-sonnet-5-5"),c.get("effort","medium"))')
    CLAUDE_MODEL=${CLAUDE_MODEL:-${cfg% *}}; CLAUDE_EFFORT=${CLAUDE_EFFORT:-${cfg#* }}
    out=$(timeout 120 claude -p "Trả lời đúng một từ: OK" --model "$CLAUDE_MODEL" --effort "$CLAUDE_EFFORT" --max-turns 1 2>&1); rc=$?
    [ $rc -eq 0 ] && echo "     (model $CLAUDE_MODEL, effort $CLAUDE_EFFORT)"
    if [ $rc -eq 0 ]; then ok "Claude trả lời được"; else
      bad "Claude lỗi (mã $rc): $(printf '%s' "$out" | head -c 200)"
    fi
  else
    bad "CHECK_CLAUDE=1 nhưng thiếu CLAUDE_CODE_OAUTH_TOKEN hoặc lệnh claude"
  fi
else
  skip "Claude (CHECK_CLAUDE chưa bật)"
fi

# 7b. Công cụ chụp trang web cho evidence (chỉ khi chạy thật)
if [ "${CHECK_CLAUDE:-}" = 1 ] && [ "$STAGE" = 1 ]; then
  shot=$(mktemp -d)/s.png
  if out=$(uv run working-space/tools/evidence/web_shot.py "https://example.com" "$shot" --find "This domain is for use in documentation" 2>&1) && [ -s "$shot" ]; then
    ok "chụp được trang web (web_shot.py, Chrome)"
  else
    printf '%s\n' "$out" | tail -15
    bad "web_shot.py không chụp được trang (xem lỗi ở trên)"
  fi
fi

# 8. File của giai đoạn trước (theo status.json trên R2)
if [ "$STAGE" != 1 ]; then
  if [ -z "${EPISODE:-}" ]; then bad "giai đoạn $STAGE cần EPISODE"
  elif [ "$fail" = 0 ]; then
    tmp=$(mktemp -d)
    key="$EPISODE/status.json"; [ "${DRY_RUN:-0}" = 1 ] && key="_dryrun/$key"
    # r2.sh get trả mã 0 cả khi file không có trên R2, nên kiểm thêm file đã tải về
    if sh working-space/tools/ci/r2.sh get "$key" "$tmp/status.json" >/dev/null 2>&1 && [ -s "$tmp/status.json" ]; then
      prev=$((STAGE-1))
      python3 - "$tmp/status.json" "$prev" "$STAGE" <<'PY' || fail=1
import json, sys
st = json.load(open(sys.argv[1]))["stages"]
prev, cur = sys.argv[2], sys.argv[3]
if st[prev]["state"] != "done":
    print(f"LỖI giai đoạn {prev} chưa xong (trạng thái: {st[prev]['state']})"); sys.exit(1)
if st[cur]["state"] == "blocked":
    print(f"LỖI giai đoạn {cur} đang blocked: {st[cur]['last_error']}"); sys.exit(1)
print(f"ok   giai đoạn {prev} đã xong, giai đoạn {cur} chạy được")
PY
    else
      bad "không tải được $key từ R2"
    fi
    rm -rf "$tmp"
  fi
fi

echo
[ "$fail" = 0 ] && echo "PREFLIGHT ĐẠT" || echo "PREFLIGHT KHÔNG ĐẠT"
exit "$fail"
