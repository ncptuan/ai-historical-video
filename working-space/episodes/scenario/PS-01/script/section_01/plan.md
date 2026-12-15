# PS-01 — kế hoạch dựng (video plan)

> Trạng thái: **bản nháp sau review lần 1 (đã xử lý phần A, B, C), chưa duyệt (G-gate)**. Chỉ chương 01; chương 02–05 chưa lập. Agent lập: Claude (Sonnet 5.5); review: `evaluation/plan_review.md` (R11.1). Không đổi chữ kịch bản trong lượt lập plan; hai chỗ lời đổi ngày 2026-12-15 theo quyết định chủ kênh (01-16, 01-25). Video không có phụ đề (chủ kênh chốt 2026-12-15, R8.2); trường `en` không dùng.
> **Thời điểm đã tính lại 2026-12-15 theo audio mới** (`voice-parts` và `voice.mp3` đã render lại: s_016, s_025 và các câu lệch khác). Start/dur câu, đoạn dựng, `lands`, `clear`, `sfx` đã tính lại từ độ dài thật của từng `s_*.mp3`. Thời điểm nét mực đã **căn từ bằng mlx-whisper** (`tools/align/`, nét bắt đầu 0,3 s trước từ khoá); chữ whisper nghe khác (số, tên riêng) thì lấy theo từ cùng vị trí (`aligned-approx` trong JSON). **Lời trong plan đã đồng bộ với `script.vi.txt`** (kịch bản được sửa sau khi lập plan ở 9 câu: 01-3, 01-5, 01-10, 01-16, 01-29, 01-31, 01-32, 01-36, 01-40); nét mực 01-31 đổi từ khoá "nhà tư vấn" → "cố vấn".

## Chương 01 — Một nửa ngành biến mất

**Nhịp:** một ngành mất hơn một nửa việc làm, hai tập đoàn lớn nhất lỗ, nguyên nhân theo Donzé, ngân hàng ở thế khó, câu treo về cuộc họp Interlaken.
**Cảm xúc:** serious → steady → clear → curious → quiet. Bàn thưa ở hook, đầy dần tới số lỗ (01-14, chồng), dọn bớt ở phần giải thích, thưa lại cho câu hỏi người xem.

41 câu = 41 file `s_*.mp3` = 41 câu của `script.vi.txt` (tách bằng `split_sentences` của `render_voice.py`; `script-trace.md` đã căn lại 41 dòng). Tổng audio mới 159,39 s (câu + khoảng nghỉ 0,522 s) so với `voice.mp3` 159,41 s: lệch 0,02 s. Đoạn dựng: 01-1…01-9 (0–37,5 s), 01-10…01-21 (38,1–88,1 s), 01-22…01-29 (88,6–118,6 s), 01-30…01-41 (119,1–159,4 s).

**Quy ước bàn (nhóm C):** mỗi câu trong JSON có `lands` (ảnh nào rơi, lúc nào; ảnh thứ hai cùng câu rơi sau 0,7 s, riêng e15 sau 1,2 s), `clear` (ảnh rời bàn, `how: fade`, lúc đầu câu), `desk` (ảnh trên bàn sau các sự kiện đó), `focus` (ảnh sắc nét; các ảnh khác trên bàn mờ, R6), `sfx` dạng `{sound, at}`. `density` suy ra từ số ảnh trên bàn: ≤2 thưa, 3–4 vừa, 5–6 đầy, ≥7 chồng. Mỗi nét mực có `gloss`: nghĩa tiếng Việt của cụm được khoanh, để người xem không đọc được tiếng Pháp/Đức/Anh vẫn hiểu; hiện ra hay không là chủ kênh quyết (Cần người xem 10).

Cột "bàn": mật độ · số ảnh trên bàn (dọn những ảnh nào) / camera. Cột ảnh: ảnh rơi @thời điểm.

