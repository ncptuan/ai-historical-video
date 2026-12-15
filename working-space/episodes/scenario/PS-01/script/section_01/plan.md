# PS-01 — kế hoạch dựng (video plan)

> Trạng thái: **bản nháp sau review lần 1 (đã xử lý phần A, B, C), chưa duyệt (G-gate)**. Chỉ chương 01; chương 02–05 chưa lập. Agent lập: Claude (Sonnet 5.5); review: `evaluation/plan_review.md` (R11.1). Không đổi chữ kịch bản trong lượt lập plan; hai chỗ lời đổi ngày 2026-12-15 theo quyết định chủ kênh (01-16, 01-25). `en` để trống vì bước 7 (`script.en.txt`) chưa có.
> **Thời điểm đang lấy từ audio cũ.** s_016 và s_025 đã đổi lời nên phải render lại `voice-parts` và `voice.mp3`, rồi tính lại start/dur từ 01-16 trở đi, các đoạn dựng, `lands`, `clear`, `sfx` và thời điểm nét mực. Thời điểm nét mực là **ước lượng** theo vị trí từ khoá trong câu (lùi 0,5 s đệm cho sai số); cần bước căn từ (ASR/TTS alignment) để chốt.

## Chương 01 — Một nửa ngành biến mất

**Nhịp:** một ngành mất hơn một nửa việc làm, hai tập đoàn lớn nhất lỗ, nguyên nhân theo Donzé, ngân hàng ở thế khó, câu treo về cuộc họp Interlaken.
**Cảm xúc:** serious → steady → clear → curious → quiet. Bàn thưa ở hook, đầy dần tới số lỗ (01-14, chồng), dọn bớt ở phần giải thích, thưa lại cho câu hỏi người xem.

41 câu = 41 file `s_*.mp3` = 41 câu của `script.vi.txt` (tách bằng `split_sentences` của `render_voice.py`; `script-trace.md` đã căn lại 41 dòng). Tổng audio cũ 156,32 s so với `voice.mp3` 156,34 s: lệch 0,02 s. Đoạn dựng (audio cũ): 01-1…01-9 (0–36,7 s), 01-10…01-21 (37,2–83,6 s), 01-22…01-29 (84,1–114,6 s), 01-30…01-41 (115,1–156,3 s).

**Quy ước bàn (nhóm C):** mỗi câu trong JSON có `lands` (ảnh nào rơi, lúc nào; ảnh thứ hai cùng câu rơi sau 0,7 s, riêng e15 sau 1,2 s), `clear` (ảnh rời bàn, `how: fade`, lúc đầu câu), `desk` (ảnh trên bàn sau các sự kiện đó), `focus` (ảnh sắc nét; các ảnh khác trên bàn mờ, R6), `sfx` dạng `{sound, at}`. `density` suy ra từ số ảnh trên bàn: ≤2 thưa, 3–4 vừa, 5–6 đầy, ≥7 chồng. Mỗi nét mực có `gloss`: nghĩa tiếng Việt của cụm được khoanh, để người xem không đọc được tiếng Pháp/Đức/Anh vẫn hiểu; hiện ra hay không là chủ kênh quyết (Cần người xem 10).

Cột "bàn": mật độ · số ảnh trên bàn (dọn những ảnh nào) / camera. Cột ảnh: ảnh rơi @thời điểm.

