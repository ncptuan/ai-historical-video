# Báo cáo giai đoạn 2: bước plan (RESULT kind=ok turns=44 cost_usd=0.8869032000000001 secs=211)

Tôi đã cập nhật kế hoạch dựng cho cả ba chương theo review của chủ kênh. Tôi chưa chạy `check_plan.py` sau lần sửa cuối. Lần chạy gần nhất thì còn 3 loại lỗi, cả ba có từ trước lần sửa này. Một là trace lệch số câu (29/43, 30/31, 34/37). Hai là nét mực thiếu mark ghép đôi. Ba là lệnh dọn nhóm nét mực chưa nằm trên bàn.

Chương 1 mở đầu vẫn là hình vẽ chứ chưa có ảnh thật, vì chưa có ảnh nào đúng vật cho câu đó. Chủ kênh cần nghe lại voice mới và xem video đã dựng lại để kiểm tra các sửa này.

**Đã sửa**
- **Giờ theo giọng mới (voice vừa thu lại):** giờ câu, thời lượng các đoạn dựng và giờ từ khoá đã tính lại.
  - Tổng thời lượng: chương 1 là 244.24 giây (trước 243.56), chương 2 là 171.53 (trước 167.95), chương 3 là 209.41 (trước 208.42). Cả ba khớp `voice.mp3`.
  - Đoạn dựng vẫn nằm trong 30–60 giây.
  - Tôi chạy `retime.py`, `apply_alignment.py` và `doodles.py`.
- **Ch1, 01-1 (giây 0–4):** trước đây giấy trắng đến giây 4.5. Giờ giây 0.2 vẽ nhà máy, giây ~1.4 vẽ bánh răng, rồi chữ đỏ «ngừng bán = ?» và dấu hỏi đỏ.
- **Ch2, 02-12 và 02-13 (1:06–1:12, bảng e16):** khoanh tròn đổi thành `highlight`, `box` giữ nguyên.
  - Cùng lỗi ở các chỗ khác nên tôi đổi luôn mọi `circle` trên ảnh dày chữ ở cả ba chương. Còn đúng một `circle` là e30, vì đó là chữ ETA trên mặt tiền, đứng riêng.
  - 02-15 đổi từ `link` sang `highlight`, vì trang dựng không vẽ nét `link`.
- **Vẽ thêm:** thêm khoá `draw` vào `chapters.json` và mục «Sửa theo ý kiến chủ kênh» vào từng `plan.md`. Danh sách theo câu có trong plan.
  - Ch1: 8 câu (01-1, 01-20, 01-30, 01-34, 01-35, 01-40, 01-42, 01-43).
  - Ch2: 7 câu (02-1, 02-3, 02-16, 02-21, 02-23, 02-27, 02-31).
  - Ch3: 9 câu (03-1, 03-11, 03-12, 03-16, 03-21, 03-27, 03-30, 03-36, 03-37).
  - Hình dùng: nhà máy, bánh răng, cái cân, người, đồng hồ, kính lúp, tờ giấy.
  - Tôi chỉ đặt hình ở câu có giấy trống hoặc đã có nhóm mực, nên không cần đổi camera.
- **`doodles.py`:** chỉ đổi ba từ khoá mà nhận dạng giọng đọc ghi khác sau khi thu lại (Niverock, Solita, lý). Nếu không đổi, chữ sẽ hiện sai chỗ ở giây 0.5.
- **Ghi lại:** `decision-log.md` có mục mới đánh dấu các quyết định cũ bị thay thế, và `LOG.md` có thêm một dòng.

**Chưa làm**
- **Hình mới chưa được vẽ:** chúng mới nằm ở khoá `draw` trong plan; bước dựng phải viết vào `doodles.py` (nhóm cũ được giữ nguyên).
- **Ý kiến về giọng đọc:** chữ «cắt» bị đọc thành «cất», và câu 03-8 «COMCO chưa phán quyết cuối cùng» đọc như đùa. Hai việc này thuộc bước voice, không phải bước plan, nên tôi chưa sửa.
- **Chưa có ảnh thật cho mở đầu chương 1:** chỉ có hình vẽ.
- **Những điểm cũ vẫn mở:** các mục A1–A5 trong «Cần người xem» của `plan.md` (trace lệch số câu, 02-19, 01-37 và các mục khác).
- **Cần agent khác review (R11.1):** kế hoạch vẫn chưa được chủ kênh duyệt.

Không có khoảng trống mới nên `gaps.md` không đổi.
