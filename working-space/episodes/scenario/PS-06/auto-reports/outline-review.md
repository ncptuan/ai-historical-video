# Báo cáo của Claude: bước outline-review (dựng lại từ transcript run 50500332532; 20 lượt, ~$0.42 quy đổi API, 86s)

Đã duyệt xong outline PS-06: cả ba chương đạt `sẵn sàng, có giới hạn`. Script `check_outline.py` chưa chạy, vì hệ thống sẽ chạy sau.

Outline: `working-space/episodes/scenario/PS-06/outline.md`.

| Chương | Trạng thái | Giới hạn chính |
|---|---|---|
| 1 | sẵn sàng, có giới hạn | c01 ("80% thương hiệu") chỉ có swissinfo, nên nói "theo swissinfo". c03, c04 là lời hãng. Chưa có ảnh đồng hồ đọc được tên bộ máy. |
| 2 | sẵn sàng, có giới hạn | c15 nói "theo báo". c14 chỉ nói "tạm thời". Thị phần là khoảng của COMCO, chỉ đọc mốc đầu và cuối. |
| 3 | sẵn sàng, có giới hạn | Bỏ c23. c19, c22 là lời Swatch. Không nói chắc Swatch vẫn phải cung assortiments. e42 chưa kiểm ở khổ 9:16. |

**Nguồn mở lại lần này**
Tôi tải lại toàn văn quyết định COMCO 2019 và 2013 bằng `fetch_source.py`. Kết quả ghi trong mục "Bổ sung lúc viết kịch bản" của research, có ngày.
- **c23:** Quyết định 2019 (Rz 47–71) không có "sáu lần liên hệ" hay ngày 25.9.2018. COMCO mô tả sự chậm trễ khác với Swatch, và Swatch phản bác. Claim giữ nhãn `theo hãng` nhưng bị bỏ khỏi lời đọc. Dòng cũ trong research ghi c23 "hạ xuống chưa kiểm chứng" mâu thuẫn với bảng claim, tôi đã sửa lại.
- **c09:** Quyết định 2013 (Rz 69, 476–477) cho ngày chính xác là 8.7.2013. Ba lý do COMCO nêu là: giảm assortiments còn sớm, Sellita bị đối xử bất công, các bước giảm bộ máy quá gắt. Outline giờ theo quyết định gốc, không theo swissinfo.
- **c14:** Có nguồn gốc thứ hai. Quyết định 2013 Rz 484 nói Nivarox phải giao assortiments trong năng lực sản xuất, và Swatch hứa giao đến hết 2018.
- **c01:** Quyết định 2013 chỉ nói ETA làm "trên 80%" bộ máy bán cho bên thứ ba năm 2010. Đây là đại lượng khác, nên không xác nhận được "80% thương hiệu". Hai số không được trộn.

**Thay đổi trong outline**
- Thêm dòng trạng thái dưới mỗi chương và ở đầu file.
- Bỏ c02 và c24 khỏi chương 2, vì chương có quá nhiều số để nghe và c02 là đại lượng khác c28.
- Thêm giới hạn số nghe được cho từng chương.
- Ghi rõ điều gieo ở chương 1 và 2 được trả ở chương sau.
- Chương 3 phải nói nhận định cuối là "theo mình" và nêu giới hạn: một cơ quan, một hãng, một vụ.

Tôi cũng thêm dòng vào `LOG.md` và `decision-log.md`.

**Quyết định của chủ kênh:** không có chương nào chờ. Một lựa chọn tôi đã chốt theo khuyến nghị: nhận định "theo mình" ở chương 3 nghiêng về phía COMCO. Chủ kênh đổi được qua PR.

**Còn mở**
- Không tìm được tài liệu gốc 2016 cho c15. Tôi chỉ thử trong các quyết định đã mở, chưa tìm ngoài chỉ mục.
- Thông cáo Swatch 18.12.2019, thông cáo admin.ch 2013 và thông cáo COMCO 15.7.2020 vẫn chưa mở trực tiếp.
- Chưa có quyết định về assortiments sau 2022.
- Ảnh đồng hồ thật (R12.7) vẫn thiếu. Tôi không thay bằng ảnh kém; người viết dùng e03 với nhãn `minh hoạ` hoặc bỏ.
