#!/bin/sh
# Làm việc với kho R2 (Cloudflare) bằng rclone. Dùng chung cho máy bạn và runner GitHub.
#
# Khoá: đọc từ biến môi trường R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET.
#   Trên runner: workflow truyền từ GitHub Secrets.
#   Trên máy: tự nạp file ~/.config/ai-historical-video/r2.env nếu có (đổi đường dẫn bằng R2_ENV_FILE).
# Không dùng file cấu hình rclone, không in khoá ra màn hình.
#
# Dùng:
#   sh r2.sh check                      thử ghi, đọc lại, xoá một file nhỏ trong _canary/ (không đụng file khác)
#   sh r2.sh ls [tiền_tố]               liệt kê (mặc định cả bucket, theo thư mục)
#   sh r2.sh du [tiền_tố]               dung lượng
#   sh r2.sh push <thư_mục_máy> <tiền_tố>   tải lên (chỉ thêm và cập nhật, KHÔNG xoá gì trên R2)
#   sh r2.sh pull <tiền_tố> <thư_mục_máy>   tải về
#   sh r2.sh get <đường_dẫn_trên_R2> <file_máy>   tải về MỘT file
#   sh r2.sh put <file_máy> <đường_dẫn_trên_R2>   tải lên MỘT file
#   sh r2.sh exists <đường_dẫn_trên_R2>   mã 0 có, 1 không có, 2 lỗi
#   sh r2.sh review-links <ID> [hạn]   link tạm để nghe/xem voice và video (chỉ trên máy)
#   sh r2.sh backup-episode <ID> [--go] [--with-parts]
#       sao lưu một tập lên R2 theo cấu trúc: <ID>/evidence, <ID>/voice/chNN, <ID>/video/chNN, <ID>/publish.
#       Mặc định chỉ HIỆN việc sẽ làm (dry-run). Thêm --go để tải lên thật.
#       --with-parts: tải cả video-parts (file dựng trung gian, nặng, dựng lại được).
set -eu

ENV_FILE=${R2_ENV_FILE:-$HOME/.config/ai-historical-video/r2.env}
if [ -z "${R2_ACCOUNT_ID:-}" ] && [ -f "$ENV_FILE" ]; then set -a; . "$ENV_FILE"; set +a; fi
for v in R2_ACCOUNT_ID R2_ACCESS_KEY_ID R2_SECRET_ACCESS_KEY R2_BUCKET; do
  eval "val=\${$v:-}"
  [ -n "$val" ] || { echo "x  Thiếu biến $v (đặt trong môi trường hoặc trong $ENV_FILE)" >&2; exit 1; }
done
command -v rclone >/dev/null || { echo "x  Chưa có rclone (Mac: brew install rclone)" >&2; exit 1; }

# Cloudflare R2 là S3-compatible. Provider 'Cloudflare' có từ rclone khoảng 1.59 (chưa kiểm chứng chính xác); bản cũ hơn dùng 'Other'.
ver=$(rclone version | head -1 | sed -E 's/[^0-9]*([0-9]+\.[0-9]+).*/\1/')
if [ "$(printf '%s\n1.59\n' "$ver" | sort -t. -k1,1n -k2,2n | head -1)" = "1.59" ]; then PROVIDER=${R2_PROVIDER:-Cloudflare}; else PROVIDER=${R2_PROVIDER:-Other}; fi
export RCLONE_CONFIG_R2_TYPE=s3
export RCLONE_CONFIG_R2_PROVIDER=$PROVIDER
export RCLONE_CONFIG_R2_ACCESS_KEY_ID=$R2_ACCESS_KEY_ID
export RCLONE_CONFIG_R2_SECRET_ACCESS_KEY=$R2_SECRET_ACCESS_KEY
export RCLONE_CONFIG_R2_ENDPOINT="https://$R2_ACCOUNT_ID.r2.cloudflarestorage.com"
export RCLONE_CONFIG_R2_REGION=auto
export RCLONE_CONFIG_R2_NO_CHECK_BUCKET=true   # token giới hạn một bucket không có quyền tạo bucket
B="r2:$R2_BUCKET"
RC_OPTS="--transfers 4 --checkers 8 --retries 2 --low-level-retries 5 --stats-one-line --stats 15s -v"

