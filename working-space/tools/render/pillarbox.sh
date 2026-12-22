#!/bin/sh
# Đặt video dọc 1080x1920 vào giữa khung ngang 1920x1080 cho YouTube: ô ly mờ dần ở hai mép, quầng sáng màu giấy lan ra hai rìa. Tiếng giữ nguyên (copy).
# Đầu ra luôn là yuv420p dải màu tv (chuẩn YouTube) nên các file ghép với nhau bằng copy được.
# Nền (mặt bàn): giấy trơn không kẻ ô; nếu có <side.mp4> (module/build_side.py) thì có hình vẽ tay ở hai rìa (vẽ dần rồi đứng yên).
#   pillarbox.sh <in.mp4> <out.mp4> [side.mp4]
set -e
# ---- hình học khổ ngang: chỉ sửa ở đây ----
OUT_W=1920; OUT_H=1080            # khung YouTube
CARD_W=608                        # video dọc co về cao OUT_H => rộng 1080*OUT_H/1920
CARD_X=$(( (OUT_W - CARD_W) / 2 ))  # = 656
FEATHER=56                        # bề rộng mép mờ của ô ly (px)
GLOW_A=175; GLOW_S=75             # quầng sáng: độ đục tối đa (0-255) và độ lan (sigma, px)
# --------------------------------------------
HERE=$(cd "$(dirname "$0")" && pwd)
SZ=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$1" | sed 's/,*$//')   # ffprobe bản mới in thêm dấu phẩy cuối
[ "$SZ" = "1080,1920" ] || { echo "pillarbox: $1 phải là 1080x1920 (đang $SZ)" >&2; exit 1; }
D=$(mktemp -d)
# quầng sáng: màu giấy, đục nhất sát hai mép tờ giấy rồi tan dần
ffmpeg -v error -y -f lavfi -i "color=c=0xF4EFE4:s=${OUT_W}x${OUT_H},format=rgba" -f lavfi -i "nullsrc=s=${OUT_W}x${OUT_H},format=gray,geq=lum='${GLOW_A}*exp(-pow(max(0,max(${CARD_X}-X,X-$((CARD_X + CARD_W)))),2)/(2*${GLOW_S}*${GLOW_S}))'" \
  -filter_complex "[0][1]alphamerge" -frames:v 1 "$D/glow.png"
# mép tờ giấy mờ dần
ffmpeg -v error -y -f lavfi -i "nullsrc=s=${CARD_W}x${OUT_H},format=gray,geq=lum='255*pow(min(1,min(X+1,${CARD_W}-X)/${FEATHER}),1.3)'" -frames:v 1 "$D/edge.png"
if [ -n "$3" ]; then BG="-i $3"; BGF="[0:v]tpad=stop_mode=clone:stop_duration=600,fps=30"
else BG="-loop 1 -i $HERE/assets/desk_landscape_bg.jpg"; BGF="[0:v]fps=30"; fi
ffmpeg -v error -y $BG -i "$1" -i "$D/glow.png" -i "$D/edge.png" \
  -filter_complex "$BGF,eq=brightness=-0.025:saturation=1.03[bg];[1:v]scale=${CARD_W}:${OUT_H},format=rgba[v0];[3:v]format=gray[m];[v0][m]alphamerge[v];[bg][2:v]overlay=0:0:format=auto[bs];[bs][v]overlay=${CARD_X}:0:shortest=1,scale=in_range=pc:out_range=tv,format=yuv420p[o]" \
  -map "[o]" -map 1:a? -r 30 -c:v libx264 -preset medium -crf 17 -color_range tv -c:a copy -movflags +faststart "$2"
rm -rf "$D"
