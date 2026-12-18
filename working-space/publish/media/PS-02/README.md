# PS-02: gói đăng (chưa đăng)

| Thư mục | Nền tảng | File |
|---|---|---|
| `long/` | YouTube (cả tập) | `title.txt` (46 ký tự), `description.txt` (~3.930 ký tự), `thumbnail.jpg` (1280×720); `video.mp4` chưa có (dựng bằng `channel-publish-long-video`) |
| `short/chuong_NN/` | TikTok, Reels, Shorts (từng chương) | `title.txt` (38–46 ký tự), `caption.txt` (title + 6 hashtag), `thumbnail.jpg` (1080×1920); `video.mp4` chưa có (`channel-publish-short-video`) |

Thumbnail dựng bằng `uv run .agents/skills/channel-publish-pack/scripts/build_thumbnail.py PS-02`; chữ và ảnh nằm trong `thumbnails.json`.

## Còn mở trước khi đăng
- **Mốc chương trong `long/description.txt`** (0:00 / 2:52 / 5:51) tính từ intro 4,2 s + chương 168,2 / 178,5 / 147,4 s. Chương 3 vừa sửa plan ngày 2026-12-18 và các `video.mp4` có thể còn đổi: **chạy lại `chapter_marks.py PS-02` sau khi ghép bản cuối** rồi sửa mốc.
- **Tên kênh chưa chốt**, thumbnail không có tên hay logo.
- **Nguồn Wismut chưa có URL**: câu "theo một nghiên cứu sử học, tuyển không đủ người thì có ép buộc, nhiều nhất 1947" (chương 1, claim c42) chưa có trong `deep-research/PS-02.md` (outline ghi bpb/APuZ, Karlsch). Description chỉ ghi tên nguồn, không có link. Cần ghi c42 vào research rồi thêm URL.
- **Ảnh rủi ro cao trong video** (không dùng cho thumbnail): e06, e07, e10 (press kit của hãng, không ghi giấy phép), e12, e13 (ảnh bán hàng/đấu giá). Description ghi credit theo tên nguồn; chưa có tên người chụp.
- **Ảnh dùng cho thumbnail** đều rủi ro thấp: e03 (1971markus, CC BY-SA 4.0), e01 (Roger Rössing / Deutsche Fotothek, CC BY-SA 3.0 de), e15 (Raphaël Thiémard, CC BY-SA 2.0), e17 (Kameister, CC BY-SA 4.0). Thumbnail ghi rõ ảnh nào là bối cảnh/ảnh nơi chốn (toà nhà chụp 2018, Berlin 11.1989, Mannesmann Düsseldorf), không phải cảnh của sự kiện.
- **Điểm trong pack chỉ dựa một nguồn**: thumbnail chương 2 mang dòng "chỉ có lời Blümlein, chưa kiểm chứng"; mọi chi tiết về việc từ chối GUB, "khá yêu nước", đội một chục người đều chỉ có phỏng vấn Blümlein 1999. Nỗi sợ mỏ uranium và cái chết của người cha chỉ có lời Walter Lange. "10%" thuộc về gia đình Lange là theo thông cáo Richemont 21.7.2000; việc ai bán 10% năm 2003 thì không có nguồn.
- Short không có description (TikTok lấy title làm caption). Đăng lên YouTube Shorts thì cần viết description riêng.
