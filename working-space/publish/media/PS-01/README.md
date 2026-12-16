# PS-01: gói đăng (chưa đăng, chưa ghép video)

| Thư mục | Nền tảng | File |
|---|---|---|
| `long/` | YouTube (cả tập) | `title.txt` (44 ký tự), `description.txt` (~4.000 ký tự), `thumbnail.jpg` (1280×720) |
| `short/chuong_NN/` | TikTok, Reels, Shorts (từng chương) | `title.txt` (39–46 ký tự), `caption.txt` (title + hashtag, dán thẳng vào TikTok), `thumbnail.jpg` (1080×1920) |

Thumbnail dựng bằng `uv run .agents/skills/channel-publish-pack/scripts/build_thumbnail.py PS-01` (lemo-opuscar, cùng giấy kẻ ô, mực, font với video). Chữ và ảnh nằm trong `thumbnails.json` cùng thư mục.

## Còn mở trước khi đăng
- **Mốc thời gian trong `long/description.txt`** tính theo: intro 4,2 s + chương 1–5 nối liền (160,0 / 106,0 / 137,8 / 122,3 / 121,2 s), chương 1 gán `0:00` vì YouTube bắt đầu từ 0:00. Chương 3 và 4 còn đang sửa lời (LOG 2026-12-16), nên **tính lại mốc sau khi ghép bản cuối**.
- **Tên kênh chưa chốt**, nên thumbnail không có tên hay logo kênh. Thêm sau khi có tên.
- Bản long giữ 9:16 (spec), nhưng thumbnail làm 16:9 vì YouTube hiển thị thumbnail ngang. Chữ chính nằm ở giữa, cắt về 9:16 vẫn còn một phần.
- Short: chữ chính nằm trong vùng y 180–1500; vùng dưới và mép phải để trống cho giao diện TikTok/Reels.
- Short không có description (TikTok dùng title làm caption). Nếu đăng chương lên YouTube Shorts thì cần viết description riêng.
