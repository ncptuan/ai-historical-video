# Demo "sổ tay bằng chứng": ảnh thật + nét mực + giọng kể

Video demo 26 giây, dọc 9:16 (1080×1920, 24 fps), dựng bằng code. Mục đích: thử xem hướng "thay hoạt hình bằng ảnh bằng chứng đặt trên giấy, nét mực pick đúng ý đang nói" có ổn không. Lý do và các quyết định nằm ở [brainstorm-video-tu-bang-chung.md](../../_bmad-output/brainstorm-video-tu-bang-chung/brainstorm-video-tu-bang-chung.md).

**Đây là bản thử, không đăng.** Ảnh quảng cáo Patek Philippe 1949 do chủ kênh gửi, chưa kiểm tra bản quyền. Nguồn ghi "ref: google" vì không biết nơi lấy gốc.

## Kết quả

`out/demo-so-tay-bang-chung.mp4` (đã master −14 LUFS). Các file khác trong `out/` là trung gian: `video.mp4` (chỉ hình), `mix.wav` (chỉ tiếng).

## Hình ảnh: những gì có trong video

| Thành phần | Chi tiết |
|---|---|
| Mặt bàn | Giấy trắng ấm, có vân nhẹ và lưới ô li xanh xám mờ (bước 52 px, gắn với mặt bàn, di chuyển theo camera) |
| Ảnh bằng chứng | Rơi xuống lúc 0,35–0,85 s, có viền trắng, bóng đổ, hai miếng băng dính, nảy nhẹ khi chạm bàn |
| Nét mực đen | Sự thật: khoanh "1949", gạch địa chỉ, gạch câu mở đầu, khoanh chiếc đồng hồ, gạch câu chốt. Có viền sáng mờ phía dưới để đọc rõ trên vùng ảnh tối |
| Nét mực đỏ + khung "ý kiến của mình" | Ý kiến, phân tích, đùa của kênh. Chỉ dùng cho phần không phải sự kiện |
| Camera | Zoom vào chỗ đang nói, zoom out ở cảnh cuối để thấy quy mô (bàn + 4 hình người) |
| Phụ đề | Tiếng Anh viết tay, theo pipeline-spec, đặt trên một dải giấy dán để không lẫn với chữ trong ảnh. Dải chỉ hiện trong lúc có phụ đề |
| Nguồn | Viết tay "ref: google" trên mặt giấy, ngay dưới góc phải ảnh. Không nằm trong phụ đề |
| Âm thanh | Giọng đọc tiếng Việt, tiếng giấy rơi lúc ảnh chạm bàn, tiếng bút quẹt theo từng nét. SFX nhỏ hơn giọng |

Kịch bản 5 câu (giờ bắt đầu): 0,8 / 6,4 / 11,2 / 16,1 / 20,0 s. Nguyên tắc: nét vẽ chỉ nhặt ý chính, không chép lại cả câu; lời kể phải tự đứng được khi chỉ nghe.

## Cấu trúc thư mục

```text
demo-so-tay-bang-chung/
├── index.html      # toàn bộ hình: canvas, nét mực, camera, phụ đề (một file, không phụ thuộc ngoài)
├── mix.py          # trộn tiếng: giọng + SFX, đọc events.json
├── events.json     # sinh từ index.html (thời điểm tiếng giấy, tiếng bút)
├── assets/         # patek-1949.png (ảnh bằng chứng), PatrickHand.ttf (font viết tay, OFL, có dấu tiếng Việt)
├── voice/          # lines.txt (kịch bản tiếng Việt) và l1..l5.wav
├── stills/         # ảnh kiểm tra, có thể xoá
└── out/            # video.mp4, mix.wav, demo-so-tay-bang-chung.mp4
```

## Dựng lại

