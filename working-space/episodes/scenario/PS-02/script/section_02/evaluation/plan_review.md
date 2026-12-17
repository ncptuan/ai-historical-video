# Review kế hoạch dựng — PS-02 chương 02

Reviewer: agent thứ hai (R11.1), 2026-12-17. Vòng 1.

## Kết luận

Plan dùng được; sau khi chủ kênh trả lời 4 mục A, `check_plan.py` thoát 0, nhưng **chưa duyệt được** vì còn audio stale (câu 10, 20) và thiếu ảnh ở câu 9, 24. Giọng và kịch bản không lệch: `chapters.json` khớp 37 câu của `script.vi.txt`, 37 file `s_001..s_037` khớp, tổng 160,80 s so với `voice.mp3` 160,82 s, không audio nào stale. Cái duy nhất `check_plan.py` báo ngay từ đầu là `script-trace.md` còn 38 hàng cho 37 câu (trace cũ hơn script, A4).

Ba chỗ lớn:

1. **Ảnh e06 (câu 5) nói ngược câu.** Lời: "một người khác, không phải Walter Lange". Ảnh: cả hai người ngồi cạnh nhau, không chú thích ai là ai (A1).
2. **Ảnh e22 (câu 10) nói khác năm trên giấy.** Câu 8 vẽ "1989" lên giấy; câu 10 hiện trang phỏng vấn mà dòng cuối của chính crop ghi "ein gutes halbes Jahr vor der [Wiedervereinigung]" (khoảng nửa năm trước thống nhất, tức xuân 1990), và người đòi là "Kombinatsleiter" (lãnh đạo combine), không phải ban lãnh đạo GUB (A2).
3. **Thời điểm nét mực toàn là ước lượng**, nhưng audio đã đủ nên căn từ được. Mình đã chạy căn từ (mlx-whisper) cho 15 nét trên ảnh (mục B1).

Mình đã sửa mục B, thu thêm 2 ảnh (e35, e36) cho 2 câu đang "thiếu ảnh" (mục B2). Cả 4 mục A đã được chủ kênh trả lời theo khuyến nghị (mục "Đã quyết" bên dưới); 2 mục mình mặc định giữ (A5, A6).

## A. Chủ kênh quyết

**Đã quyết (2026-12-17), chủ kênh chọn đúng khuyến nghị cả bốn:** A1 (a) khoanh người trái + nhãn; A2 (b) đổi câu 10; A3 (b) đổi câu 20; A4 (a) căn lại trace. Chi tiết việc đã làm ở bảng cuối. Lời mình viết cho câu 10 và 20 (chủ kênh chỉ chọn hướng, ví dụ trong A2 là gợi ý) là: câu 10 *"Còn theo Blümlein, hơn nửa năm trước khi nước Đức thống nhất, lãnh đạo liên hợp xí nghiệp nhà nước muốn nhóm của ông nhận luôn cả bộ máy, gần hai nghìn người."* (dùng "hơn nửa năm" sát "ein gutes halbes Jahr" hơn "vài tháng", và "liên hợp xí nghiệp" thay "combine" để TTS đọc được); câu 20 *"Blümlein nói động lực ban đầu của ông và của Lange là cảm xúc khá yêu nước."* Chủ kênh sửa chữ nếu thấy chưa vừa; sửa xong chỉ cần giữ `audio.stale`.