cmd=${1:-}; [ $# -eq 0 ] || shift
case "$cmd" in
  check)
    echo "== R2 check (bucket $R2_BUCKET, rclone $ver, provider $PROVIDER)"
    stamp=$(date +%s)-$$
    obj="_canary/$stamp.txt"
    tmp=$(mktemp)
    printf 'canary %s\n' "$stamp" > "$tmp"
    rclone copyto "$tmp" "$B/$obj"
    back=$(rclone cat "$B/$obj")
    rclone deletefile "$B/$obj"
    rm -f "$tmp"
    [ "$back" = "canary $stamp" ] || { echo "x  Nội dung đọc lại không khớp" >&2; exit 1; }
    echo "OK: ghi, đọc lại và xoá được"
    ;;
  ls)  rclone lsf --dirs-only "$B/${1:-}" ;;
  du)  rclone size "$B/${1:-}" ;;
  push)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh push <thư_mục_máy> <tiền_tố>" >&2; exit 1; }
    [ -d "$1" ] || { echo "x  Không có thư mục $1" >&2; exit 1; }
    # shellcheck disable=SC2086
    rclone copy $RC_OPTS "$1" "$B/$2" ;;
  pull)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh pull <tiền_tố> <thư_mục_máy>" >&2; exit 1; }
    # shellcheck disable=SC2086
    rclone copy $RC_OPTS "$B/$1" "$2" ;;
  exists)
    # mã 0 nếu có file, 1 nếu không có, 2 nếu lỗi mạng/khoá (để không nhầm "không có" với "không hỏi được")
    [ $# -eq 1 ] || { echo "Dùng: r2.sh exists <đường_dẫn_trên_R2>" >&2; exit 2; }
    d=$(dirname "$1"); f=$(basename "$1")
    out=$(rclone lsf --files-only --include "$f" "$B/$d" 2>/dev/null) || { rc=$?; [ "$rc" = 3 ] && exit 1; exit 2; }
    [ -n "$out" ] && exit 0 || exit 1 ;;
  get)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh get <đường_dẫn_trên_R2> <file_máy>" >&2; exit 1; }
    mkdir -p "$(dirname "$2")"
    # shellcheck disable=SC2086
    rclone copyto $RC_OPTS "$B/$1" "$2" ;;
  put)
    [ $# -eq 2 ] || { echo "Dùng: r2.sh put <file_máy> <đường_dẫn_trên_R2>" >&2; exit 1; }
    [ -f "$1" ] || { echo "x  Không có file $1" >&2; exit 1; }
    # shellcheck disable=SC2086
    rclone copyto $RC_OPTS "$1" "$B/$2" ;;
  review-links)
    # Link tạm để nghe/xem (mặc định hết hạn sau 24 giờ). Chỉ chạy trên máy: log của repo public ai cũng đọc được.
    [ -z "${GITHUB_ACTIONS:-}" ] || { echo "x  Không chạy review-links trên runner" >&2; exit 1; }
    ID=${1:?Dùng: r2.sh review-links <ID> [hạn, ví dụ 24h]}
    rclone lsf -R --files-only --include '/voice/*/voice.mp3' --include '/video/*/video.mp4' \
      --include '/publish/**.mp4' --include '/publish/long/check-sheet.*' "$B/$ID" |
    while read -r f; do echo "$f"; rclone link --expire "${2:-24h}" "$B/$ID/$f"; done ;;
  backup-episode)
    ID=${1:?Dùng: r2.sh backup-episode <ID> [--go] [--with-parts]}; shift
    GO=0; PARTS=0
    for a in "$@"; do case "$a" in --go) GO=1 ;; --with-parts) PARTS=1 ;; *) echo "x  Tham số lạ: $a" >&2; exit 1 ;; esac; done
    ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
    SC="$ROOT/working-space/episodes/scenario/$ID/script"
    [ -d "$SC" ] || { echo "x  Không có $SC" >&2; exit 1; }
    DRY=""; [ "$GO" = 1 ] || { DRY="--dry-run"; echo "== DRY-RUN: chỉ hiện việc sẽ làm. Thêm --go để tải lên thật."; }
    # shellcheck disable=SC2086
    up() { rclone copy $RC_OPTS $DRY "$@"; }
    # shellcheck disable=SC2086
    upfile() { [ -f "$1" ] && rclone copyto $RC_OPTS $DRY "$1" "$2" || true; }
    for sec in "$SC"/section_*; do
      [ -d "$sec" ] || continue
      n=${sec##*section_}; ch="ch$n"
      echo "-- $ID chương $n"
      upfile "$sec/voice.mp3" "$B/$ID/voice/$ch/voice.mp3"
      [ -d "$sec/voice-parts" ] && up --include '*.mp3' "$sec/voice-parts" "$B/$ID/voice/$ch/voice-parts"
      for f in video.mp4 video-yt.mp4 side.mp4; do upfile "$sec/$f" "$B/$ID/video/$ch/$f"; done
      [ "$PARTS" = 1 ] && [ -d "$sec/video-parts" ] && up "$sec/video-parts" "$B/$ID/video/$ch/video-parts" || true
    done
    EV="$ROOT/working-space/episodes/evidences/$ID"
    [ -d "$EV" ] && up "$EV" "$B/$ID/evidence" || true
    PUB="$ROOT/working-space/publish/media/$ID"
    [ -d "$PUB" ] && up "$PUB" "$B/$ID/publish" || true
    [ "$GO" = 1 ] && { echo "== Xong. Dung lượng $ID trên R2:"; rclone size "$B/$ID"; } || true
    ;;
  *)
    sed -n '2,24p' "$0" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
