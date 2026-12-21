# Báo cáo giai đoạn 2: bước plan-review (RESULT kind=ok turns=192 cost_usd=4.553786499999998 secs=1044)

Tôi đã review kế hoạch dựng của cả 3 chương PS-06 và sửa phần nguồn cho phép. Kế hoạch chưa được duyệt, vì chỉ chủ kênh duyệt.

`check_plan.py` còn đúng một lỗi mỗi chương: `script-trace.md` lệch số câu (29/43, 30/31, 34/37). Tôi không căn lại trace vì skill chỉ cho sửa khi chủ kênh nói có. `check_evidence.py` báo ok (74 ảnh). Ba file review nằm ở `script/section_01`, `section_02`, `section_03`, mỗi chương trong `evaluation/plan_review.md`.

**Số mục theo từng chương**

| Chương | A (chủ kênh quyết) | B (lỗi của plan) | C (builder còn thiếu) |
|---|---|---|---|
| 01 | 5 mở, 4 việc đã làm theo khuyến nghị chờ xác nhận | đã sửa | 5 mở |
| 02 | 6 mở (một trong số đó, A3 là đổi ảnh 02-8, đã làm chờ xác nhận) | đã sửa | 5 mở |
| 03 | 5 mở, 4 việc đã làm theo khuyến nghị chờ xác nhận | đã sửa | 6 mở |

**Việc chủ kênh cần quyết**
- **Trace lệch số câu (cả 3 chương):** cho agent căn lại, giữ claim và kind? Khuyến nghị: có.
- **02-19:** lời nói "Theo báo" nhưng ảnh e43 là quyết định gốc của COMCO, và chữ trên ảnh ("lợi ích chung của thị trường") khác lời "đe doạ dự án của đối thủ". Khuyến nghị đổi lời thành "Theo quyết định của COMCO…". Tôi chưa đổi vì chữ kịch bản là của chủ kênh. Nếu đổi, cần render lại `s_019.mp3` và mọi giờ sau nó đang cũ.
- **01-37:** ảnh e33@2 chỉ nói một số hãng không đủ năng lực tự làm linh kiện, hẹp hơn lời "cả ngành đang dựa vào ETA". Khuyến nghị sửa lời cho khớp ảnh.
- **Ảnh minh hoạ (R12.7):**
  - e56 (dây tóc Seiko 5) dưới câu 03-31 về Nivarox: khuyến nghị giữ vì chủ kênh đã yêu cầu ảnh này.
  - e64 (bộ máy trần) dưới 02-10 và 02-21 không nói gì về "đổi chỗ" hay "dây chuyền": khuyến nghị giữ ở 02-10, bỏ ở 02-21.
  - e05 (Cité du Temps) ở 03-2 không chứng minh gì: khuyến nghị bỏ.
- **03-35:** ảnh chỉ có vế "không mở điều tra vì không tương xứng", chưa có chữ cho "dấu hiệu vi phạm nhẹ". Giữ lời hay bỏ vế đó.
- **Mở đầu chương 01:** 7,9 s đầu chỉ có chữ viết tay đỏ, chưa có ảnh. Khuyến nghị giữ vì R2 cấm lấp bằng ảnh "trông giống".
- **"Bàn dày lên" ở chương 01:** bàn chỉ lên tới 3 ảnh cùng lúc, nên dòng Cảm xúc chưa thành hình. Tôi đã ghi mật độ theo số ảnh thật.
- **Gloss tiếng Việt cho chữ Đức và Anh trên ảnh:** tôi thêm bản dịch cho 74 nét (29 + 16 + 29), cần chủ kênh kiểm lại và quyết cách hiện.

**Việc đã làm theo khuyến nghị (ghi trong decision-log, chủ kênh xác nhận hoặc huỷ)**
- **Đổi ảnh 02-8:** đổi từ e36 sang e55 (thông cáo COMCO 2020: "nếu thị trường không phát triển như dự kiến 2013"). Lý do: e36 chỉ nói "xấu đi mạnh". Lời giữ nguyên.
- **Ảnh mới e67–e75:** cắt từ PDF gốc COMCO 2013, 2016, 2019, 2020.
  - Đóng 9 chỗ thiếu ảnh: 01-14, 01-15, 01-16, 01-24, 02-17, 03-6, 03-13, 03-24, 03-33.
  - Giới hạn: e75 bắt đầu giữa câu; e71 không đúng từng chữ "chỉ xét bộ máy của ETA".
- **Thêm nét mực ở 01-11, 01-25, 03-8** bằng ảnh đã có: e24, e27@2, e70.
- **Chuẩn hoá `chapters.json` và dựng lại `plan.md`:**
  - Schema lệch: `lands.id`, `clear` và `sfx` là chuỗi nên `check_plan.py` dừng bằng `KeyError`.
  - Ảnh hạ cánh trước câu 0,3 s.
  - Mật độ ghi theo cảm xúc thay vì số ảnh.
  - Từ khoá là chữ số, không có trong lời.
  - Đoạn dựng mở bằng "Đó", "Nó", "Bên kia".

**Còn mở hoặc chưa kiểm**
- **Khoảng trống còn lại (ghi trong `gaps.md`, có lý do):**
  - 01-20 (thoả thuận riêng của Swatch 2013).
  - 02-24, 02-25 (chỉ chữ viết tay).
  - 03-11 (Swatch cân nhắc kiện đòi bồi thường): câu có trong bài swissinfo, nhưng lệnh chụp bằng chromium cần phê duyệt mà lần chạy này không có người duyệt.
  - 03-35 (vế "vi phạm nhẹ").
  - 03-15 (ảnh e40 cắt cụt dòng nêu tên Heinemann).
- **Chưa kiểm:**
  - Không nghe âm thanh; giờ nét lấy từ ASR, và ba nét ở đầu câu không có đệm 0,15 s.
  - Chưa kiểm nét mực cuối chương vì JSON chưa có giờ và độ dài của nhóm chữ viết tay.
  - Chưa kiểm vết cắt mới ở khung 9:16 thật.
- **Builder cần thêm:** âm cho nét viết tay, giá trị hợp lệ của `clear.how` (tôi đặt `fade`), vị trí hiện gloss, toạ độ cho ảnh mới.

Tôi đã ghi `decision-log.md`, `gaps.md` và `LOG.md` (một dòng ngày 2026-12-2