| câu | thời điểm (s) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ |
|---|---|---|---|---|---|---|
| 01-1 | 0.0 | Năm một chín bảy bốn, nhóm Omega, chủ củ… | e47 @0s | black: circle "12.4 millions" @3.82s | thưa · 1 / in | ước lượng thời điểm; ghi chú |
| 01-2 | 6.7 | Tám năm sau, họ chỉ còn bán khoảng hai t… | — | black: circle "1.9 million de pièces" @8.31s | thưa · 1 / hold | ước lượng thời điểm |
| 01-3 | 9.9 | Cả ngành đồng hồ Thụy Sĩ suýt biến mất. | — | — | thưa · 1 / out | thiếu ảnh; kiểm nguồn |
| 01-4 | 12.5 | Câu chuyện người ta hay kể là một chiếc… | e35 @12.46s | black: circle "légende de la Swatch" @14.71s | thưa · 2 / in | ước lượng thời điểm; ghi chú |
| 01-5 | 16.8 | Theo một sử gia, phần lớn chuyện đó là s… | — | — | thưa · 2 / hold | ghi chú |
| 01-6 | 20.0 | Nhóm ở đây là công ty mẹ, còn Omega chỉ… | e09 @20.03s | black: circle chữ OMEGA đỏ trên cửa vào (dưới tầng ba có "…NTRES OMEGA", cột đèn che chữ A) @21.41s | thưa · 2 (dọn e35) / in | ghi chú; ước lượng thời điểm |
| 01-7 | 24.5 | Số liệu là của sử gia Pierre-Yves Donzé. | — | — | thưa · 2 / hold | ghi chú |
| 01-8 | 27.8 | Năm một chín bảy mươi, cả ngành có chừng… | e48 @27.82s | black: circle "some 90,000 workers that year" @29.28s | vừa · 3 / in | ghi chú; ước lượng thời điểm |
| 01-9 | 31.9 | Chính phủ Thụy Sĩ lúc đó cũng thừa nhận:… | e20 @31.94s; e24 @32.64s | black: circle "le nombre des emplois a diminué de plus de moitié" @34.62s | đầy · 5 / in | ảnh chưa kiểm 9:16; ước lượng thời điểm |
| 01-10 | 37.2 | Hai nhóm lớn nhất của ngành cùng lỗ nặng… | — | — | đầy · 5 / out | thiếu ảnh |
| 01-11 | 39.9 | Nhóm Omega là một. | — | — | đầy · 5 / out |  |
| 01-12 | 41.9 | Nhóm kia làm máy và linh kiện, trong đó… | e18 @41.86s | — | đầy · 6 / hold | ghi chú |
| 01-13 | 45.7 | Mình gọi nó là nhóm Longines. | — | — | đầy · 6 / hold |  |
| 01-14 | 48.0 | Theo con số chính phủ công bố, đến cuối… | e26 @48.0s | black: underline "Cette perte était supérieure à ses fonds propres qui atteignaient 134 millions" @52.1s | chồng · 7 / in | ghi chú; ước lượng thời điểm |
| 01-15 | 54.8 | Vậy cái gì đẩy ngành vào chỗ này? | — | — | thưa · 2 (dọn e47, e09, e20, e18, e48) / hold |  |
| 01-16 | 57.3 | Câu trả lời quen thuộc là đồng hồ quartz… | e43 @57.26s [nhãn: minh hoạ]; e44 @57.96s [nhãn: minh hoạ] | — | vừa · 4 / hold | nhãn minh hoạ đã nằm trong lời (thêm 2026-12-15); ghi chú; audio cũ |
| 01-17 | 61.5 | Nhưng theo Donzé, đó là một huyền thoại. | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-18 | 64.5 | Để xem quartz có phải thủ phạm không, mì… | — | — | vừa · 4 / hold |  |
| 01-19 | 68.9 | Seiko ra chiếc quartz đầu tiên vào dịp G… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-20 | 72.9 | Nhưng mãi đến năm một chín bảy chín, qua… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-21 | 80.0 | Theo ông, quartz làm khủng hoảng nặng th… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-22 | 84.1 | Giới nghiên cứu vẫn còn cãi chuyện này,… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-23 | 89.0 | Gốc, theo ông, nằm ở cách làm. | — | — | thưa · 2 (dọn e43, e44) / hold | thiếu ảnh |
| 01-24 | 91.8 | Ngành bị chia thành nhiều hãng độc lập,… | — | — | thưa · 2 / hold | thiếu ảnh |
| 01-25 | 96.3 | Đầu thập niên tám mươi, riêng đồng hồ Om… | e38 @96.31s | black: circle "près de 1'600 au début des années 1980" @98.61s | vừa · 3 / in | lời đổi "hơn" → "khoảng" (2026-12-15) cho khớp chữ "près de 1'600" trên e38. Phải render lại s_025; ước lượng thời điểm |
| 01-26 | 101.3 | Nhớ giúp mình con số một nghìn sáu trăm. | — | — | vừa · 3 / hold | ghi chú |
| 01-27 | 104.0 | Đó là số mẫu của riêng Omega, không phải… | — | — | vừa · 3 / hold |  |
| 01-28 | 108.2 | Mình sẽ quay lại với nó. | — | — | vừa · 3 / hold |  |
| 01-29 | 110.2 | Giữa lúc đó, các ngân hàng mắc kẹt, vì n… | — | — | vừa · 3 / out | thiếu ảnh |
| 01-30 | 115.1 | Đầu năm một chín tám hai, họ cho nhóm Lo… | e25 @115.08s | black: circle "jusqu'au 30 juin 1983" @117.15s | vừa · 3 (dọn e38) / in | ước lượng thời điểm |
| 01-31 | 120.2 | Theo SRF, đài truyền hình Thụy Sĩ, ngân… | e46 @120.2s | black: underline "Anfänglich war er nur als Berater für die Banken tätig" @124.48s | vừa · 4 / in | ghi chú; ước lượng thời điểm |
| 01-32 | 126.7 | Văn bản liên bang chỉ ghi rằng công ty H… | — | black: underline "Hayek Engineering SA à Zurich fut chargée d'analyser l'ASUAG" @128.26s | vừa · 4 / in | ghi chú; ước lượng thời điểm |
| 01-33 | 131.7 | Bản phân tích ấy viết gì thì chưa rõ. | — | — | vừa · 4 / hold |  |
| 01-34 | 134.3 | Chỉ cần nhớ cái tên này. | — | — | vừa · 4 / hold |  |
| 01-35 | 136.3 | Bây giờ bạn đặt mình vào chỗ ngân hàng. | — | — | thưa · 0 (dọn e24, e26, e25, e46) / hold | ý kiến thiếu "theo mình" |
| 01-36 | 138.9 | Hai tập đoàn đang lỗ. | — | — | thưa · 0 / hold | thiếu ảnh |
| 01-37 | 140.8 | Nợ của bạn nằm trong cả hai. | — | — | thưa · 0 / hold | thiếu ảnh |
| 01-38 | 143.0 | Bạn sẽ cứu, hay để chìm? | — | — | thưa · 0 / hold | ý kiến thiếu "theo mình" |
| 01-39 | 145.3 | Tháng Một năm một chín tám ba, theo SRF,… | e45 @145.35s; e15 @146.55s [nhãn: ảnh 2011, không phải cuộc họp] | black: underline "Eine Geheimsitzung im noblen Hotel Viktoria-Jungfrau" @148.37s; black: circle chữ VICTORIA trên mái toà nhà @149.19s | thưa · 2 / in | ghi chú; ước lượng thời điểm |
| 01-40 | 151.7 | Trên bàn có ba phương án, đặt tên theo b… | — | — | thưa · 2 / hold |  |
| 01-41 | 155.2 | Họ chọn cái nào? | — | — | thưa · 2 / hold |  |

