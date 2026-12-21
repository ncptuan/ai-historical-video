# Báo cáo giai đoạn 3: bước pack (RESULT kind=ok turns=31 cost_usd=0.6530324000000001 secs=129)

Gói đăng PS-06 đã xong và `check_pack.py` đạt (ok, không có lỗi). Gói nằm ở `working-space/publish/media/PS-06/`. Tôi đã nhìn cả 4 thumbnail: chữ không đè ảnh và không tràn trang. Tôi chưa commit gì.

**Tiêu đề**
- Video dài (43 ký tự): "Swatch có quyền ngừng bán bộ máy ETA không?"
- Chương 1 (36 ký tự): "Swatch nói không làm siêu thị bộ máy"
- Chương 2 (38 ký tự): "Lộ trình 75, 65, 55 của ETA: ai thắng?"
- Chương 3 (39 ký tự): "Hết hạn 2019: Swatch có được ngừng bán?"

**Mô tả và mốc chương**
- Mô tả video dài có 3.999 ký tự, sát trần 4.000 nên sửa chữ nào cũng phải đếm lại.
- Mốc chương là 0:00, 4:09 và 7:02, đo từ `video.mp4` cộng intro 4,2 giây.
- Mỗi short có `caption.txt` gồm tiêu đề và 6 hashtag.

**Thumbnail**
- Ảnh dùng toàn rủi ro thấp: e30 (nhà máy ETA, chụp 2009), e64 (bộ máy cơ, CC0, ghi "chỉ để minh hoạ") và e60 (bảng trụ sở COMCO, CC0).
- Chương 2 tôi đổi từ e01 sang e64, vì ở khổ 9:16 e01 chỉ hiện chữ "Referenzmenge", không thấy 75/65/55. Lý do ghi trong `decision-log.md`.

**Còn mở trước khi đăng**
- Mốc chương sẽ lệch nếu video chương đổi: chạy lại `chapter_marks.py PS-06` sau khi ghép bản cuối.
- Chưa có tên kênh nên thumbnail không có tên hay logo.
- Mô tả có link tới trang chỉ mục COMCO thay vì PDF báo cáo Nivarox 6.12.2022, vì URL PDF quá dài so với trần ký tự. Tôi cũng bỏ thông cáo Swatch 18.12.2019 và RPW 2016/4 khỏi danh sách nguồn. Các lựa chọn này nằm trong `decision-log.md`.
- Ảnh swissinfo (e23–e41) có bản quyền SWI, rủi ro trung bình, nên không dùng cho thumbnail. e59 rủi ro cao vì chưa xác minh được nguồn.
- Khối "giới hạn" trong mô tả ghi các điểm chỉ có một nguồn hoặc một phía:
  - Con số 80% thương hiệu chỉ có ở swissinfo 2011.
  - Lời của Hayek, 700.000 bộ máy, tăng giá và "ETA không còn thống lĩnh" chỉ là lời Swatch.
  - Lý do COMCO từ chối sửa thoả thuận năm 2016 tôi dẫn theo báo.
  - Từ sau 6.12.2022 không có tài liệu Nivarox nào được công bố, và tôi không phân biệt được "chưa có" với "chưa công bố".

Tôi không thêm khoảng trống mới vào `gaps.md`, vì các mục thiếu của tập đã có sẵn ở đó. Tôi không ghép video short hay dài và không đổi cột Status trong bảng planning.