**A1. Câu 5, ảnh e06: ảnh có cả Lange, lời nói "không phải Lange".** (`chapters.json` 02-5, plan.md dòng 02-5)
Ảnh (đã mở): hai người đàn ông ngồi trên ghế dài trước tượng đài F. Adolph Lange. Không có chữ nào cho biết ai là ai. Chỉ nét trên giấy "Blümlein ≠ Walter Lange" nằm dưới ảnh, không chỉ vào người nào. Người xem chỉ nghe tên Blümlein ngay lúc ảnh rơi, nhìn thấy hai người, và không biết "một người khác" là người nào trong hai. Ảnh còn chứng minh ít hơn lời: nó không chứng minh bất cứ điều gì trong câu, chỉ là mặt người. Nguồn xác định trái/phải: chú thích của hãng và của trang phỏng vấn đều ghi "Günter Blümlein (trái) und Walter Lange (1991)", đó là chú thích, không phải chữ nhìn thấy trên ảnh (đã ghi trong `evidence.md`). Rủi ro bản quyền cao đã được chủ kênh chấp nhận.
- (a) **Giữ e06, khoanh người bên trái và viết tay nhãn "Blümlein" (nét đen, vùng ảnh, không phải chữ), thêm nhãn "Lange" cho người bên phải.** Mark `circle` trên vùng, `keyword` "Günter" đầu câu. Hạn chế: người xem phải tin chú thích hãng; builder cần hỗ trợ mark theo vùng (C1).
- (b) Bỏ e06; bàn giữ e22 từ câu 1 đến câu 6 (hook dài hơn: 25,6 s một ảnh duy nhất).
- (c) Giữ như hiện tại (không khuyến nghị: ảnh vẫn cho người xem thấy cả hai người mà không biết ai là ai).
**Khuyến nghị (a).**

**A2. Câu 8–10: năm 1989 trên giấy, nhưng ảnh e22 và nguồn của nó nói "nửa năm trước thống nhất" và "Kombinatsleiter".**
Đã mở e22 và cả trang phỏng vấn: Blümlein kể (1) mùa thu 1989 họ gửi ý tưởng cho người đứng đầu Großkombinat (khoảng 40.000 nhân viên, GUB chỉ là một phần); (2) tháng 2.1990 họ mới đến thăm Glashütte; (3) "Davon wollten die Kombinatsleiter jedoch nichts wissen: Wir sollten, wenn schon, den gesamten Apparat in Glashütte … übernehmen. Bedenken Sie: Das war ein gutes halbes Jahr vor der Wiedervereinigung". Tức lời đề nghị "nhận cả bộ máy" là chuyện **khoảng xuân 1990**, do **lãnh đạo combine** nói. Câu 8 (theo hồi ký Lange, qua Hodinkee) nói cuộc nói chuyện 1989 với ban lãnh đạo GUB. Câu 10 ("Còn theo Blümlein, lãnh đạo tổng công ty muốn…") đặt hai chuyện vào cùng một cuộc gặp; nét "1989" vẽ trên giấy ở câu 8 và e22 nằm ngay sau đó, nên người xem đọc được chữ Đức sẽ thấy lệch. `script-check.md` (vòng 1) đã báo đúng điểm này cho câu 4.3 cũ; bản script hiện tại chỉ bỏ "khi ấy".
- (a) Giữ nguyên lời. Plan không đổi, cờ `lưu ý` ghi lại chỗ lệch. Rủi ro: R2 (ảnh nói khác lời).
- (b) **Đổi câu 10** thành cách nói theo mốc của Blümlein, ví dụ: *"Còn theo Blümlein, vài tháng trước khi nước Đức thống nhất, lãnh đạo combine muốn nhóm của ông nhận luôn cả bộ máy, gần hai nghìn người."* Cần claim mới về mốc trong research (c14 chưa có mốc; mình không sửa research); phải render lại `s_010.mp3` và mọi thời điểm sau nó stale cho tới khi render lại.
- (c) Giữ lời, bỏ nét "1989" ở câu 8 (nét giấy), để năm không bị đọc là mốc của lời đề nghị. Câu 8 vẫn nói 1989 bằng giọng.
**Khuyến nghị (b).** Nếu chọn (b), mình thêm cờ về mốc "xuân 1990" từ trang phỏng vấn (đã đọc, đã chụp e22) và báo file cần render lại.

