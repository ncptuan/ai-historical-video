# Báo cáo của Claude: bước viewer-review (RESULT kind=ok turns=30 cost_usd=0.5678905999999999 secs=136)

Vòng 2 của review người xem cho PS-06 đã xong. Chỉ chương 2 và 3 đạt 8. Chương 1 còn 7 và còn 3 lỗi [Hỏng hiểu], nên cả tập chưa đạt "trên 8".

Tôi không chạy script kiểm tra. Tôi cũng không sửa kịch bản, vì skill cấm sửa ở bước này.

| Chương | Tổng (vòng 1 → vòng 2) | [Hỏng hiểu] mở | [Cứng] mở | Đã đóng | Cần nguyên liệu | Cần ảnh | Phần nhìn |
|---|---|---|---|---|---|---|---|
| 1 | 7 → 7 | 3 | 2 | 3 | 0 | 4 | 6 |
| 2 | 7 → 8 | 0 | 3 | 3 | 0 | 3 | 5 |
| 3 | 7 → 8 | 0 | 3 | 5 | 0 | 3 | 6 |

- **Chương 1:** các lỗi cũ về số liệu và Nivarox đã đóng. Nhưng bản sửa mở rộng chương lên khoảng 780 chữ lời và sinh ra ba chỗ khó theo:
  - Dòng 5–8 lẫn mốc thời gian. "Mở điều tra tháng sáu" và "quyết định tháng sáu" nghe như hai việc khác nhau, và "thoả thuận đầu" xuất hiện khi chưa ai nói Swatch đã đề nghị thoả thuận nào.
  - Dòng 7 nhét sáu ý vào một đoạn.
  - Dòng 9 dồn 70%, 20%, 85–95% và hai mẫu số vào hai câu.
- **Chương 2 và 3:** không còn lỗi [Hỏng hiểu]. Chỉ còn [Cứng]. Ví dụ: hedge "lời của hãng" lặp hai lần ở chương 2, và dòng Nivarox ở chương 3 lặp tháng 12/2022 hai lần. Hai chương này đã đạt ngưỡng, nên các vòng review sau sẽ không nâng điểm thêm.
- **Cần nguyên liệu:** không có chỗ nào. Chương 2 vẫn thiếu một người để bám, và việc đó giữ nhịp ở 7.
- **Cần ảnh:** cột ảnh trong `script-trace.md` của cả ba chương chưa ánh xạ các ảnh e56–e66 mới thu. Còn thiếu ảnh Sellita, Tudor, Heinemann và Nivarox đúng vật, và e59 (Louis Erard) chưa xác minh được. Việc này chuyển cho `channel-evidence-review`. Tôi đã ghi lý do và cách khắc phục vào `gaps.md`.

Để lên 8 ở chương 1, cần sửa theo ba mục đầu trong `review.md` của chương, rồi chạy lại bước áp review.

Tôi đã ghi chỉ dẫn của chủ kênh và quyết định chấm theo thang vào `decision-log.md`, đánh dấu thay thế điểm 7/7/7 cũ. `review.md` mới thay cả ba chương và giữ lại hàng lịch sử vòng 1:
- `working-space/episodes/scenario/PS-06/script/section_01/evaluation/review.md`
- `working-space/episodes/scenario/PS-06/script/section_02/evaluation/review.md`
- `working-space/episodes/scenario/PS-06/script/section_03/evaluation/review.md`