| câu | thời điểm (s) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ |
|---|---|---|---|---|---|---|
| 01-1 | 0.0 | Năm một chín bảy bốn, nhóm Omega, chủ c… | e47 @0s | black: circle "12.4 millions" @4.56s | thưa · 1 / in | căn từ ASR; ghi chú |
| 01-2 | 6.7 | Tám năm sau, họ chỉ còn bán khoảng hai… | — | black: circle "1.9 million de pièces" @8.53s | thưa · 1 / hold | căn từ ASR |
| 01-3 | 9.9 | Theo mình, cả ngành đồng hồ Thụy Sĩ suý… | — | — | thưa · 1 / out | thiếu ảnh; kiểm nguồn |
| 01-4 | 13.1 | Câu chuyện người ta hay kể là một chiếc… | e35 @13.12s | black: circle "légende de la Swatch" @15.48s | thưa · 2 / in | căn từ ASR; ghi chú |
| 01-5 | 17.5 | Theo một sử gia, vai trò của nó bị thổi… | — | — | thưa · 2 / hold | ghi chú |
| 01-6 | 20.9 | Nhóm ở đây là công ty mẹ, còn Omega chỉ… | e09 @20.85s | black: circle chữ OMEGA đỏ trên cửa vào (dưới tầng ba có "…NTRES OMEGA", cột đèn che chữ A) @22.53s | thưa · 2 (dọn e35) / in | ghi chú; căn từ ASR |
| 01-7 | 25.3 | Số liệu là của sử gia Pierre-Yves Donzé. | — | — | thưa · 2 / hold | ghi chú |
| 01-8 | 28.6 | Năm một chín bảy mươi, cả ngành có chừn… | e48 @28.64s | black: circle "some 90,000 workers that year" @30.42s | vừa · 3 / in | ghi chú; căn từ ASR |
| 01-9 | 32.8 | Chính phủ Thụy Sĩ lúc đó cũng thừa nhận… | e20 @32.76s; e24 @33.46s | black: circle "le nombre des emplois a diminué de plus de moitié" @35.6s | đầy · 5 / in | ảnh chưa kiểm 9:16; căn từ ASR |
| 01-10 | 38.1 | Hai nhóm lớn nhất của ngành cùng sụt nặ… | — | — | đầy · 5 / out | thiếu ảnh |
| 01-11 | 40.7 | Nhóm Omega là một. | — | — | đầy · 5 / out |  |
| 01-12 | 42.7 | Nhóm kia làm máy và linh kiện, trong đó… | e18 @42.67s | — | đầy · 6 / hold | ghi chú |
| 01-13 | 46.5 | Mình gọi nó là nhóm Longines. | — | — | đầy · 6 / hold |  |
| 01-14 | 48.8 | Theo con số chính phủ công bố, đến cuối… | e26 @48.82s | black: underline "Cette perte était supérieure à ses fonds propres qui atteignaient 134 millions" @53.2s | chồng · 7 / in | ghi chú; căn từ ASR |
| 01-15 | 55.6 | Vậy cái gì đẩy ngành vào chỗ này? | — | — | thưa · 2 (dọn e47, e09, e20, e18, e48) / hold |  |
| 01-16 | 58.1 | Câu trả lời quen thuộc là đồng hồ quart… | — | — | thưa · bàn trống / hold | chủ kênh bỏ e43, e44 và cụm "ảnh minh hoạ" khỏi đoạn quartz (2026-12-15) |
| 01-17 | 66.0 | Nhưng theo Donzé, đó chỉ là một lầm tưởng phổ biến. | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-18 | 69.1 | Để xem quartz có phải thủ phạm không, m… | — | — | vừa · 4 / hold |  |
| 01-19 | 73.5 | Seiko ra chiếc quartz đầu tiên vào dịp… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-20 | 77.5 | Nhưng mãi đến năm một chín bảy chín, qu… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-21 | 84.5 | Theo ông, quartz làm khủng hoảng nặng t… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-22 | 88.6 | Giới nghiên cứu vẫn còn cãi chuyện này,… | — | — | vừa · 4 / hold | thiếu ảnh |
| 01-23 | 93.5 | Gốc, theo ông, nằm ở cách làm. | — | — | thưa · 2 / hold | thiếu ảnh |
| 01-24 | 96.3 | Ngành bị chia thành nhiều hãng độc lập,… | — | — | thưa · 2 / hold | thiếu ảnh |
| 01-25 | 100.9 | Đầu thập niên tám mươi, riêng đồng hồ O… | e38 @100.87s | black: circle "près de 1'600 au début des années 1980" @103.59s | vừa · 3 / in | lời đổi "hơn" → "khoảng" (2026-12-15) cho khớp chữ "près de 1'600" trên e38. Đã render lại; căn từ ASR |
| 01-26 | 105.9 | Nhớ giúp mình con số một nghìn sáu trăm. | — | — | vừa · 3 / hold | ghi chú |
| 01-27 | 108.6 | Đó là số mẫu của riêng Omega, không phả… | — | — | vừa · 3 / hold |  |
| 01-28 | 112.8 | Mấy chiếc trên bàn là vài mẫu Omega cùng thời, còn con số này mình sẽ quay lại. | e49, e50, e51, e52, e53 @112.78–113.98s (ước lượng) [nhãn: minh hoạ] | — | đặc · 5 ảnh / out ở 01-29 | lời đổi 2026-12-15; layout 3+2 đã xem still, cần xem lại sau khi thu âm |
| 01-29 | 114.8 | Giữa lúc đó, các ngân hàng đã bơm tiền… | — | — | vừa · 3 / out | thiếu ảnh |
| 01-30 | 119.1 | Đầu năm một chín tám hai, họ cho nhóm L… | e25 @119.14s | black: circle "jusqu'au 30 juin 1983" @121.38s | vừa · 3 (dọn e38) / in | căn từ ASR |
| 01-31 | 124.3 | Theo SRF, đài truyền hình Thụy Sĩ, Nico… | e46 @124.26s | black: underline "Anfänglich war er nur als Berater für die Banken tätig" @127.96s | vừa · 4 / in | ghi chú; căn từ ASR |
| 01-32 | 130.2 | Văn bản liên bang chỉ ghi rằng công ty… | — | black: underline "Hayek Engineering SA à Zurich fut chargée d'analyser l'ASUAG" @131.68s | vừa · 4 / in | ghi chú; căn từ ASR |
| 01-33 | 136.1 | Bản phân tích ấy viết gì thì chưa rõ. | — | — | vừa · 4 / hold |  |
| 01-34 | 138.8 | Chỉ cần nhớ cái tên này. | — | — | vừa · 4 / hold |  |
| 01-35 | 140.8 | Bây giờ bạn đặt mình vào chỗ ngân hàng. | — | — | thưa · 0 (dọn e24, e26, e25, e46) / hold | ý kiến thiếu "theo mình" |
| 01-36 | 143.4 | Hai tập đoàn đang sụt nặng. | — | — | thưa · 0 / hold | thiếu ảnh |
| 01-37 | 145.3 | Nợ của bạn nằm trong cả hai. | — | — | thưa · 0 / hold | thiếu ảnh |
| 01-38 | 147.7 | Bạn sẽ cứu, hay để chìm? | — | — | thưa · 0 / hold | ý kiến thiếu "theo mình" |
| 01-39 | 150.0 | Tháng Một năm một chín tám ba, theo SRF… | e45 @149.96s; e15 @151.16s [nhãn: ảnh 2011, không phải cuộc họp] | black: underline "Eine Geheimsitzung im noblen Hotel Viktoria-Jungfrau" @153.1s; black: circle chữ VICTORIA trên mái toà nhà @153.92s | thưa · 2 / in | ghi chú; căn từ ASR |
| 01-40 | 156.3 | Trên bàn có ba phương án. | — | — | thưa · 2 / hold |  |
| 01-41 | 158.3 | Họ chọn cái nào? | — | — | thưa · 2 / hold |  |

