# Báo cáo của Claude: bước outline-review (RESULT kind=ok turns=75 cost_usd=2.1750967999999995 secs=533)

Tôi đã review xong outline PS-10: **cả 4 chương đều viết được, ở mức `sẵn sàng, có giới hạn`**. `check_outline.py --all-ready` và `check_evidence.py` đều qua. Tôi không chạy `check_research.py`.

File: `working-space/episodes/scenario/PS-10/outline.md`

| Chương | Trạng thái | Giới hạn |
|---|---|---|
| 1. "Genuine Rolex?" | sẵn sàng, có giới hạn | Không có ảnh hai chiếc Rolex mua để điều tra và chiếc đã độ. Chuyện lập công ty phải nói "theo BeckerTime" |
| 2. Mười năm | sẵn sàng, có giới hạn | Lời luật sư Rolex ở phúc thẩm nói "chưa kiểm chứng", không trích nguyên văn. Không tài liệu nào đã mở giải thích vì sao sau 2013 vẫn không gửi thư |
| 3. Thắng mà không được tiền | sẵn sàng, có giới hạn | Chi tiết "bốn nhân viên" nói "theo Rolex". Không nêu số lợi nhuận, không nói án phí đã trả hay chưa |
| 4. Chữ khắc ở đáy | sẵn sàng, có giới hạn | Chưa mở văn bản lệnh cấm nên không nói chữ khắc áp dụng cho những chiếc nào. Không có ảnh mặt đáy |

**Đã sửa trong outline**
- Câu hỏi "bạn có mua không" ở chương 1 lệch về phía người bán. Toà thấy lời công bố không nói đồng hồ đã bị ghi thành mẫu khác.
- Câu treo chương 1 gợi sẵn đáp án của chương 2, nên đã đổi.
- Chương 3 làm tròn 7.579,96 thành "7.500", đã sửa thành "khoảng 7.600".
- Chương 3 và 4 được bổ sung lập luận viết thành văn của phía còn thiếu.
- Mỗi chương có thêm câu mở, thứ tự nhịp và danh sách chỗ dễ sai.

**Research và evidence**
- Tôi mở lại các văn bản gốc, không thấy câu trích nào outline dùng bị sai.
- Thêm claim c55–c61 và 7 ảnh chữ (e127–e133).

**Lựa chọn đã chọn thay bạn, chờ duyệt qua PR** (`decision-log.md`, số 29–35)
1. **Độ dài chương 4:** có thể tách làm hai hoặc giữ một và rút chi tiết. Tôi giữ một, vì các nhịp cùng trả lời một câu hỏi.
2. **Kênh nói gì về chuyện chờ mười năm:** không nêu ý kiến, nói "theo mình, nghiêng về", hoặc kết luận Rolex sai. Tôi chọn: "theo mình, nghiêng về: muốn lấy lại tiền thì Rolex đã chờ quá lâu, còn quyền chặn vẫn giữ được". Chỉ có một vụ và một toà, nên không đủ để nói chắc.
3. **Ranh giới đồ độ ở chương 4:** kênh chấm đúng sai, hoặc nêu hai phía rồi hỏi người xem. Tôi chọn nêu hai phía.
4. **Câu hỏi mua hay không ở chương 1:** giữ câu cũ, hoặc nói cả việc toà thấy công bố chưa đủ. Tôi chọn cách sau.
5. **Claim yếu chưa có nguồn thứ hai:** đưa vào lịch dùng, hoặc mặc định bỏ. Tôi chọn mặc định bỏ, riêng lời luật sư Rolex về việc nhập đồng hồ (c49) vẫn giữ kèm nhãn.

**Chỗ nguồn lệch hoặc chưa kiểm chứng**
- **Rolex biết từ bao giờ:** Rolex nói từ 11.2019, toà xác định ít nhất từ 2010. Kịch bản kể cả hai.
- **Câu khắc đáy là ý của ai:** chỉ có lời Matthew Becker trên một trang người buôn đồng hồ.
- **Lời ở phiên phúc thẩm:** chỉ có bản chép tự động. Nếu muốn trích, bạn cần nghe file ghi âm ở mốc 00:14:40 và 00:15:24.

**Còn thiếu** (chi tiết trong `gaps.md`): ảnh lớn của một chiếc BeckerTime đã độ và ảnh mặt đáy khắc chữ. Internet Archive ngoại tuyến ở một phần các lượt thử, eBay chặn truy cập (403), nên đáng thử lại sau.
