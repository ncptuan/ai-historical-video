# Báo cáo của Claude: bước viewer-review-final (RESULT kind=ok turns=31 cost_usd=0.7763457999999999 secs=161)

Đã chấm xong vòng 2 cho cả 4 chương trên bản hiện tại: **chương nào cũng đạt chuẩn** (tổng 8, không còn lỗi [Hỏng hiểu]). `script.vi.txt` giữ nguyên.

| Chương | Tổng (vòng 1 → 2) | [Hỏng hiểu] | [Cứng] | Cần nguyên liệu | Cần ảnh | Phần nhìn |
|---|---|---|---|---|---|---|
| 1 | 7 → 8 | 0 | 0 | 0 | 4 | 7 |
| 2 | 7 → 8 | 0 | 0 | 1 | 3 | 8 |
| 3 | 6 → 8 | 0 | 0 | 0 | 1 | 8 |
| 4 | 7 → 8 | 0 | 2 | 1 | 2 | 7 |

Các file nằm ở `working-space/episodes/scenario/PS-10/script/section_0{1..4}/evaluation/review.md`. Theo thang của skill, chấm thêm vòng nữa sẽ không nâng điểm.

**Còn mở (không chặn chuẩn của review người xem):**
- **Chương 4, hai câu hơi gượng:** dòng 9 ("phần cấm chung về mặt số bao cả…") và dòng 17 (người xem riêng chương này không biết "thư" nào). Câu thay đã ghi trong review, sửa hay không tuỳ bạn.
- **Nguyên liệu:** chương 2 chưa nói cuộc hỏi giá 2009 kết thúc ra sao. Chương 4 chưa nói công bố của Vortic và BeckerTime khác nhau chỗ nào.
- **Ảnh:** chưa có ảnh đúng vật của hai chiếc đồng hồ Rolex mua để điều tra và của chữ khắc dưới đáy. Với chiếc Lady Date, mình thấy một ảnh Datejust nữ trên Wikimedia Commons có thể làm minh hoạ nếu ghi nhãn rõ. Ảnh ông Gordon Becker vẫn chưa tìm được.

**Trước khi sang giai đoạn 2:** verdict trên chỉ là của review người xem.
- `script-check.md` của cả 4 chương vẫn ghi **"chưa đủ điều kiện G1"**, vì nó chấm bản trước khi sửa. Cần chạy lại kiểm trung thực trên bản hiện tại.
- `script-trace.md` còn lệch số dòng và câu, cần cập nhật trước khi lập kế hoạch dựng.

Vòng này không hoàn toàn là "nghe lần đầu": trước khi đọc kịch bản mình đã thấy một phần decision-log, gaps, báo cáo apply-review và phần đầu các trace. Mình đã ghi điều này trong từng file review, ghi nối thêm vào `gaps.md`, và thêm hai lựa chọn V2-1, V2-2 vào `decision-log.md`.
