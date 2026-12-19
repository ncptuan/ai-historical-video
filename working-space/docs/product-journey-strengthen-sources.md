# Làm nguồn của chuỗi "Hành trình sản phẩm" mạnh hơn

> Hỏi (2026-12-18): sau khi có `phrase_02_planning.md`, cần làm gì để nguồn mạnh hơn?
> Liên quan: [phrase_02_planning.md](../channel_planning/phrase_02_planning.md) · [research](../../_bmad-output/research-watch-product-journeys/research-watch-product-journeys.md) · luật R3, R12.8 trong [channel-rules.md](../rules/channel-rules.md)

## Nguồn yếu thuộc ba loại

| Loại | Dấu hiệu | Cách xử lý |
|---|---|---|
| 1. Chỉ có Wikipedia hoặc trang hãng | Casio, Omega, Seiko, Citizen, Nomos, Breitling... | Mở **nguồn gốc** mà Wikipedia trích; tìm một nguồn độc lập thứ hai. Claim có lợi cho hãng phải có nguồn độc lập hoặc nói "theo hãng" (R3) |
| 2. Trang chính bị chặn (403/404) | rolex.com, tudorwatch.com, IWC, Vacheron, FHS, Business Wire, Smithsonian, MoMA, Bloomberg | Thử bản lưu (archive.org), hoặc chủ kênh mở bằng trình duyệt thật rồi dán nội dung; nếu vẫn không được, thay bằng nguồn khác cho đúng claim đó |
| 3. Nguồn mâu thuẫn thật | giá Royal Oak, "đầu tiên" của Cal. 11, doanh thu Richard Mille, MoMA 1958/1960 | Tìm tài liệu gốc (bảng giá, hồ sơ, thông cáo); không có thì kể mâu thuẫn cho khán giả (R3, R12.8), không chọn một phía |

## Loại tài liệu gốc nên tìm (không hứa là có)

- **Số liệu doanh nghiệp:** báo cáo thường niên Swatch Group, Richemont, LVMH; hồ sơ SEC (Movado đã có, Citizen/Fossil nếu cần); báo cáo LuxeConsult/Morgan Stanley (Rolex, Richard Mille).
- **Thống kê ngành:** số xuất khẩu của Liên đoàn đồng hồ Thuỵ Sĩ (FH), hải quan Thuỵ Sĩ, cho Apple vs Thuỵ Sĩ.
- **Hồ sơ nhà nước, toà án:** USITC (vụ Apple/Masimo), phán quyết CAFC đã có; hồ sơ NASA, Smithsonian NASM cho Omega và Bulova.
- **Bằng sáng chế, nhãn hiệu:** Espacenet/Google Patents (Reverso, Accutron, Astron), WIPO, Swissreg (cho "patent hay trademark" của Luminor).
- **Báo đương thời số hoá:** báo Thuỵ Sĩ (e-newspaperarchives.ch), Gallica, tạp chí ngành đương thời.
- **Sách và phỏng vấn người trong cuộc:** Jack Heuer (TAG), Elmar Mock (Swatch), Kikuo Ibe (G-Shock), Donzé (lịch sử ngành Thuỵ Sĩ).

## Thứ tự làm

1. **Nhóm A trước** (PS-34 AP Royal Oak, PS-52 Apple Watch, PS-42 Swatch): đã gần đủ, chỉ cần giải các điểm lệch ghi trong bảng.
2. **Seiko (PS-28)** tiếp theo vì chủ kênh quan tâm: chưa có nguồn độc lập nào, cần trang lịch sử Seiko, bằng sáng chế Astron, báo Nhật đương thời.
3. **Nhóm B** theo điểm. **Nhóm C giữ nguyên**, không tốn công trước khi có tập nào chọn.
4. Mỗi hãng chạy qua `channel-slate-research` rồi `channel-slate-review` (mỗi lần một ID), không làm hàng loạt: kịch bản chỉ cần chắc ở những mốc nó dùng.

## Quy tắc khi mở nguồn

