#!/bin/sh
# Đặt video dọc 1080x1920 thành "tờ giấy" nổi khối ở giữa khung ngang 1920x1080 cho YouTube (mép mờ dần, quầng sáng màu giấy lan ra hai rìa). Tiếng giữ nguyên (copy).
# Nền (mặt bàn): giấy trơn không kẻ ô; nếu có <side.mp4> (module/build_side.py) thì có hình vẽ tay ở hai rìa (vẽ dần rồi đứng yên).
#   pillarbox.sh <in.mp4> <out.mp4> [side.mp4]
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
D=$(mktemp -d)
# bóng đổ: đen, độ đục giảm dần ra hai bên mép tờ giấy (x 656–1264)
ffmpeg -v error -y -f lavfi -i "color=c=0xF4EFE4:s=1920x1080,format=rgba" -f lavfi -i "nullsrc=s=1920x1080,format=gray,geq=lum='175*exp(-pow(max(0,max(656-X,X-1264)),2)/(2*75*75))'" \
  -filter_complex "[0][1]alphamerge" -frames:v 1 "$D/shadow.png"
# mép tờ giấy mềm: mờ dần ~56 px ở hai cạnh, hoà vào quầng sáng
ffmpeg -v error -y -f lavfi -i "nullsrc=s=608x1080,format=gray,geq=lum='255*pow(min(1,min(X+1,608-X)/56),1.3)'" -frames:v 1 "$D/edge.png"
if [ -n "$3" ]; then BG="-i $3"; BGF="[0:v]tpad=stop_mode=clone:stop_duration=600,fps=30"
else BG="-loop 1 -i $HERE/assets/desk_landscape_bg.jpg"; BGF="[0:v]fps=30"; fi
ffmpeg -v error -y $BG -i "$1" -i "$D/shadow.png" -i "$D/edge.png" \
  -filter_complex "$BGF,eq=brightness=-0.025:saturation=1.03[bg];[1:v]scale=608:1080,format=rgba[v0];[3:v]format=gray[m];[v0][m]alphamerge[v];[bg][2:v]overlay=0:0:format=auto[bs];[bs][v]overlay=656:0:shortest=1,format=yuv420p[o]" \
  -map "[o]" -map 1:a? -r 30 -c:v libx264 -preset medium -crf 17 -c:a copy -movflags +faststart "$2"
