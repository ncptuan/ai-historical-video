# Báo cáo của Claude: bước evidence-review (RESULT kind=ok turns=32 cost_usd=0.5383462999999999 secs=267)

Bước review evidence PS-06 đã xong. `check_evidence.py` đã chạy và báo `ok: 65 images`.

**Đã đổi**
- **e56 (dây tóc cạnh sợi tóc):** đã xác minh. File lưu trùng từng byte với `File:Watch balance spring and human hair.jpg` trên Commons (Sandbachfizzy, CC BY-SA 4.0, chụp 2021). Rủi ro hạ từ `cao` xuống `thấp`. Mô tả Commons ghi đây là bánh cân bằng của Seiko 5 từ 1973, không phải bộ phận của Nivarox. Tôi đã ghi điều này vào ghi chú.
- **e63 (mặt sau Swatch Automatic):** đã xác minh. File lưu trùng từng byte với `File:Eta2842.JPG` (fitm, CC BY-SA 3.0, chụp 2008). Rủi ro hạ xuống `thấp`.
- **Cách tìm:** công cụ tìm Commons vẫn báo quá tải. Tôi đổi sang duyệt thể loại (`Category:Balance springs`, `Category:ETA SA`) rồi so byte với file đã lưu.
- **Phủ claim:** thêm dòng cho c37, c40 và c41–c47, ghi rõ chưa có vết cắt.
- **Ghi chép:** `gaps.md` và `decision-log.md` đã được cập nhật. Chỉ dẫn mới của chủ kênh được ghi vào `decision-log.md`, có đánh dấu quyết định cũ bị thay (dòng "e56, e63 giữ rủi ro `cao`").

**Còn thiếu, kèm lý do và cách xử lý**
- **e59 (tủ trưng bày Louis Erard):** vẫn chưa truy được nguồn gốc nên giữ rủi ro `cao`, chưa dùng được.
  - Đã thử: tra SHA-1 trên Commons (không ra vì file lưu là bản thu nhỏ), ảnh trong trang Wikipedia en (chỉ có logo), thể loại Louis Erard (không tồn tại), trang de/fr/it (bị 429).
  - Cách xử lý: tải e59 lên Google Lens hoặc TinEye, thử lại tìm Commons sau, hoặc thay bằng e62. Việc xoá ảnh là quyền của chủ kênh.
- **Ảnh bộ máy Sellita SW200:** `Category:Sellita` chỉ có 2 file không liên quan. `Aristomatic SW 200.png` (397×598) và `ETA-Werk.jpg` (265×271) quá nhỏ cho khung 1080×1920, nên không thu. Cách xử lý: xin ảnh báo chí của Sellita hoặc tìm ảnh SW200 độ phân giải cao có giấy phép tự do.
- **Ảnh Heinemann, Spinedi, Ducrey và nhà máy Sellita, Nivarox:** không có trên Commons, đã ghi ở `gaps.md` từ lần trước.
- **c37 (lộ trình 70/55/40/20% của thoả thuận đầu) và c40 (Sellita mua bộ máy ETA, Rz 450):** chưa có vết cắt, vì lần này tôi ưu tiên ảnh đồng hồ. Nguồn đã mở trong research, cắt được khi kịch bản chương 1 cần.
- **c41–c47:** chưa có vết cắt vì các nguồn là báo cáo sau 2020.

**Việc cần chủ kênh quyết**
- Xoá hay giữ e59.
- Có xin ảnh báo chí Sellita hay không.
- Hai claim c37 và c40 nên dùng vết cắt tài liệu, không dùng ảnh.
