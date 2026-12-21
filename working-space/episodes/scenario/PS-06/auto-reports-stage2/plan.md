# Báo cáo giai đoạn 2: bước plan (RESULT kind=ok turns=44 cost_usd=1.8287813000000004 secs=569)

Mình đã lập xong kế hoạch dựng cho cả 3 chương PS-06, mỗi chương một `chapters.json` và một `plan.md` trong thư mục `section_NN`. Chưa render, không sửa chữ kịch bản, và kế hoạch chưa được chủ kênh duyệt. Mình cũng chưa chạy kiểm tra tự động nào ngoài việc kiểm cấu trúc JSON và số câu khớp số file giọng.

Thời điểm các nét lấy từ `words.json` (ASR của giọng đã thu). Với tên riêng bị nhận sai (ví dụ "Celita"), mình thêm biến thể từ khoá để khớp. Kết quả: 0 nét phải ước lượng.

| Chương | Câu / thời lượng | Ảnh dùng | Câu bàn trống | Nét trên ảnh (đen / đỏ) | Nét viết trên giấy (đen / đỏ) | Cờ |
|---|---|---|---|---|---|---|
| 01 "Siêu thị bộ máy" | 43 câu, 243,6 s, 6 đoạn dựng | 18 | 6 (dãy dài nhất 3 câu) | 23 / 0 | 9 / 11 | 14 |
| 02 "75, 65, 55" | 31 câu, 168 s, 4 đoạn dựng | 12 | 6 (dãy dài nhất 3 câu) | 18 / 2 | 5 / 8 | 13 |
| 03 "Hết hạn" | 37 câu, 208,4 s, 5 đoạn dựng | 20 | 3 (dãy dài nhất 1 câu) | 23 / 3 | 7 / 6 | 17 |

- **Khớp giọng:** số câu khớp số file `s_*.mp3` ở cả ba chương, và tổng thời lượng lệch `voice.mp3` 0,00 s.
- **Các cờ:**
  - `thiếu ảnh` ở khoảng 11 câu (cả ba chương), vì thiếu vết cắt cho c06, c15, c18, c22, c32, c34, c37, c40.
  - `ý kiến thiếu "theo mình"`: các câu ý kiến nằm trong khối đã mở bằng "Theo mình".
  - Cờ ghi chú cho các ảnh minh hoạ và ảnh chụp khác năm sự kiện.
- **Ảnh đồng hồ:** chỉ có e03, e63, e64, e56, đều gắn nhãn tay "minh hoạ" và không đọc được chữ ETA hay Sellita. Mình không dùng e59 (chưa xác minh giấy phép), e49 và e42 (theo outline).
- **Camera:** đổi chế độ khá nhiều (21 lần trong 43 câu ở chương 1) vì quy tắc "`in` không đi chung với ink".

Cần chủ kênh quyết (kế hoạch chưa duyệt):
- **Trace lệch:** `script-trace.md` có cột `evidence` trống ở cả ba chương và lệch số câu với lời đã sửa (chương 1 có 29 hàng cho 43 câu, chương 2 là 30/31, chương 3 là 34/37). Mình chọn ảnh theo cột `claim` của `evidence.md`. Claim và loại câu (fact/opinion/transition) ghi theo chữ của câu, không theo trace.
- **Chữ trên ảnh hẹp hơn lời:** ở 02-8, ảnh nói "deteriorate dramatically" còn lời nói "khác hẳn dự kiến". Ở 02-19, lời nói "theo báo" nhưng ảnh là quyết định gốc của COMCO. Mình giữ pick và gắn cờ, việc sửa lời thuộc bước áp review.
- **Nhãn năm chụp:** ảnh người và nơi chốn chụp khác năm sự kiện (e04, e30, e60, e62, e05) mang nhãn "chụp <năm>".
- **Đoạn không ảnh:** 02-23 đến 02-29 và 03-27 đến 03-30 chỉ có chữ viết tay, vì chưa có ảnh đúng vật.
- **Từ chương trước:** việc cắt thêm vết cắt cho c37, c40, c15 và c18 nằm ở bước evidence (đã ghi vào `gaps.md`).

Đã ghi thêm: một dòng vào `LOG.md`, mục "Lập kế hoạch dựng" vào `decision-log.md`, và 3 dòng vào `gaps.md`.

Còn mở: căn từ nét mực chính xác trước khi render (hiện dựa vào ASR). Một agent khác phải review kế hoạch này (R11.1), vì mình là người lập.