### Phủ ảnh
- Câu có ảnh mới rơi xuống: **12/41** (01-1, 01-4, 01-6, 01-8, 01-9, 01-12, 01-14, 01-16, 01-25, 01-30, 01-31, 01-39); 29 câu không ảnh mới (đứng trên ảnh còn trên bàn, trừ 01-35…01-38 bàn trống chủ ý).
- Ảnh khác nhau dùng: 15 (e09, e15, e18, e20, e24, e25, e26, e35, e38, e43, e44, e45, e46, e47, e48). So với bản đầu thêm: e35, e43, e44, e45, e46, e47, e48; bỏ: e42.
- Các chuỗi ≥ 4 câu không có ảnh mới (audio mới):
  - 01-17 → 01-24 (8 câu, ~34 s; đầu chuỗi trên bàn: e24, e26)
  - 01-26 → 01-29 (4 câu, ~13 s; đầu chuỗi trên bàn: e24, e26, e38)
  - 01-32 → 01-38 (7 câu, ~19 s; đầu chuỗi trên bàn: e24, e26, e25, e46)
  Phần quartz → gốc khủng hoảng (01-17…01-24) là chỗ trống ảnh chữ dài nhất: không có trang nguồn nào cho các câu Donzé về quartz; bàn để trống chủ ý (2026-12-15). Đây là phát hiện cho chủ kênh, không vá bằng ảnh na ná (R2).
- Nét mực: 13 (13 đen, 0 đỏ). Hai câu `opinion` (01-35, 01-38) không có ảnh nên không có nét đỏ. Ảnh đồng hồ: e49–e53 ở 01-28 (minh hoạ; lời nói "mẫu Omega cùng thời").

### Nét vẽ độc lập trên giấy (thêm 2026-12-15, theo `evaluation/video-review.md`)
Trước đây mực chỉ khoanh/gạch **trên ảnh**; những câu không có ảnh thì giấy trắng. Giờ mỗi chỗ trống có một mảng giấy riêng (`ink` trong `chapters.json`) để vẽ lời dẫn (mực đen) và ý/nhắc của mình (mực đỏ). Seg_01 giữ nguyên như bản chủ kênh đã duyệt (không có nét mới). Sinh bằng `doodles.py` + `tools/render/ink.py` (chạy lại được; chạy **sau** retime/apply_alignment vì hai script đó không biết `ink`). Camera `ink` khung theo mảng này.