Cần thư viện lemo-opuscar tại `~/lemo-opuscar` (ghim commit `439b98a`, đã chạy `setup.sh deps`). Chạy từ thư mục gốc của lemo, đặt `D` là đường dẫn tuyệt đối tới thư mục này:

```sh
cd ~/lemo-opuscar
D=<đường dẫn tới working-space/demo-so-tay-bang-chung>

# 1. giọng đọc (macOS, giọng "Linh", offline)
cd $D/voice
while IFS='|' read id txt; do
  say -v Linh -r 165 -o $id.aiff "$txt"
  ffmpeg -loglevel error -y -i $id.aiff -ar 44100 -ac 1 $id.wav && rm $id.aiff
done < lines.txt
cd ~/lemo-opuscar

# 2. xuất sự kiện âm thanh, trộn tiếng
node core/render/events.mjs $D --out $D/events.json
.venv/bin/python $D/mix.py $D

# 3. render hình, rồi ghép hình + tiếng và master
node core/render/video.mjs $D --fps 24 --workers 4 --size 1080x1920 --out $D/out/video.mp4
sh core/render/mux.sh $D/out/video.mp4 $D/out/mix.wav $D/out/demo-so-tay-bang-chung.mp4 24 2

# xem nhanh vài khung hình
node core/render/still.mjs $D 1.6 12.4 25.5 --size 1080x1920 --out $D/stills
```

Nếu đổi độ dài lời đọc: đo lại bằng `ffprobe`, rồi sửa `SUBS`, `camKeys`, thời gian các nét, `window.DUR` trong `index.html` và `starts`, `DUR` trong `mix.py` cho khớp.

## Làm video khác từ khung này

Mọi thứ đều khai báo ở đầu `index.html`, không cần sửa phần vẽ:

1. **Đổi ảnh:** thay `assets/patek-1949.png`. Chỉnh `SRC_W`, `SRC_H` (kích thước ảnh), `CROP` (số pixel viền cắt bỏ nếu ảnh có viền tối).
2. **Đặt nét mực:** hàm `P(fx, fy)` đổi toạ độ theo tỉ lệ ảnh (0–1) sang toạ độ bàn. Dùng `ellipse(...)` để khoanh, `line(...)` để gạch, rồi `S(points, bắt đầu, kết thúc, màu)`. Mực đen `INK` cho sự kiện, đỏ `RED` cho ý kiến.
3. **Camera:** sửa `camKeys` bằng `T(fx, fy, zoom)`, tức điểm cần xem nằm khoảng 700 px từ đỉnh khung, phía trên dải phụ đề.
4. **Phụ đề:** sửa `SUBS` (mỗi mục 2 dòng) và `OPINION` (khoảng thời gian hiện khung "ý kiến của mình").
5. **Nguồn:** sửa dòng `NOTES` đầu tiên (`ref: ...`). Quy ước: ghi nơi lấy ảnh; nếu không rõ thì ghi "google", không để trống.
6. **Giọng và tiếng:** sửa `voice/lines.txt` rồi chạy lại từ bước 1. `mix.py` đặt giọng theo `starts`.

## Giới hạn đã biết

- Ảnh gốc chỉ 556×756 nên mờ khi zoom trên 1,5 lần. Video thật cần evidence có độ phân giải đủ.
- Giọng "Linh" của macOS nghe máy. Pipeline chính dùng ElevenLabs.
- Không phải một style có sẵn của lemo: style one-line gốc chỉ có nét tự vẽ, không đặt ảnh nền. Trang này tự viết, chỉ dùng công cụ render, âm thanh và ghép của lemo.
- Chưa chạy `readcheck` (kiểm tra thời gian đọc chữ trên màn hình) và chưa cập nhật `window.TEXTS`.
- Nguồn trên giấy chỉ thấy khi camera chưa zoom khỏi góc dưới ảnh: lúc ảnh vừa rơi, và ở cảnh cuối.
- Câu đùa "gói trả góp dài nhất lịch sử" là bản nháp.
