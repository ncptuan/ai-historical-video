# PS-01: gói đăng (chưa đăng)

| Thư mục | Nền tảng | File |
|---|---|---|
| `long/` | YouTube (cả tập) | `video.mp4` (16:9, 1920×1080), `title.txt` (44 ký tự), `description.txt` (~4.000 ký tự), `thumbnail.jpg` (1280×720) |
| `short/chuong_NN/` | TikTok, Reels, Shorts (từng chương) | `title.txt` (39–46 ký tự), `caption.txt` (title + hashtag, dán thẳng vào TikTok), `thumbnail.jpg` (1080×1920) |

Thumbnail dựng bằng `uv run .agents/skills/channel-publish-pack/scripts/build_thumbnail.py PS-01` (lemo-opuscar, cùng giấy kẻ ô, mực, font với video). Chữ và ảnh nằm trong `thumbnails.json` cùng thư mục.

## Còn mở trước khi đăng
- **Mốc thời gian trong `long/description.txt`** tính theo: intro 4,2 s + chương 1–5 nối liền (160,0 / 106,0 / 137,8 / 122,3 / 121,2 s), chương 1 gán `0:00` vì YouTube bắt đầu từ 0:00. Chương 3 và 4 còn đang sửa lời (LOG 2026-12-16), nên **tính lại mốc sau khi ghép bản cuối**.
- **Tên kênh chưa chốt**, nên thumbnail không có tên hay logo kênh. Thêm sau khi có tên.
- Bản long (`long/video.mp4`) là 16:9, 1920×1080, dựng bằng `uv run .agents/skills/channel-publish-long-video/scripts/build_long.py PS-01` (skill `channel-publish-long-video`): chương dọc đặt giữa khung ngang, hai rìa có hình vẽ tay (`episodes/scenario/PS-01/side_scenes.py`), intro/outtro luôn dựng mới (tagline lấy từ `long/title.txt`). Script so mốc chương với `long/description.txt` và cảnh báo khi lệch.
- Short: chữ chính nằm trong vùng y 180–1500; vùng dưới và mép phải để trống cho giao diện TikTok/Reels.
- Short không có description (TikTok dùng title làm caption). Nếu đăng chương lên YouTube Shorts thì cần viết description riêng.