### Phủ ảnh
- Câu có ảnh mới rơi xuống: **12/41** (01-1, 01-4, 01-6, 01-8, 01-9, 01-12, 01-14, 01-16, 01-25, 01-30, 01-31, 01-39); 29 câu không ảnh mới (đứng trên ảnh còn trên bàn, trừ 01-35…01-38 bàn trống chủ ý).
- Ảnh khác nhau dùng: 15 (e09, e15, e18, e20, e24, e25, e26, e35, e38, e43, e44, e45, e46, e47, e48). So với bản đầu thêm: e35, e43, e44, e45, e46, e47, e48; bỏ: e42.
- Các chuỗi ≥ 4 câu không có ảnh mới (audio cũ):
  - 01-17 → 01-24 (8 câu, ~34 s; đầu chuỗi trên bàn: e24, e26, e43, e44)
  - 01-26 → 01-29 (4 câu, ~13 s; đầu chuỗi trên bàn: e24, e26, e38)
  - 01-32 → 01-38 (7 câu, ~18 s; đầu chuỗi trên bàn: e24, e26, e25, e46)
  Phần quartz → gốc khủng hoảng (01-17…01-24) là chỗ trống ảnh chữ dài nhất: không có trang nguồn nào cho các câu Donzé về quartz; e43/e44 chỉ minh hoạ. Đây là phát hiện cho chủ kênh, không vá bằng ảnh na ná (R2).
- Nét mực: 13 (13 đen, 0 đỏ). Hai câu `opinion` (01-35, 01-38) không có ảnh nên không có nét đỏ. Ảnh đồng hồ: e43, e44 (minh hoạ, có nhãn trong lời).