| câu | nét vẽ | màu |
|---|---|---|
| 01-16…17 | nhãn "quartz" / "cơ" dưới hai ảnh Omega (thu nhỏ, đứng cạnh nhau); "câu trả lời quen thuộc: quartz, chạy pin · của Nhật"; gạch ngang "quartz"; "Donzé: “lầm tưởng”" | đen |
| 01-18…20 | thang thời gian 1960 → mốc 1969 (hình đồng hồ phác "Seiko · quartz đầu tiên") → mốc 1979; hai đường quartz đi lên / cơ đi xuống cắt nhau ở 1979 (khoanh tròn, ghi "hình phác, không theo số liệu"); "Thụy Sĩ đã khủng hoảng sâu" | đen |
| 01-21…23 | vòng "khủng hoảng"; mũi tên quartz → "nặng thêm"; "≠ gốc"; "gốc ← cách làm" | đen |
| 01-22 | "còn tranh cãi · đây là lập luận của một sử gia" | đỏ (ý mình) |
| 01-24 | bốn hãng A–D, mỗi hãng một mũi tên phủ cả "rẻ · vừa · sang" = "mọi phân khúc" | đen |
| 01-26…28 | **1.600** (gạch sóng) ; "= số mẫu của riêng Omega" ; "≠ số chiếc bán ra" ; "sẽ quay lại" kèm mũi tên cong về 1.600 | đỏ + đen |
| 01-29 | ngân hàng → "bơm tiền" → nhóm Omega, nhóm Longines; "muốn rút" (mũi tên cong quay về) | đen |
| 01-33…34 | khung "Hayek Engineering", "bản phân tích = ?"; "nhớ cái tên này" (gạch đỏ) | đen + đỏ |
| 01-35…38 | "bạn → ngân hàng"; hai nhóm sụt; nợ chảy vào cả hai; **cứu / hay / chìm** | đỏ + đen |
| 01-40…41 | ba vòng 1·2·3 "ba phương án"; "chọn cái nào?" | đen + đỏ |

Sửa ảnh: e43 (quartz, ảnh dọc) và e44 (cơ) trước chồng dọc, mỗi ảnh cao ~1000 px nên e43 che e44. Nay `lands` có `w`, `dx`, `same_row`: e43 rộng 288, e44 rộng 432, đứng **cạnh nhau**, cùng mép trên. Hai ảnh rời bàn ở 01-18 (trước ở 01-23) để nhường chỗ thang thời gian.

**Chưa có:** ảnh thật chiếc Seiko quartz đầu tiên (1969) và ảnh sử gia Donzé — không có trong `evidences/PS-01` (e42 đã bỏ). Tạm thay bằng hình đồng hồ phác bằng mực, ghi "(hình phác)". Cần một lượt evidence (nguồn + giấy phép) rồi thả ảnh xuống đúng mốc 1969 (01-19, thêm `lands` + `ink` bớt).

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
- **01-16**: chủ kênh (2026-12-15) bỏ e43, e44 và cụm "ảnh minh hoạ" khỏi lời; bàn trống ở đoạn quartz nên không còn lệch R12.7. Phải thu lại s_016 (lời ngắn hơn)
- **01-28**: lời đổi 2026-12-15 để nói rõ năm ảnh e49–e53 là "mẫu Omega cùng thời" (R12.7). Phải thu lại s_028; `lands` đang ước lượng theo audio cũ
- **01-16**: ghi chú: e43 (quartz, ảnh 2024) và e44 (cơ, ảnh 2007, 800×889: không zoom sát) là Omega, không phải Seiko; nhãn tay "minh hoạ"
- **01-17**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-19**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-20**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-21**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-22**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-23**: thiếu ảnh: câu dữ kiện, trace không có ảnh
- **01-24**: thiếu ảnh: câu dữ kiện; e42 đã bỏ (quyết định 2026-12-15) vì ảnh quartz lệch ý câu
- **01-25**: lời đổi "hơn" → "khoảng" (2026-12-15) cho khớp chữ "près de 1'600" trên e38. Đã render lại s_025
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
10. **`gloss`** (nghĩa tiếng Việt cạnh cụm được khoanh): có hiện trên hình không, hay không hiện (video không có phụ đề)? Nếu hiện, cần nhãn tay thêm trên mỗi ảnh chữ.
11. Ảnh trace gán trước đây nhưng không dùng: e32b (76 388 → 38 151 không khớp "90.000"), e10 (01-6 không nói Tissot), e11, e42.

### Còn mở
Căn thời điểm từng từ (ASR) và tính lại mọi mốc sau khi render lại s_016, s_025; builder render (cần hiểu các trường mới `lands`, `clear`, `desk`, `focus`, `sfx` dạng đối tượng, `gloss`); chương 02–05.
