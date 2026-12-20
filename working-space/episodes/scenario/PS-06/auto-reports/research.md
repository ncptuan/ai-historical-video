# Báo cáo của Claude: bước research (dựng lại từ transcript run 50468739299; 90 lượt, ~$1.48 quy đổi API, 623s)

Tôi đã làm lại research PS-06 và mở được toàn văn ba quyết định của COMCO (cơ quan cạnh tranh Thụy Sĩ). Riêng thông cáo của Swatch ngày 18.12.2019 thì vẫn chưa mở được. Tôi chưa chạy `check_research.py`, vì hệ thống sẽ chạy sau.

File kết quả: `working-space/channel_planning/deep-research/PS-06.md`. Dòng slate đã trỏ sẵn tới file này và Status đang là `🔎 đang research`, nên tôi không đổi.

**Đã mở thêm**
- **Ba quyết định gốc của COMCO:** 21.10.2013, 16.12.2019 và 13.7.2020. Đường dẫn cũ trả 404, nên tôi lấy đường dẫn hiện hành từ trang chỉ mục "Entscheide" của weko.admin.ch rồi tải bằng `fetch_source.py`.
- **Ba bài swissinfo:** các bài 2011, 2016 và 2019. Các trích dẫn "tóm tắt" ở c01, c05, c08 và c16–c19 giờ là nguyên văn.
- **Claim mới:** thêm c26–c34, gồm thị phần chính thức 2010–2019, nội dung biện pháp tạm thời, kết luận 2020 và quy mô Swatch.

**Hai tranh cãi cũ đã giải được**
- **Ngày quyết định tạm thời:** quyết định gốc ghi 16.12.2019. Ngày 18–19.12 chỉ là ngày báo chí đưa tin.
- **Sellita hay ETA thống lĩnh:** hai bên đo hai đại lượng khác nhau, và cả hai khớp số COMCO. Số của COMCO bị che thành khoảng, không phải số đơn.

| Năm 2019 | ETA | Sellita |
|---|---|---|
| Thị phần bán cho bên thứ ba | 30–40% | 50–60% |
| Sản lượng toàn bộ máy cơ làm ở Thụy Sĩ | 60–70% | 10–20% |

COMCO kết luận ETA vẫn thống lĩnh, dựa trên cả sản lượng và năng lực sản xuất.

**Claim sửa so với lần trước**
- **Biện pháp tạm thời 16.12.2019:** ETA tạm ngừng giao cho khách hiện có từ 1.1.2020, trừ hàng tồn đọng. Ngoại lệ là công ty độc lập có tối đa 250 nhân sự, với số lượng không quá mức giao năm 2018. Bản tin cũ ghi "đối thủ lớn", chưa chính xác.
- **Lộ trình 75/65/55% (c12):** nay dẫn nguyên văn từ quyết định gốc.
- **Thoả thuận đầu (11.2.2013, c09):** COMCO không duyệt và trả về thương lượng lại. Tháng 7 chỉ có ở swissinfo.

**Còn chưa mở hoặc đã hạ nhãn**
- **Thông cáo Swatch 18.12.2019:** swatchgroup.com timeout 3 lần, kể cả trang chỉ mục. Hệ quả:
  - c23 (Swatch nói liên hệ COMCO sáu lần) hạ xuống `chưa kiểm chứng`.
  - Số "Sellita 1 triệu, gấp đôi ETA" đã bỏ khỏi c22.
  - Lời Swatch ở c19 và c22 lấy từ swissinfo.
- **Assortiments (bộ phận điều chỉnh của bộ máy):** quyết định 2020 chỉ xét bộ máy ETA. Claim "Swatch vẫn phải cung assortiments" chỉ có từ Reuters và thông cáo 2013, nên script không nên nói chắc. Thủ tục riêng với Nivarox (công ty con làm assortiments) mới thấy tên trong chỉ mục COMCO ("Assortiments von Nivarox", 6.12.2022), chưa mở.
- **Quyết định 2013:** tôi chỉ đọc phần thoả thuận, chưa đọc hết phần lập luận. Các câu về 2013 ở c26 lấy từ phần tóm tắt trong quyết định 2019 và 2020.
- **Thông cáo 2013 của COMCO (admin.ch):** lần này trả 403, nên c10 và c14 vẫn dựa vào bản đã đọc lần trước. Quyết định gốc đã thay được phần cần thiết.

Nhật ký quyết định có thêm bảng "Làm lại bước research". Ba dòng cũ (không mở được toàn văn, ngày 16 hay 18.12, Sellita hay ETA) đã ghi rõ là bị thay thế và lý do.
