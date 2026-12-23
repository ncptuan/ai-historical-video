#!/bin/sh
# Ảnh evidence và intro/outtro không nằm trong git (repo public): lưu ở R2, tải về bằng script này.
#   sh assets.sh pull <ID> [tiền_tố]   tải ảnh có tên trong evidences/<ID>/*.md về (không ghi đè file đã có)
#   sh assets.sh push <ID> [tiền_tố]   đưa ảnh của tập lên R2 (chỉ thêm và cập nhật)
#   sh assets.sh module-pull | module-push   intro, outtro dùng chung (R2 _shared/module/)
# tiền_tố mặc định là <ID>. Khoá R2: xem r2.sh.
set -eu
cd "$(dirname "$0")/../../.."
R2="sh working-space/tools/ci/r2.sh"
MOD=working-space/publish/module
cmd=${1:-}
case "$cmd" in
  pull|push)
    ID=${2:?ID tập}; P=${3:-$ID}; D="working-space/episodes/evidences/$ID"
    [ -d "$D" ] || exit 0
    names=$(cat "$D"/*.md 2>/dev/null | grep -oE '[A-Za-z0-9._-]+\.(png|jpe?g|webp)' | sort -u || true)
    [ -n "$names" ] || exit 0
    T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
    if [ "$cmd" = push ]; then
      for n in $names; do [ -f "$D/$n" ] && cp "$D/$n" "$T/"; done
      $R2 push "$T" "$P/evidence"
    else
      need=0; for n in $names; do [ -f "$D/$n" ] || need=1; done
      [ "$need" = 1 ] || exit 0
      $R2 pull "$P/evidence" "$T"
      for n in $names; do
        if [ ! -f "$D/$n" ]; then
          if [ -f "$T/$n" ]; then cp "$T/$n" "$D/$n"; else echo "cảnh báo: R2 $P/evidence không có $n" >&2; fi
        fi
      done
    fi ;;
  module-pull) $R2 pull _shared/module "$MOD" ;;
  module-push)
    T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
    (cd "$MOD" && find intro outtro -type f \( -name '*.mp4' -o -name '*.mp3' \)) | while read -r f; do
      mkdir -p "$T/$(dirname "$f")"; cp "$MOD/$f" "$T/$f"
    done
    $R2 push "$T" _shared/module ;;
  *) sed -n '2,6p' "$0" >&2; exit 1 ;;
esac
