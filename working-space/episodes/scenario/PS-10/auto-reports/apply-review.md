# Báo cáo của Claude: bước apply-review (RESULT kind=ok turns=43 cost_usd=1.1062829000000003 secs=185)

Đã áp `review.md` và `script-check.md` vào kịch bản cả 4 chương của PS-10. Chưa render, chưa dịch, không đụng `chapters.json`.

## Sửa đúng như review đề xuất
- **Chương 1:** bỏ "người ta", nói thẳng BeckerTime khoan mặt số; làm rõ Date và Datejust; thêm "có khi" ở câu in chữ chuẩn độ chính xác; gom lý do "chưa đủ" thành ba ý; tách chuyện khiếu nại khỏi chuyện khách bối rối; đổi "chiếc bằng thép" thành "hai màu, thép pha vàng".
- **Chương 2:** thêm câu dẫn "phía Rolex biết từ bao giờ", bỏ năm 2006 khỏi lời, thêm "nhiều khả năng".
- **Chương 3:** làm rõ án bugi 1947, tách "làm giả" khỏi "cố ý lừa", cắt câu "bốn nhân viên".
- **Chương 4:** gọn đoạn toà đổi ý về mặt số, sửa đoạn Vortic, viết lại các câu kết.

## Sửa khác với câu đề xuất
| Chỗ | Đã viết | Lý do |
|---|---|---|
| Ch.1 người mua tưởng gì | "một mẫu chính hiệu giống như vậy" | Toà chỉ nói "tương đương", không nói "y như" |
| Ch.1 con số mười chín nghìn đô | giữ "người bán ghi" | Đây là giá do người bán ghi |
| Ch.2 ai trao đổi 2010–2013 | "phía Rolex và BeckerTime", không phải "hãng luật" | Phán quyết ghi như vậy |
| Ch.2 hai mốc thời gian | "mới biết **trang web đó** chưa đầy một năm" | Tránh chọi với lời Rolex rằng đã biết chuyện nhập đồng hồ |
| Ch.2 "thứ Rolex kiện… sau này" | "điều Rolex đem ra kiện" | Lúc phúc thẩm thì đã kiện rồi |
| Ch.3 câu "vì sao" | "Vì sao không còn gọi được là Rolex?" | Hai review lệch nhau, ưu tiên bản kiểm trung thực |
| Ch.3 "không nói được vì sao chậm" | "không đưa ra lý do nào" | Sát nguồn hơn |
| Ch.3 gấp ba | "gấp ba lợi nhuận" | "Số lợi nhuận đó" không trỏ vào đâu |
| Ch.4 mặt số, cuối 2024 | "phần cấm chung về mặt số" | Không gán chữ "bán sẵn" cho toà ở câu này |
| Ch.4 "toà cũng đổi ý" | "toà từng đổi ý" | "Cũng" không nối với ý nào |
| Ch.4 Rolex "im" sau 2013 | "vẫn không gửi thư" | "Im" nói quá |

**Không áp:** không có lỗi nào bị bỏ. Ở chỗ hai review mâu thuẫn, câu của viewer ở ch.1 ("y như vậy") và ch.3 ("vì sao gọi là làm giả") thua bản kiểm trung thực.

## Số chữ
Ch.1: 621, ch.2: 559, ch.3: 518, ch.4: 540. Tổng **2238 chữ**.

## Phát âm
Thêm một mục vào `pronounce.json`: `"web": "oép"`. Bạn nên nghe thử.

## Thiếu nguyên liệu (cần research thêm)
- **Ch.2:** cuộc hỏi giá 2009 kết thúc ra sao. Đã tra ba văn bản, không thấy. Điểm Nhịp bị chặn ở 8.
- **Ch.4:** công bố của Vortic và BeckerTime khác nhau chỗ nào. Phán quyết Vortic có manh mối (trang 25–26) nhưng chưa thành claim. Điểm Rõ bị chặn ở 8.
- **Ch.3:** lời khai "bốn nhân viên". Bản lập luận của Rolex cho thấy họ dùng nó để nói BeckerTime không chứng minh được thiệt hại đáng kể do Rolex chậm kiện. Câu vẫn đang cắt.

## Cần sửa trong research (bước này không được sửa)
- c43 vẫn ghi "Lady Date thép", trong khi đơn kiện ghi thép pha vàng.
- Chưa có claim cho ngày nộp đơn kiện (24.9.2020), nên hai câu ở ch.1 và ch.2 vẫn chưa truy được về claim.

## Trước G1
- Các lỗi đã sửa là những gì vòng review sau sẽ kiểm là đã đóng. Kịch bản chưa đạt chuẩn khi mục nguyên liệu còn mở.
- Kịch bản đã đổi đáng kể, nên `script-check.md` đã cũ. Cần một agent khác chạy lại trước G1.
- `script-trace.md` cũng lệch số dòng và câu ở cả bốn chương, nhất là ch.1 (gộp hai dòng) và ch.3 (cắt một dòng, đổi chỗ). Cần cập nhật trước khi lập kế hoạch dựng.

Các lựa chọn nội dung nằm ở mục 48–59 của `decision-log.md`. Khoảng trống đã ghi vào `gaps.md`, và tôi thêm một dòng vào `LOG.md`.