**A3. Câu 20: "động lực ban đầu của ông ấy" — nguồn nói của cả Lange lẫn nhóm Blümlein.** (e21)
Câu gốc: "Aus anfänglich eher patriotisch orientierten Gefühlen heraus haben **Walter Lange und wir** noch im Herbst 1989 … unsere Ideen … unterbreitet". Chủ ngữ của "cảm xúc khá yêu nước" là **Lange và nhóm Blümlein**. Lời viết "của ông ấy" bỏ Lange. Crop e21 còn dừng ở "heraus haben Walter" nên người xem tiếng Đức sẽ thấy tên Walter ngay sau cụm được gạch.
- (a) Giữ lời (hẹp hơn nguồn, vẫn không sai vì Blümlein nằm trong "wir"). Plan không đổi.
- (b) Đổi câu 20: *"Blümlein nói động lực ban đầu của ông và của Lange là cảm xúc khá yêu nước."* Render lại `s_020.mp3`.
**Khuyến nghị (b)**, vì câu 21–22 ngay sau nói "chỉ có từ Blümlein", và câu 20 sai ở chỗ thu hẹp chủ thể.

**A4. `script-trace.md` cũ hơn script (38 hàng / 37 câu, 15 dòng / 13 dòng) — cần chủ kênh đồng ý để mình căn lại.**
`check_plan.py` chưa thoát 0 chỉ vì điều này. Trace thuộc người viết kịch bản nên mình chỉ sửa khi chủ kênh nói có. Căn lại = một hàng cho mỗi câu theo thứ tự câu, giữ nguyên claim id và `kind` đang ghi trong `chapters.json` (gán theo nội dung từng câu), thêm evidence e35, e36 và các ảnh đã chọn; ghi chú cũ giữ lại ở cột `ghi chú` khi còn đúng.
- (a) Có, căn lại. (b) Không, giữ trace cũ (`check_plan.py` còn báo lệch số hàng).
**Khuyến nghị (a).**

**Mặc định giữ, không cần trả lời nếu đồng ý:**

**A5. Hook và các quãng không đổi ảnh.** Đã tính theo thời điểm ảnh rơi: câu 1 có e22 ngay 0 s, nhưng ảnh mới tiếp theo (e06) tới 14,9 s; nét trên ảnh đầu tiên ở 7,8 s; trong 14,9 s đó người xem chỉ thấy một đoạn chữ Đức (có nét giấy ở 1,8 s, 4,05 s, 11,1 s). Quãng dài nhất giữa hai ảnh rơi: **21,8 s** (câu 13 → 19, đoạn "đúng hay sai", e23 nằm yên, chỉ có nét giấy đỏ) và **19,6 s** (câu 29 → 34, đoạn "đa số bao nhiêu"). Plan cũ ghi 17,2 s và 15,5 s vì chỉ đếm câu không có ảnh mới, không tính cả câu ảnh rơi, nên đã sửa. Cả hai quãng đều là đoạn ý kiến và câu hỏi, không có gì để chụp bằng chứng (R2: không vá bằng ảnh na ná; e17 Mannesmann, e03 Stammhaus chỉ là minh hoạ). **Giữ.** Nếu muốn giảm 14,9 s đầu, cách duy nhất không vá giả là cho e06 rơi sớm một câu (câu 4, 12,8 s), nhưng khi đó A1 phải xong trước.

**A6. Một chi tiết người trong nguồn mà script chưa dùng.** Trang phỏng vấn viết: "Die meisten GUB-Beschäftigten hofften noch immer auf eine «Komplettlösung», d.h. auf jemanden, der den Großbetrieb als Ganzes übernimmt." (Blümlein kể lại hy vọng của nhân viên GUB). Câu 17 nói "những người ở nhà máy, mình chưa nghe được lời nào": vẫn đúng (đây là Blümlein nói thay họ), nhưng `review.md` vòng 1 còn một mục mở "chương không có cảnh người". Đây là nguyên liệu, thuộc người viết kịch bản và research, mình không thêm. **Giữ**; nếu muốn dùng, cần một claim mới trong research.

## B. Lỗi của plan (đã sửa)

