# Báo cáo giai đoạn 2: bước render-prep (RESULT kind=ok turns=1 cost_usd=3.7178599 secs=440)

Cả ba chương PS-06 đã chuẩn bị xong. Mình chưa render đoạn nào, chưa chạy `--all` hay `--concat`, chưa đụng cột Status và chưa commit. Mình chưa tự xem lại contact sheet của cả ba chương. Phần xem still và sửa lỗi nhìn thấy do ba fork làm, mỗi fork một chương.

**Đã làm**
- **Bước 1:** `retime.py` chạy cho cả ba chương, không câu nào đổi thời lượng. Tổng thời lượng lệch tối đa 0,01 s so với `voice.mp3`: chương 01 là 243,56 s, chương 02 là 167,94 s, chương 03 là 208,43 s. Giọng từng câu đã được căn ở giai đoạn trước, nên mình không chạy lại `apply_alignment.py`. Không câu nào đổi lời so với plan.
- **Bước 2:** đã viết và chạy `doodles.py` cho cả ba chương. Chương 01 có 10 nhóm mực (32 nét), chương 02 có 8 nhóm (33 nét), chương 03 có 9 nhóm (28 nét).
- **Bước 3:** đã đặt `box` cho 83/83 mark (30, 21 và 32 theo từng chương). Mọi ảnh `lands` đều có `refs`. Ảnh minh hoạ có `w`.
- **Bước 4:** đã xuất still cho mọi đoạn (6, 4 và 5 đoạn) và xem contact sheet. Đã sửa các lỗi nhìn thấy: vòng đè dòng dưới, gạch chân xuyên chữ, vòng lệch.
- **Sửa trong plan:**
  - Chương 02, câu 02-21: ảnh e64 hạ lần hai nên đổi thành `e64@2`.
  - Hai mark `link` ở chương 03 (03-20, 03-26) đổi thành `circle`, vì `page.html` không có nét `link`.
  - Hai mark trên ảnh dải mỏng ở chương 03 (03-25, 03-34) đổi từ `circle` thành `underline`, vì vòng che mất chữ. `plan.md` chương 03 đã sửa cùng chỗ.
  - Chương 02 còn mark `link` ở 02-15, hiện vẽ thành vòng đỏ quanh [80–90] % trên e10, không có mũi tên tới e16.
- **Ghi chép:** đã thêm vào `decision-log.md` và `gaps.md`.

**Nét mực còn ước lượng bằng mắt**
- Cả 83 `box` đều là ước lượng theo ảnh, đã chỉnh theo still. Mình chưa duyệt lại hết sau lần chỉnh cuối.
- Chương 01: chưa xem lại kỹ e09, e19, e45, e46, e67, e68, e69. Ở 01-29 (e46) vòng vẫn lấn sang chữ "Form" (còn lỗi).
- Chương 02: chưa chắc nhất e18 «genehmigt» và ba số trên e20. Lần chỉnh e17 và e20 cuối chưa xem lại lúc vẽ xong.
- Chương 03: chưa xem kỹ ở mọi thời điểm vòng trên e02 (03-20), e06 và e16. Hai chỗ gạch chân nhiều hộp là e20 (03-28, 3 hộp) và e71 (03-33, 3 hộp).

**Ảnh có chữ nhỏ trên điện thoại** (giới hạn của ảnh nguồn, không phóng to)
- Chương 01: e09, e19, e68, e69 (trang PDF COMCO); e23, e26, e45, e46 khi camera zoom ra. Ở 01-38..40, e26@2 và e33@2 nằm cạnh mực nên chữ nhỏ.
- Chương 02: e16 (bảng thị phần: camera zoom vào cột 2019, hai vòng ETA và Sellita dính nhau), e10, e36, e31, e55, và e44@2 ở 02-27..29.
- Chương 03: e22, e15, e11 nhỏ nhất, rồi e06, e07, e70, e75, e12, e71, e47, e14, e48.

**Còn thiếu**
- `gloss` chưa được vẽ ở cả ba chương, chủ kênh quyết định có hiện hay không.
- Chương 01, câu 01-20 (thoả thuận riêng 2013): chưa có ảnh, chỉ có chữ viết tay. Khoảng trống này đã có sẵn trong `gaps.md`.
- Chương 02: thiếu mũi tên e10 → e16 ở 02-15, thiếu ảnh gốc cho câu chuyển 02-10. e63 và e64 chỉ là ảnh minh hoạ, không đọc được chữ trong ảnh.
- Chương 03: 03-1, 03-27, 03-30 chỉ có mực, chưa có ảnh nền.
- Nhãn "chụp 2021"/"chụp 2020" và "minh hoạ" do `page.html` dán lên góc ảnh minh hoạ ở chương 03. Mình chưa kiểm xem có trái R6.1.9 không.
- Chưa kiểm khung cuối từng chương (nét mực cuối đã vẽ xong chưa). Việc này chỉ làm được sau khi render. Ở chương 02, khung cuối đoạn 4 có đủ hai dòng mực, nhưng đó là still chứ chưa phải frame của video đã render.