### Cờ
- **01-1**: ước lượng thời điểm
- **01-1**: ghi chú: e47 là trang Donzé 2011 bản Pháp (số của SSIH, trích Fallet 2003); bản Anh trong research chưa mở được, số khớp
- **01-2**: ước lượng thời điểm
- **01-3**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-3**: kiểm nguồn: "suýt biến mất" mạnh hơn nguồn (c03 mất hơn nửa việc làm; c05 hai nhóm dùng khoảng một nửa lao động). Đóng: chạy channel-script-honesty-check, chủ kênh quyết chữ
- **01-4**: ước lượng thời điểm
- **01-4**: ghi chú: e35 là trang Donzé tiếng Pháp; lời kể "chiếc đồng hồ nhựa… cứu cả ngành" khớp câu "légende de la Swatch" trên ảnh
- **01-5**: ghi chú: "phần lớn là sai" dựa trên c24 (Swatch không giữ vai trò áp đảo; số 16% ở e37, chưa dùng); e35 chỉ mô tả huyền thoại, không tự nó nói huyền thoại sai. Ảnh e35 còn trên bàn
- **01-6**: ghi chú: e10 (TISSOT) không đặt vì câu không nói Tissot; Tissot nằm ở câu 01-1
- **01-6**: ước lượng thời điểm
- **01-7**: ghi chú: e47 còn trên bàn làm ảnh nguồn của "số liệu là của Donzé"; không có nét mực (tên tác giả không nằm trong crop, nằm ở dòng ref)
- **01-8**: ghi chú: e48 là Donzé 2017 (tiếng Anh), đỉnh 1970 của cả ngành; e32b (76 388 → 38 151) không dùng vì không có hàng 1970
- **01-8**: ước lượng thời điểm
- **01-9**: ảnh chưa kiểm 9:16: e20 (bìa) chưa kiểm cỡ đọc; e20 không khoanh chữ nên rủi ro thấp. Thứ tự rơi: e20 trước, e24 sau
- **01-9**: ước lượng thời điểm
- **01-10**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-12**: ghi chú: ảnh e18 chụp 1925; lời không nói năm. Nhãn ref ghi "1925"
- **01-14**: ghi chú: e26 trong khung còn hiện câu "endettement de 22,5 millions" (c27 tranh cãi, lời không đọc). Ảnh không được cắt (R4.5)
- **01-14**: ước lượng thời điểm
- **01-16**: nhãn minh hoạ đã nằm trong lời (thêm 2026-12-15): "hai chiếc Omega trên bàn, một quartz một cơ, chỉ để minh hoạ". Phải render lại s_016
- **01-16**: ghi chú: e43 (quartz, ảnh 2024) và e44 (cơ, ảnh 2007, 800×889: không zoom sát) là Omega, không phải Seiko; nhãn tay "minh hoạ"
- **01-16**: audio cũ: thời điểm câu này và mọi câu sau chưa đúng cho tới khi render lại
- **01-17**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-19**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-20**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-21**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-22**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-23**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-24**: thiếu ảnh: câu dữ kiện; e42 đã bỏ (quyết định 2026-12-15) vì ảnh quartz lệch ý câu
- **01-25**: lời đổi "hơn" → "khoảng" (2026-12-15) cho khớp chữ "près de 1'600" trên e38. Phải render lại s_025
- **01-25**: ước lượng thời điểm
- **01-26**: ghi chú: đây là khoảnh khắc then chốt: tick; e38 vẫn nằm trên bàn
- **01-29**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-30**: ước lượng thời điểm
- **01-31**: ghi chú: e46 chỉ chứng minh SRF ghi Hayek là cố vấn cho ngân hàng ("Berater für die Banken"); "giao việc" là c07 theo SRF, nên mark chỉ vào chữ "nhà tư vấn"
- **01-31**: ước lượng thời điểm
- **01-32**: ghi chú: e25 đã rơi ở 01-30, vẫn trên bàn
- **01-32**: ước lượng thời điểm
- **01-35**: ý kiến thiếu "theo mình": câu hỏi gửi người xem (loại 5), không có đáp án; chủ kênh quyết có thêm "theo mình" hay xác nhận ngoại lệ
- **01-36**: thiếu ảnh: bàn cố ý dọn trống cho câu hỏi người xem; chủ kênh duyệt
- **01-37**: thiếu ảnh: bàn cố ý dọn trống cho câu hỏi người xem; chủ kênh duyệt
- **01-38**: ý kiến thiếu "theo mình": như 01-35
- **01-39**: ghi chú: e15 là ảnh khách sạn 2011, không phải cuộc họp; nhãn tay "ảnh 2011, không phải cuộc họp". Tên VICTORIA trên ảnh lấy từ SRF (e45, c31), lời chỉ nói "một khách sạn"
- **01-39**: ước lượng thời điểm