1. **Căn từ.** `words.json` (mlx-whisper, từng câu) rồi `apply_alignment.py`. 15 nét trên ảnh chuyển từ `estimated` sang `aligned` (hoặc `aligned-approx` khi whisper nghe tên riêng/số khác chữ: câu 1, 10, 19). Mọi nét bắt đầu 0,3 s trước từ khoá (lề tối thiểu thật là 0,16 s ở câu 19, nơi từ khoá "bảy" là từ đầu câu nên nét bị kẹp ở đầu câu và ảnh rơi cùng lúc). Dịch chuyển lớn nhất: câu 19 nét thứ hai −0,55 s, câu 13 +0,34 s. Đã sửa lỗi làm tròn của công cụ ở câu 19 (82,74 < đầu câu 82,743). Nét giấy (R6.1) **chưa căn**: công cụ chỉ căn nét trên ảnh (C2).
2. **Thu thêm ảnh (không cần hỏi, bước 4):** **e35** (trang phỏng vấn Blümlein: "Die Wiedergeburt der Marke A. Lange & Söhne konnte aus unserer Sicht nur losgelöst von den Altlasten eines unflexiblen «VEB» gelingen", c14) cho câu 12, và **e36** ("… am kollektiven Geist einer Region hängt", c13) cho câu 21. Rủi ro trung bình (trích ngắn văn bản có bản quyền, cùng trang với e19–e24), đọc được ở 9:16 (đã mở), `check_evidence.py` thoát 0. Câu 12 và 21 hết cờ `thiếu ảnh`: nét gạch dưới "Altlasten eines unflexiblen «VEB»" (từ khoá "gánh nặng") và "kollektiven Geist einer Region" (từ khoá "tinh thần tập thể"); nét giấy trùng ý ở hai câu này đã bỏ (R6.1: chỗ nào có ảnh để pick thì không vẽ giấy). Bàn: câu 12 e35 thay e22 (bàn 1), câu 13 e35 + e23 (2), câu 21 e21 + e36 (2); tất cả vẫn `thưa`.
3. **Cờ cũ nói sai:** `Phủ ảnh` ghi 12/37 câu có ảnh rơi, thực tế (sau e35, e36) 14/37; nét trên ảnh 13 → 15; "chuỗi dài nhất 17,2 s / 15,5 s" → 21,8 s / 19,6 s (A5). Plan nói "e24 rơi sớm ở câu 34 để bàn không trống": đúng, giữ. `timing_note` cũ nói "chưa có word timing": đã viết lại.
4. **Cờ ước lượng thời điểm** ở từng câu (nét bắt đầu = từ khoá − 0,45 s): bỏ khỏi các câu có nét trên ảnh (đã căn). Nét giấy giữ ghi chú ở `timing_note` và `Cờ` chương.
5. Segments: 54,03 / 50,41 / 55,31 s, cắt ở ranh giới câu, trong 30–60 s, không đoạn nào mở bằng đại từ thiếu danh từ. Đoạn 2 mở bằng "Lý do, theo Blümlein: …" nên cần người xem nhớ "từ chối" ở câu 11 (cuối đoạn 1): chấp nhận được, không có cách cắt khác nằm trong 60 s.
6. Mật độ: bàn không câu nào quá 2 ảnh nên `thưa` cả chương đúng theo số ảnh; cờ `bàn quá thưa` không áp dụng vì đây là chương không khủng hoảng (outline).
7. Mọi `target` mark đều là chữ có thật trên ảnh (đã đối chiếu từng crop): e22 "knapp 2000" (dòng 2), e23 "Wir bedauern also nicht, die GUB damals nicht übernommen zu haben" (dòng 2–3; nửa đầu dòng 2 là câu trước, không pick), e19 "7. Dezember 1990" và «Lange Uhren GmbH» (dòng 1–2), "substanziellen Kapitalerhöhung" (dòng 3), "mehrheitlich" (dòng 4), e21, e20, e24 "ein gutes Dutzend", e25 hai nét. Không có nét nào trên chữ không hiện trên ảnh.
8. Nhãn và R12.7: chương không có ảnh đồng hồ; e15 có nhãn tay "bối cảnh" (chủ kênh chốt). Không có "ảnh minh hoạ" trong lời.
9. Nét cuối chương: nét giấy câu 37 kết thúc 160,93 s, chương hết giọng 160,80 s + 0,8 s giữ = 161,6 s: không tràn.

