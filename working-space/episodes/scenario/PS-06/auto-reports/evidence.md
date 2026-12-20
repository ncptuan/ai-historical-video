# Báo cáo của Claude: bước evidence (dựng lại từ transcript run 50489774087; 188 lượt, ~$2.18 quy đổi API, 956s)

Bước evidence PS-06 lần này đã xong phần nội dung. Mỗi claim c01–c36 có hàng evidence hoặc dòng "đã thử". Tôi không chạy `check_evidence.py` vì hệ thống sẽ chạy sau.

Kết quả nằm ở `working-space/episodes/evidences/PS-06/evidence.md`, gồm 42 ảnh (e01–e42) và mục `## Phủ claim` ở cuối. Tôi đã mở lại từng ảnh chữ bằng Read để đọc câu pick, trừ e02 và các ảnh e01, e03–e05 từ lần trước. Riêng e42 ghi `chưa kiểm` vì ảnh rộng 2200 px, chữ có thể nhỏ ở 9:16.

**Việc đã làm**
- **Tài liệu COMCO:** tải lại quyết định 2013, 2019, 2020 và báo cáo Nivarox 2022 bằng `fetch_source.py`. Cắt từng câu hoặc bảng mà một claim dựa vào, ra e06–e22 (gồm bảng 3 thị phần 2011–2019). Quyết định 2013 giờ có văn bản gốc cho c10, c11, c12 (e17–e20).
- **Trang báo và thông cáo:** chụp một câu ngắn bằng `web_shot.py` (rủi ro `trung bình`), ra e23–e29, e31–e42. Tôi sửa `web_shot.py` để ẩn lớp phủ cố định. Nền ảnh vẫn xám nên tôi chỉnh sáng cả ảnh (chữ không đổi), và đã ghi trong `ghi chú`.
- **Thông cáo Swatch 18.12.2019:** swatchgroup.com vẫn timeout, nhưng mở được bản lưu Wayback Machine. c23 là lời của hãng (`theo hãng`), chưa đối chiếu hồ sơ COMCO. Tôi đã cập nhật dòng c23 trong file research.
- **Ảnh tự do:** có ảnh nhà máy ETA ở Grenchen, CC BY-SA 3.0 (e30).
- **Nhật ký quyết định:** thêm mục lần 3, thay dòng cũ "thông cáo Swatch không mở được".

**Claim chưa có ảnh (đã thử, ghi trong bảng phủ claim)**
- **c14:** thông cáo admin.ch 2013 trả 403/404.
- **c15:** banner cookie che câu hai lần.
- **c25:** câu nằm trong phần ẩn của trang swissinfo.

c19 và c22 chỉ có ảnh từ báo (e39). Câu "de facto impossible" và số "Sellita 1 triệu, gấp đôi ETA" đã đọc được trong bản lưu Wayback nhưng chưa chụp, vì Wayback từ chối kết nối ở lần thử thứ hai.

**Nguồn chưa mở**
- Thông cáo admin.ch 25.10.2013.
- Thông cáo COMCO 15.7.2020, không tìm được đường dẫn hiện hành.
- Ảnh Yahoo/Reuters bị hộp thoại cookie che.

**Chưa có ảnh người hoặc nơi:** Heinemann, Stas, Spinedi, Ducrey, Sellita, Nivarox. Tìm Commons bằng ít nhất hai từ khoá, không có ảnh đúng. Tìm trụ sở COMCO ở Bern bị Commons từ chối (429) nên chưa kiểm.
