<!--
Mẫu review VIDEO của chủ kênh (giai đoạn 2). Chép file này thành working-space/episodes/scenario/<ID>/owner-review.md
TRÊN NHÁNH <id>/stage-2-video (sửa trực tiếp trên GitHub: chọn nhánh đó, Add file -> Create new file),
viết ý kiến vào mục của bước, xoá/để trống mục không cần. Rồi chạy workflow stage-2-video với episode_id=<ID>, không cần điền ô nào khác.
Hệ thống làm lại bước sớm nhất bạn viết và MỌI bước sau nó, nhưng chỉ SỬA ĐÚNG CHỖ bạn nêu, không lập lại từ đầu.
Dòng chú thích kiểu này bị bỏ qua. Tên mục phải đúng như dưới đây, sai tên thì workflow dừng ngay và báo.

Nên ghi rõ CHƯƠNG và CÂU hoặc mốc thời gian (ví dụ "chương 02, 0:42"), và mô tả điều bạn thấy.

Chọn mục theo gốc của lỗi:
- render-prep: nét mực lệch chữ, vẽ đè lên ảnh, ảnh nhỏ khó đọc, thiếu dòng nguồn, camera zoom sai, chương kết khi nét còn vẽ dở.
- plan: chọn sai ảnh cho câu, thiếu hoặc thừa ảnh, thứ tự ảnh, chữ pick sai.
- plan-review: tiêu chí review kế hoạch cần chặt hơn.
- render: lỗi kỹ thuật khi dựng (mất tiếng, lệch độ dài, giật hình). Mục này chỉ chạy lại việc dựng, không sửa kế hoạch.
- voice: đọc sai tên, ngắt nghỉ lạ, tốc độ. Nhớ thêm tên đọc sai vào working-space/tools/voice/pronounce.json. Chạy lại voice tốn credit Vbee cho câu đổi.
- align: từ bị căn sai thời điểm.
- chung: ý kiến áp cho mọi bước chạy lại.
-->

## voice
<!-- ví dụ: chương 3 đọc "Nivarox" sai; chậm lại ở câu mở đầu -->

## align
<!-- ví dụ: chương 1 từ "Swatch" căn lệch -->

## plan
<!-- ví dụ: chương 2, câu "Sellita ...": dùng ảnh e17 thay e12 -->

## plan-review
<!-- -->

## render-prep
<!-- ví dụ: chương 1 0:42 nét gạch chân lệch sang trái; chương 3 kết thúc khi nét còn đang vẽ -->

## render
<!-- ví dụ: chương 2 mất tiếng ở giây 30 -->

## chung
<!-- ý kiến áp cho mọi bước chạy lại -->
