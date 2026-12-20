# Báo cáo của Claude: bước apply-review (RESULT kind=ok turns=16 cost_usd=0.40668470000000007 secs=91)

Mình đã áp xong review và script-check của cả 3 chương PS-06. Mình chưa chạy `check_*.py`, vì hệ thống sẽ chạy sau. Bản sửa không còn dấu `"` trong lời đọc.

**Số chữ mới (gồm tag):** chương 1 còn 580 (trước 618), chương 2 là 535 (trước 530), chương 3 còn 630 (trước 636). Tổng 1745.

**Sửa đúng như review viết**
- Chương 1:
  - Câu Nivarox "định ngừng bán hẳn trong hai ba năm…" (lỗi 2).
  - Câu "COMCO nói ba chuyện…" (lỗi 3).
  - "Theo một tờ báo Thụy Sĩ…" (lỗi 4).
- Chương 2:
  - Tách câu lộ trình 75/65/55 thành hai câu (lỗi 2).
  - Bỏ ý về bộ phận điều chỉnh trong dòng "lộ trình không cứng" (lỗi 3).
  - "Swatch xin sửa thoả thuận".
  - "ít hơn năm nay bảy trăm nghìn bộ máy" (script-check 8.1).
  - "khoảng năm đến sáu phần mười" cho Sellita (script-check 5.3).
- Chương 3:
  - Tách câu mở đầu và bỏ ngày cụ thể.
  - "không quá hai trăm năm mươi người".
  - Câu COMCO sợ nguồn mới bị đe doạ.
  - "Đứng đầu thì không sai…".
  - "Gộp các quyết định của COMCO lại…", bỏ "câu của COMCO, không phải của mình".

**Sửa có đổi chữ so với review (lý do ghi trong `decision-log.md`)**
- **Chương 1, các con số (lỗi 1):** mình bỏ 15% và 30% nhưng giữ khoảng 85–95%, không đổi thành "khoảng chín mươi" như review gợi ý. Con số 90 không có trong nguồn.
- **Chương 1, thứ tự (script-check 7.1–7.2):** mình chuyển hai câu phản ứng của các hãng độc lập lên trước "Cuối năm đó". Có thêm mốc "tháng bảy" và "quyết định tháng sáu". Cách này giữ đúng thứ tự thời gian.
- **Chương 2, thị phần (lỗi 1):** mình thêm mốc 2010 và 2019, nhưng giữ Sellita "một đến hai phần mười" thay cho "chừng một phần mười" của review, vì nguồn ghi 10–20%.
- **Chương 3, Sellita và ETA (script-check 8.3):** honesty thắng review. Mình bỏ ví von "Sellita dẫn đầu / ETA vẫn đứng đầu" và kể đủ hai phía.
  - Swatch nói ETA không còn thống lĩnh.
  - Swatch nói COMCO tính sản lượng tự dùng của ETA chọn lọc, còn COMCO đáp là tính như nhau cho mọi bên.
  - Câu kết "hai con số không loại trừ nhau" gắn "theo mình".
- **Chương 3, Nivarox (lỗi 2 của review):** mình bỏ "vì lý do tương xứng" và dùng "đóng hồ sơ thẩm tra sơ bộ" thay cho "đóng hồ sơ". Chữ "sơ bộ" giữ lại để không nói quá. Mình cũng cắt "Sau đó mình chưa thấy quyết định nào mới" (script-check 12.4). Research chưa ghi bước tìm nào làm gốc cho câu này.

**Không áp**
- Chương 1: mình giữ nguyên "Sellita tính sản lượng năm sau sẽ tụt một phần tư" (review chỉ bảo bỏ số 30).
- Chương 2: câu "Swatch thì không vui" đã thay bằng câu có nguồn, nên không còn mục nào bị bỏ.
- Chương 3, câu 12.4: nếu chủ kênh muốn giữ lời "mình chưa thấy", cần thêm vào research ngày và cách đã tìm (ví dụ trang chỉ mục của COMCO) rồi mới đưa lại vào kịch bản.

**Pronounce.json:** đã thêm 13 mục. Mời nghe thử và sửa nếu sai:
- COMCO → Cô-cô
- Nivarox → Ni-va-rốc
- Sellita → Xe-li-ta
- Nick → Ních
- Louis → Lu-i
- Erard → Ê-ra
- Frédérique → Phrê-đê-rích
- Constant → Công-xtăng
- Tudor → Tiu-đo
- swissinfo → Xuýt-xin-phô
- Heinemann → Hai-nơ-man
- Andreas → An-đrê-át
- Group → Gờ-rúp

JSON đã nạp lại hợp lệ (65 mục). Mình không đổi hay xoá mục cũ nào (Swatch, ETA, Hayek giữ nguyên).

**Khoảng trống research**
- Chương 3: chưa có bước tìm diễn biến Nivarox sau 6/12/2022.
- Chương 1: "Theo một tờ báo Thụy Sĩ" là swissinfo; số 80% vẫn chỉ có nguồn báo.
- Chương 2: các khoảng thị phần của COMCO vẫn chỉ là khoảng, vì số đơn là bí mật kinh doanh.

**Cần nguyên liệu:** không có mục nào trong cả 3 review, nên không có mục để chuyển cho `channel-script-planning`. Các mục "Cần ảnh" (ảnh Heinemann, Nivarox, nhà máy Sellita, đồng hồ Tudor) là việc của `channel-evidence-review`, mình không đụng.

**Việc tiếp theo:**
- Các sửa vừa áp là những mục mà vòng review sau sẽ kiểm là đã đóng.
- Kịch bản đã đổi đáng kể, nên `script-check.md` của cả 3 chương nay đã cũ. Cần một agent khác chạy lại trước G1.
- Mình không dựng audio, không dịch, không đụng `chapters.json`.

Quyết định đã ghi vào `decision-log.md`.