## C. Builder còn thiếu

1. **Mark theo vùng ảnh (A1a):** schema hiện chỉ có `target` là chữ; cần một giá trị `region` (khung theo toạ độ 0–1) cho khoanh người bên trái e06. Chưa có trong schema; nếu chọn (a), mình ghi vào `chapters.json` dưới `target: "người bên trái"` và `region: [x0,y0,x1,y1]` ước lượng, builder cần chấp nhận.
2. Nét giấy (R6.1) chưa có word timing: `ink[].items[].t0/t1` còn ước lượng theo tỉ lệ âm tiết; `apply_alignment.py` chỉ căn `marks`. Cần mở rộng công cụ trước khi render nếu muốn nét giấy bám lời.
3. Whisper nghe một số tên riêng khác chữ ("Blume lên", "Glashuter", "GUP") nên các từ khoá tên riêng (câu 1, 10, 19) là `aligned-approx`; lề 0,3 s đủ cho từ khoá thường, nhưng nên nghe lại ba câu này sau khi render.

## Chưa kiểm

- Không nghe audio: chỉ dựa vào độ dài file (ffprobe) và bản chép của whisper; không biết TTS đọc "Blümlein", "Glashütte", "GUB" đúng không.
- Hai nguồn ngoài trang phỏng vấn không chụp được ở bước này: trang hãng "A. Lange & Söhne is reborn" và Luxuo "An Interview with Walter Lange" không dựng được ảnh trong Chrome không giao diện (bảng cookie/trang nặng), Hodinkee JP cũng vậy. Hệ quả: câu 9 (hồi ký Lange, c23), câu 24 (lời Lange về địa chỉ mượn, c37) vẫn `thiếu ảnh`; câu 28 vẫn gạch "We only had the vision of" vì crop e25 cắt trước "the best watches in the world" (trang hãng có câu đó theo c21 trong research; mình chưa mở lần này). Cần chủ kênh chụp trong cửa sổ Chrome có chấp nhận cookie như lần e19; sẽ thành e37–e39.
- Các claim trong research (c03, c06–c15, c21, c23, c34, c37) mình chỉ đối chiếu với cột trích dẫn trong `PS-02.md` và với trang phỏng vấn đã mở; không mở lại Hodinkee, Wikipedia, các nguồn [3]–[10].
- e03, e17, e18, e04, e05 không dùng trong chương này; không đánh giá lại.

## Tình trạng sau khi sửa

| Mục | Tình trạng |
|---|---|
| B1–B9 | đã sửa (plan.md dựng lại từ JSON; xem LOG) |
| A1 | **đã làm**: câu 5 hai nét `circle` trên vùng e06 (trái "Blümlein", phải "Lange", `region` ước lượng theo ảnh gốc), bỏ nét giấy "Blümlein ≠ Walter Lange"; builder cần hỗ trợ mark theo vùng (C1) |
| A2 | **đã làm**: đổi câu 10 trong `script.vi.txt`, `chapters.json` (`vi`, `audio.stale`), trace 4.3; thêm cờ claim mới (mốc từ trang phỏng vấn). **Việc mở: render lại `s_010.mp3`**, claim mới vào research |
| A3 | **đã làm**: đổi câu 20 trong `script.vi.txt`, `chapters.json`, trace 8.1. **Việc mở: render lại `s_020.mp3`** |
| A4 | **đã làm**: `script-trace.md` 37 hàng (13 dòng), claim id và kind giữ theo `chapters.json`, thêm e35, e36 |
| A5, A6 | giữ (mặc định) |
| C1–C3 | mở |
| Việc còn mở | render lại `s_010.mp3`, `s_020.mp3`, ghép `voice.mp3`, chạy lại căn từ; claim mới cho mốc câu 10; chụp e37–e39 (câu 9, 24, 28) trong Chrome có cookie; word timing cho nét giấy |