- Một mốc chỉ được nâng nhãn khi trang đã mở được và trích dẫn được. Snippet tìm kiếm không tính.
- Wikipedia không tính là nguồn độc lập (R3). Mốc nào chỉ có Wikipedia vẫn ghi `chưa kiểm chứng` hoặc `theo hãng`.
- Con số doanh thu hoặc số bán phải ghi rõ ai công bố (hãng, ước tính của bên thứ ba), vì các nguồn chưa thống nhất.

## Vì sao trang hãng bị chặn, và lần thử lại (2026-12-18)

- **Lý do:** trang hãng đặt chống bot (kiểu Cloudflare/Akamai). Request không phải trình duyệt thật, hoặc từ dải IP máy chủ, bị trả 403, dù người dùng mở trình duyệt vẫn xem được. Đây là chặn kỹ thuật, không phải trang không tồn tại.
- **Thử lại:** tìm được địa chỉ chính xác trang lịch sử của Rolex, Tudor, Vacheron, IWC. Mở thử đều **403**. Công cụ đọc web của agent không cho vào archive.org, nên không lấy bản lưu được. Không tìm cách lách.
- **Mở được:** PDF lịch sử của Tudor (đã trích chữ). Nội dung là nguồn hãng, ghi "theo hãng".
- **Việc còn lại cho chủ kênh:** mở các trang đó bằng trình duyệt thật rồi dán nội dung hoặc lưu thành PDF vào thư mục research, hoặc dùng Claude in Chrome nếu muốn agent làm thay. Danh sách ưu tiên: Rolex (Oyster 1926), Vacheron (timeline, Historiques 222), IWC (hai bài Ingenieur SL, nghi mâu thuẫn số lượng), TAG Heuer (lịch sử 1985–2004).

## Cách để agent tự lấy trang bị chặn (2026-12-18)

Đã thử: `curl` thường chạy trên máy chủ kênh (Mac của chủ kênh) cũng trả **403** ở Rolex, Vacheron, IWC. Vậy không phải do IP máy chủ của agent, mà do trang cần một trình duyệt thật (chạy JavaScript, có cookie).

| Cách | Cần setup | Ghi chú |
|---|---|---|
| **A. Claude in Chrome** (khuyến nghị) | Cài tiện ích Claude in Chrome vào Chrome đã có trên máy, đăng nhập; agent dùng skill `chrome-browser` | Chạy trong Chrome thật của chủ kênh, như người xem trang. Nên làm trước |
| B. Trình duyệt tự động (Playwright) | Máy đã có Chromium của Playwright; thêm MCP server hoặc script đọc trang, chạy Chrome thật có giao diện | Có thể vẫn bị thử thách chống bot; gặp captcha thì dừng, không lách |
| C. Lưu tay | Chủ kênh lưu trang thành PDF vào thư mục research | Chậm, chỉ dùng cho vài trang còn lại |

Quy tắc: chỉ đọc trang công khai, ít request, không giả danh hay lách captcha; trang nào vẫn chặn thì ghi "chưa kiểm" như hiện nay.

## Kết quả sau khi bật Claude in Chrome (2026-12-19)

- Dùng **một agent Haiku**, một tab, đi lần lượt từng URL, lưu chữ nguyên văn (`get_page_text`) vào `_bmad-output/research-watch-product-journeys/sources/`. Không xuất PDF vì phải qua hộp thoại in; chữ thô dễ trích dẫn hơn. Chi phí thấp, và Sonnet chỉ đọc lại file khi cần.
- Kết quả 9 trang: 6 đọc được trọn (Vacheron 2, IWC 1, Tudor 2, Rolex 1 trang không chứa mốc cần tìm), 2 lấy được một phần (Rolex 1926–1945, IWC journal), 1 bị chống bot (TAG Heuer, không lách).
- Bài học: `get_page_text` đôi khi chỉ lấy một khối của trang (nhất là trang nạp động như Rolex, IWC). Lần sau cho agent cuộn trang hoặc đọc theo từng phần (`read_page`) và báo rõ khi chỉ lấy được một đoạn.
- Quy tắc giữ nguyên: agent không lách captcha hay chống bot; trang nào chặn thì ghi BLOCKED.
