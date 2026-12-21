# PS-06: gói đăng (chưa đăng)

| Thư mục | Nền tảng | File |
|---|---|---|
| `long/` | YouTube (cả tập) | `title.txt` (43 ký tự), `description.txt` (~3.999 ký tự), `thumbnail.jpg` (1280×720); `video.mp4` chưa có (`channel-publish-long-video`) |
| `short/chuong_NN/` | TikTok, Reels, Shorts (từng chương) | `title.txt` (36–39 ký tự), `caption.txt` (title + 6 hashtag), `thumbnail.jpg` (1080×1920); `video.mp4` chưa có (`channel-publish-short-video`) |

Thumbnail dựng bằng `uv run .agents/skills/channel-publish-pack/scripts/build_thumbnail.py PS-06`; chữ và ảnh nằm trong `thumbnails.json`.

## Còn mở trước khi đăng
- **Mốc chương** trong `long/description.txt` (0:00 / 4:09 / 7:02) tính từ intro 4,2 s + chương 245,0 / 172,3 / 210,2 s. **Chạy lại `chapter_marks.py PS-06` sau khi ghép bản cuối** nếu video chương đổi.
- **Description sát trần 4.000 ký tự** (3.999). Sửa chữ thì đếm lại.
- **Tên kênh chưa chốt**: thumbnail không có tên hay logo.
- **Link Nivarox** trong description trỏ trang chỉ mục COMCO (https://www.weko.admin.ch/de/entscheide) vì URL PDF báo cáo 6.12.2022 quá dài so với trần ký tự; PDF có trong research [13].
- **Điểm chỉ dựa một nguồn hoặc lời một phía** (đã ghi trong khối "giới hạn"): "80% thương hiệu" chỉ từ swissinfo 2011; lời Hayek, ngoại lệ hãng nhỏ "không dùng được", "ETA không còn thống lĩnh", 700.000 bộ máy và tăng giá chỉ là lời Swatch; lý do COMCO từ chối sửa năm 2016 dẫn theo báo; Nivarox sau 6.12.2022 không có công bố nào (xem `gaps.md`).
- **Ảnh thumbnail** đều rủi ro thấp: e30 (landrit.jan.kenan, CC BY-SA 3.0; nhà máy ETA chụp 2009), e64 (Ofbarea, CC0; bộ máy cơ chụp 2009, thumbnail ghi "chỉ để minh hoạ"), e60 (Hadi, CC0; bảng trụ sở COMCO chụp 2021). Cả ba có tác giả trong evidence.md.
- **Ảnh trong video không dùng cho thumbnail**: các trang báo swissinfo (e23–e41, rủi ro trung bình, bản quyền SWI) và e59 (rủi ro cao, nguồn chưa xác minh; xem gaps.md). Description ghi credit theo tên nguồn và tác giả Commons.
- Short không có description (TikTok lấy title làm caption). Đăng YouTube Shorts thì viết description riêng.