### Cần người xem
Đã chốt 2026-12-15 (chủ kênh): (1) 01-25 đổi lời "hơn" → "khoảng"; (2) bỏ e42, dời e43 + e44 xuống 01-16 kèm nhãn minh hoạ trong lời; (3) gán e35 cho 01-4/01-5; thu evidence SRF (e45, e46) và Donzé (e47 cho 12,4 → 1,9 triệu, e48 cho 90.000); (4) trace căn lại 41 dòng; (5) áp nhóm C (bàn, lands, clear, sfx, gloss).

Còn chờ:
1. **Render lại audio** s_016 và s_025 (và `voice.mp3`), rồi tính lại thời điểm. Sau đó `channel-script-viewer-review` / `channel-script-honesty-check` nên đọc lại hai câu đã đổi.
2. **01-3 "suýt biến mất"** mạnh hơn nguồn (c03, c05); chạy honesty-check, chủ kênh quyết chữ.
3. **01-35 và 01-38** là `opinion` (câu hỏi người xem) nhưng không có "theo mình": giữ nguyên (ngoại lệ) hay thêm?
4. **e46 (01-31)** chỉ chứng minh "cố vấn cho ngân hàng"; "ngân hàng giao việc" vẫn là suy ra từ c07, nói "theo SRF". (Donzé 2011 trang 8, ngay dưới e47: "les banques recourent aux conseils du consultant Nicolas G. Hayek", cũng cùng ý "ngân hàng dùng Hayek làm cố vấn"; có thể thu thêm nếu cần.) Chủ kênh đồng ý để vậy không?
5. **e45, e46 là ảnh chụp trang SRF**, **e47, e48 là crop sách/bài báo của Donzé**: rủi ro `trung bình`, trang không nêu giấy phép. Cần chủ kênh duyệt rủi ro.
6. e26 hiển thị cả "22,5 millions" (c27 còn tranh cãi, lời không đọc); ảnh không được cắt nên con số vẫn hiện.
7. **Dọn bàn** (chưa ai duyệt): xoá e35 ở 01-6; xoá e47, e09, e20, e18, e48 ở 01-15; xoá e43, e44 ở 01-23; xoá e38 ở 01-30; xoá tất cả ở 01-35 (bàn trống cho câu hỏi người xem 01-35…01-38). Chủ kênh duyệt ý đồ và cách ảnh rời bàn (hiện chọn `fade`).
8. **Tick ở 01-41:** hiện có 2 tick/chương (01-26 và 01-41). R6 chỉ cho tick ở khoảnh khắc then chốt; giữ cả hai hay bỏ tick 01-41?
9. **e47 (01-1…01-8)** là trang bản Pháp của Donzé 2011; research ghi số theo bản Anh (MPRA) chưa mở được, hai bản khớp số. e47 nằm trên bàn suốt 01-1…01-14 (làm ảnh nguồn cho "số liệu là của Donzé" ở 01-7); chủ kênh có muốn dọn sớm hơn không.
10. **`gloss`** (nghĩa tiếng Việt cạnh cụm được khoanh): có hiện trên hình không, hay để phụ đề EN (bước 7) đảm nhiệm? Nếu hiện, cần nhãn tay thêm trên mỗi ảnh chữ.
11. Ảnh trace gán trước đây nhưng không dùng: e32b (76 388 → 38 151 không khớp "90.000"), e10 (01-6 không nói Tissot), e11, e42.

### Còn mở
Căn thời điểm từng từ (ASR) và tính lại mọi mốc sau khi render lại s_016, s_025; `script.en.txt` (bước 7); builder render (cần hiểu các trường mới `lands`, `clear`, `desk`, `focus`, `sfx` dạng đối tượng, `gloss`); chương 02–05.
