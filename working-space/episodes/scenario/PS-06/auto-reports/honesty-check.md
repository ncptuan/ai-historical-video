# Báo cáo của Claude: bước honesty-check (RESULT kind=ok turns=24 cost_usd=0.6190629 secs=161)

Tôi đã kiểm xong cả ba chương PS-06. Mỗi chương có một file `script-check.md`, và cả ba đều chưa đủ điều kiện G1. Đây là vòng 1 nên chưa có verdict vòng trước để so. Tôi không chạy script kiểm tra, vì hệ thống sẽ chạy sau.

| Chương | File | Số câu | Truy được | Chưa truy | Gán nhãn sai | Bịa | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | `working-space/episodes/scenario/PS-06/script/section_01/evaluation/script-check.md` | 29 | 27 | 2 | 0 | 0 | chưa |
| 2 | `working-space/episodes/scenario/PS-06/script/section_02/evaluation/script-check.md` | 30 | 27 | 2 | 0 | 1 | chưa |
| 3 | `working-space/episodes/scenario/PS-06/script/section_03/evaluation/script-check.md` | 34 | 30 | 2 | 2 | 0 | chưa |

**Lỗi chính cần sửa**
- **Chương 3, câu 8.3:** "cả hai nói đúng" kể một chỗ nguồn lệch như đã phân xử. Research ghi COMCO vẫn coi ETA thống lĩnh, còn Swatch nói COMCO tính sản lượng tự dùng của ETA "một cách chọn lọc". Script bỏ phần bất đồng đó.
- **Chương 3, câu 6.2:** kết luận "không tự do ngừng, nhưng cuối cùng được" bị gán là "câu của COMCO". Đó là cách research tóm lại, không có quyết định nào viết câu này.
- **Chương 2, câu 8.1:** "ít hơn bảy trăm nghìn bộ máy" sai nghĩa. Nguồn nói giảm 700.000 so với năm nay, không phải tổng đơn dưới 700.000.
- **Chương 2, câu 7.1:** "Swatch thì không vui" là cảm xúc không có nguồn.
- **Chương 1, câu 7.1–7.2:** lời phản ứng của các hãng độc lập là hồi tháng 7.2011, nhưng đặt sau quyết định tháng 12.
- **Chương 3, câu 12.4:** "chưa thấy quyết định nào mới" không có bước tìm nào ghi trong research.
- **Lệch số nhỏ:** "hơn một nửa" ở chương 2 câu 5.3 và "dưới 250 người" ở chương 3 câu 2.2. Nguồn ghi 50–60% và không quá 250.

Điểm tranh luận loại 3 có đủ ở cả ba chương. Không thấy gợi ý mua, "như hình", hay hài vào người chịu thiệt. Các tấm evidence dạng chữ đều có mark đọc được ở 9:16, và không tấm nào có rủi ro bản quyền cao. Riêng e42 ghi "chưa kiểm", nhưng script không dùng nó.

Tôi mở lại bài swissinfo 25.10.2013 và xác nhận c13: nguồn có câu COMCO có thể xét lại nếu thị trường xấu đi mạnh. Câu 4.2 của chương 2 vì vậy được tính là truy được. Quyết định gom về ba chỗ nhỏ, đã ghi vào `decision-log.md`.

Có ba chỗ để chủ kênh chọn. Trong mỗi chỗ cả hai hướng đều đúng sự thật, chỉ khác nhịp kể:
- **Chương 1, câu 7.1–7.2:** thêm mốc "tháng bảy", hay chuyển hai câu lên trước đoạn quyết định tháng 12.
- **Chương 3, câu 8.3:** giữ "hai con số không loại trừ nhau" (gắn "theo mình"), hay chỉ kể hai phía.
- **Chương 3, câu 12.4:** cắt, hay bổ sung bước tìm vào research rồi giữ.

Tôi không sửa kịch bản, research hay evidence. Việc áp các sửa này là bước sau.
