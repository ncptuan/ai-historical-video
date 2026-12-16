# PS-01 — chương 05 — Từ 1.600 xuống 284 — kế hoạch dựng (video plan)

> Trạng thái: **CHƯA DUYỆT (G-gate)**. Agent lập: Claude (Sonnet 5.5), 2026-12-16; review `evaluation/plan_review.md` do agent khác làm (R11.1), chủ kênh đã trả lời A1–A4 (2026-12-16). Chữ kịch bản đổi một chỗ (05-15, chủ kênh chọn); 27 câu = `script.vi.txt`, tách bằng splitter của `render_voice.py`.
> **Đã có voice (2026-12-16)**: thời điểm câu lấy từ `voice-parts/` (retime.py, tổng 120.37 s, `voice.mp3` 120.39 s), nét mực trên ảnh căn từ khoá bằng mlx-whisper (apply_alignment.py). Nét mực trên giấy: `doodles.py`; vị trí nét trên ảnh: `boxes.py` (ước lượng bằng mắt). Cột thời điểm và mốc `@` trong bảng đã cập nhật theo JSON. Khi render: e38 và e68 rơi lần hai ở 05-19/05-20 nên đổi id thành `e38@2`, `e68@2` (page tính vị trí ảnh theo id); nhóm `gLimit` tách thêm `gLimit2` ở 05-23 (camera `out` để thấy cả ảnh Tissot lẫn chữ đỏ); ảnh e10 rơi đúng đầu câu 05-23; nhãn tay chỉ ở ảnh có trong `labels` (bỏ tiền tố "e09: ", "e07: ").
> **Trace đã căn lại** theo 27 câu (chủ kênh đồng ý): `script-trace.md` 27 hàng, `trace_match` = exact.

## Chương 05 — Từ 1.600 xuống 284

**Nhịp:** Omega từ khoảng 1.600 mẫu cắt còn 850 (1985) rồi 284 (1986) và có lãi năm 1986 (theo Donzé); cùng lúc Omega thôi làm máy, bộ máy dồn về ETA (Omega, Longines), ETA bán máy mang về gần 18% doanh thu; Hayek mua đa số vốn 1985 nhưng không có nguồn nói ông ký cắt mẫu; chương nghiêng về "cắt mẫu giúp có lãi" ở mức ý kiến, kèm giới hạn (một hãng, một nguồn); bài học "bỏ món cũ trước món mới"; câu hỏi cho người xem.
**Cảm xúc:** steady (hook, số liệu) → serious (có lãi, ngoặt) → clear (bộ máy, ETA) → steady (Hayek) → serious / unsure (giải thích và rào đón) → steady (giới hạn, bài học) → curious (hỏi người xem). Chương là chuyện **bớt đi**: bàn thưa (nhiều nhất 2 ảnh), mỗi lần chuyển ý dọn bàn rồi mới rơi ảnh mới.

27 câu. Tổng **120.37 s**. Ba đoạn dựng: 05-1…05-11 (0.00 s, 43.79 s); 05-12…05-18 (44.31 s, 35.05 s); 05-19…05-27 (79.88 s, 40.49 s).

**Quy ước bàn:** như chương 01–03. Mỗi câu trong JSON có `lands` (ảnh rơi), `clear` (ảnh rời bàn, `fade`, đầu câu), `desk`, `focus` (chỉ ảnh đang pick sắc nét), `sfx` `{sound, at}` (`paper` khi ảnh rơi, `pen` cho nét trên ảnh, `tick` chỉ ở 05-7 và 05-25; tiếng bút của nét vẽ trên giấy do bước render thêm), `labels` (nhãn tay trên hình, R12.7: lời không nói nhãn), `ink_plan` (nhóm nét vẽ trên giấy: chỉ quyết định vẽ gì; toạ độ do `doodles.py` khi render). Mật độ theo số ảnh trên bàn (≤2 thưa, ≤4 vừa). Ảnh thứ hai rơi cùng câu sau ảnh đầu 0,7 s.
Nét mực: 21 (21 đen, 0 đỏ trên ảnh). Mọi nét có `target` là chữ hoặc vùng đã mở trên ảnh. Nét bắt đầu từ khoá − 0,6 s (từ khoá trong 3 s đầu câu) hoặc − 1,0 s (sâu hơn, vì sai số ước lượng lớn hơn), và không bao giờ trước lúc ảnh rơi. Nét đỏ không có trên ảnh: các câu `opinion` (05-14, 05-21, 05-24, 05-25, 05-27) không có chữ nào trên ảnh để pick, ý kiến đi bằng nét đỏ trên giấy (R6.1).

| câu | thời điểm (s, ước) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ (đầu tiên; đủ ở mục Cờ) |
|---|---|---|---|---|---|---|
| 05-1 | 0.00 | Omega, hãng đồng hồ Thụy Sĩ, từng làm khoảng một nghìn sáu t… | e38 @0.0s, e53 @0.7s | black: circle chữ "près de 1'600" ở dòng 2 của đoạn ("…qui s'élevait à prè… @1.94s | thưa · 2 / in | e53 là ảnh minh hoạ một chiếc Omega quartz (Constellation, "đầu thập niên 1980" chỉ có tro… |
| 05-2 | 6.65 | Rồi hãng cắt. | e68 @6.11s | black: underline "une réduction drastique du nombre de modèles" (dòng 3 của ả… @6.25s | thưa · 2 (dọn e53) / in | e68 mới thu (Donzé tr. 42, mục 4.3 về Omega): "réduction drastique du nombre de modèles" l… |
| 05-3 | 7.91 | Cắt mạnh. | — | giấy gCut: chữ "CẮT" đậm trên giấy, gạch hai nét (đen) | thưa · 2 / in |  |
| 05-4 | 8.95 | Năm một chín tám lăm, còn tám trăm năm mươi. | e49 @8.4s | black: circle "850 en 1985" ở dòng 2 của đoạn ("…chute à 850 en 1985 et à… @9.27s | thưa · 2 (dọn e68) / in | e49 ảnh minh hoạ giai đoạn "850 mẫu": nhãn tay "minh hoạ" hiện cùng lúc ảnh rơi, lời không… |
| 05-5 | 12.08 | Năm một chín tám sáu, còn hai trăm tám mươi bốn. | e50 @11.41s | black: circle "284" cuối dòng 2 và "en 1986" đầu dòng 3 (một vòng ôm hai d… @12.28s / giấy gCut: "1.600 → 284" (đen; hai số có trong c25) | thưa · 2 (dọn e49) / in | e50 ảnh minh hoạ giai đoạn "284 mẫu": nhãn "minh hoạ"; Flightmaster thập niên 1970 (tên fi… |
| 05-6 | 15.42 | Chỉ còn chưa đầy một phần năm. | — | giấy gCut: "< 1/5" cạnh cặp "1.600 → 284" (đen; tỉ số suy ra từ hai số của c25, ≈… | thưa · 2 / out |  |
| 05-7 | 17.57 | Cũng năm một chín tám sáu, Omega có lãi. | e52 @16.85s | black: circle "bénéficiaire en / 1986" (cuối dòng 4, đầu dòng 5) @18.11s | thưa · 2 (dọn e50) / in | e52 ảnh minh hoạ giai đoạn "có lãi": nhãn "minh hoạ"; Speedmaster cơ, ghi "circa 1978" ở t… |
| 05-8 | 20.83 | Lần đầu tiên sau nhiều năm. | — | black: underline "pour la première fois depuis de nombreuses années" (dòng 5,… @19.63s | thưa · 2 / in |  |
| 05-9 | 22.97 | Cùng lúc, Omega thôi tự làm cái ruột đồng hồ, tức bộ máy; ph… | e09 @21.69s, e65 @22.39s | black: circle chữ OMEGA to ở mặt tiền toà nhà (…NTRES OMEGA, cột đèn che m… @21.79s / black: underline "Désormais, elles doivent s'approvisionner auprès d'Eta SA"… @25.1s | thưa · 2 (dọn e38, e52) / in | e09 ảnh 2022 (cánh kính là công trình sau): nhãn tay "không phải xưởng thập niên 1980" hiệ… |
| 05-10 | 31.75 | Theo Donzé, quyết định ấy năm một chín tám lăm, và năm sau m… | e66 @29.61s | black: underline "la cessation de la fabrication d'ébauches, décidée en 1985"… @30.67s / black: underline "ses 545 employés (soit 34.9%) chez Eta SA l'année suivante"… @31.78s | thưa · 2 (dọn e09) / in | e66 hiện 190/545 (34,9%) mà lời chỉ nói "một phần nhân viên": ảnh nói nhiều hơn lời, không… |
| 05-11 | 37.51 | Longines, cũng cùng tập đoàn, đi đường ấy: cũng theo ông, ET… | — | black: circle "(Omega, Longines)" ở cuối dòng 1 và đầu dòng 2 của ảnh, tro… @35.64s / black: underline "Longines, avec un transfert progressif de la production che… @37.45s | thưa · 2 / in | e66 nêu thêm 1984/1986/1988 (và 1988 sau mốc có lãi của Omega) mà lời không nói: ảnh nói n… |
| 05-12 | 44.31 | ETA bán bộ máy cho các hãng khác. | e07 @41.89s | black: circle ba vòng tròn cam xếp dọc ở mép phải ảnh: chữ E (trên), T (gi… @41.95s / giấy gHub: "ETA → bán máy → hãng khác" (đen, mũi tên ra khỏi ETA) | thưa · 1 (dọn e65, e66) / in | nét ETA bắt đầu 0,06 s sau khi ảnh rơi và 0,17 s trước từ khoá ước lượng "bán" (từ "ETA" l… |
| 05-13 | 46.87 | Riêng năm một chín tám sáu khoản này mang về gần mười tám ph… | e67 @44.27s | black: circle "326 millions de francs, soit 17.9% du chiffre d'affaires co… @46.3s / black: underline "somme similaire à la valeur des exportations de montres non… @49.84s | thưa · 1 (dọn e07) / in | e67 nói "326 millions" (lời chỉ nói "gần mười tám phần trăm"); "doanh thu tập đoàn" khớp "… |
| 05-14 | 54.73 | Theo mình, nghĩa là dồn việc làm máy về một chỗ cũng tạo ra… | — | giấy gHub: "dồn làm máy về một chỗ → doanh thu thật" (đỏ, ý của mình) | thưa · 1 / ink | chữ đã đổi (chủ kênh yêu cầu, 2026-12-16): ý là dồn việc làm máy về ETA cũng tạo ra nguồn… |
| 05-15 | 59.55 | Cũng lúc này, năm một chín tám lăm, Hayek, nhà tư vấn cho cá… | e46 @57.7s | black: underline "nur als Berater für die Banken tätig" (dòng 2 của ảnh) @59.53s / black: underline "Im Jahr 1985 übernahm er mit anderen Investoren zusammen di… @61.95s | thưa · 1 (dọn e67) / in | e46 tiếng Đức, 672×105 px (nhỏ, phóng ~1,6× lên 1080): nét kèm gloss; chữ có thể mềm ở 9:1… |
| 05-16 | 66.93 | Rồi ông lên lãnh đạo tập đoàn, nhưng năm nào thì các nguồn k… | e39 @64.77s | black: underline "en 1986, il est nommé Président et / Administrateur-délégué… @64.87s / giấy gYear: "trang hãng: 1985" ≠ "laudatio 1996: 1986" (đen, quan hệ A ≠ B; hai nă… | thưa · 2 / in | thiếu ảnh: phía "một chín tám lăm" là trang lịch sử của hãng (c19). Đã thử tìm (2026-12-16… |
| 05-17 | 73.38 | Vậy ông có ký quyết định cắt mẫu không? | — | giấy gHayek: "Hayek ký cắt mẫu?" (đỏ, câu hỏi gửi người xem) | thưa · 2 / ink |  |
| 05-18 | 76.03 | Mình không có nguồn nào nói vậy, nên không dám gán cho ông. | — | giấy gHayek: "chưa có nguồn nào nói vậy" (đỏ, lời rào đón) bên cạnh dấu hỏi | thưa · 2 / ink | câu giới hạn nguồn (không claim): thiếu "theo mình" không áp dụng vì là kind fact; nếu chủ… |
| 05-19 | 79.88 | Vậy cái gì kéo Omega về có lãi? | e38 @78.14s | giấy gWhy: "vì sao có lãi?" (đỏ, câu hỏi gửi người xem) | thưa · 1 (dọn e46, e39) / hold | e38 rơi lại một câu trước câu dùng nó (05-20), được phép (sớm tối đa một câu) |
| 05-20 | 82.78 | Theo Donzé, là việc giảm số mẫu, cùng đợt hợp lý hoá sản xuấ… | e68 @81.11s | black: underline "Cette réorganisation de l'offre permet à Omega de devenir b… @80.94s / black: underline "une réduction drastique du nombre de modèles, une rationali… @82.2s / giấy gWhy: "giảm số mẫu + hợp lý hoá sản xuất → có lãi" (đen, A → B; theo Donzé) | thưa · 2 / in | e38 chứng minh vế "giảm số mẫu" ("réorganisation de l'offre … bénéficiaire en 1986"); e68… |
| 05-21 | 87.25 | Mình nghiêng về cách đọc đó hơn là câu chuyện chiếc Swatch c… | — | giấy gWhy: "nghiêng về: cắt mẫu" (đỏ) đặt cạnh "Swatch cứu ngành?" (đỏ, dấu hỏi) | thưa · 2 / ink | ý kiến thiếu "theo mình": câu nói "Mình nghiêng về cách đọc đó", ngôi thứ nhất; chủ kênh q… |
| 05-22 | 90.93 | Mình chỉ có một hãng và một nguồn, lại không tách được hai v… | — | giấy gLimit: "1 hãng · 1 nguồn" + "cùng năm ≠ vì cắt" (đỏ, lời rào đón; chưa phải b… | thưa · 0 (dọn e38, e68) / ink |  |
| 05-23 | 99.39 | Với các hãng khác như Tissot hay Longines, mình không tìm đư… | e10 @97.83s | black: circle biển "TISSOT" (có logo chữ thập đỏ) trên nóc toà nhà, góc tr… @98.43s / giấy gLimit: "Tissot · Longines: chưa có số" (đỏ, lời rào đón) | thưa · 1 / in | e10 ảnh 2011 (nhãn tay "không phải xưởng thập niên 1980"), chỉ nêu tên Tissot; câu nói về… |
| 05-24 | 104.61 | Nhưng theo mình, trường hợp Omega cho thấy cắt bớt có thể qu… | — | giấy gLesson: "cắt bớt: có thể quan trọng hơn tưởng" (đỏ, ý của mình) | thưa · 0 (dọn e10) / out |  |
| 05-25 | 109.79 | Theo mình, nếu chỉ rút một điều: trước khi nghĩ đến món mới,… | — | giấy gLesson: "trước món mới → bỏ món cũ nào?" (đỏ, khung bài học, nét mượt) | thưa · 0 / ink |  |
| 05-26 | 115.55 | Còn bạn thì sao? | — | — | thưa · 0 / hold |  |
| 05-27 | 117.08 | Trong chỗ bạn làm, món nào đang được giữ chỉ vì đã quen? | — | giấy gYou: "món nào giữ chỉ vì quen?" (đỏ, câu hỏi gửi người xem) | thưa · 0 / ink | ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 5), không phải nhận định; bỏ qua… |
## Nhóm nét vẽ trên giấy (R6.1)

Chỉ keyword và quan hệ, không chép lại lời; số và năm đều có trong claim của câu; không có sơ đồ nào dựa vào số không có nguồn nên không cần nhãn "hình phác". Không vẽ đồng hồ (ảnh đồng hồ duy nhất là e53 thật). Sau khi có e65–e68, các câu 05-10, 05-11, 05-13 đã có ảnh để pick nên không còn mực giấy.

| nhóm | câu | vẽ gì | màu |
|---|---|---|---|
| gCut | 05-3…05-6 | chữ "CẮT" đậm trên giấy, gạch hai nét (05-3); "1.600 → 284" (05-5); "< 1/5" cạnh cặp "1.600 → 284" (05-6) | đen |
| gHub | 05-12…05-14 | "ETA → bán máy → hãng khác" (05-12); "dồn làm máy về một chỗ → doanh thu thật" (05-14) | đen / đỏ |
| gYear | 05-16…05-16 | "trang hãng: 1985" ≠ "laudatio 1996: 1986" (05-16) | đen |
| gHayek | 05-17…05-18 | "Hayek ký cắt mẫu?" (05-17); "chưa có nguồn nào nói vậy" (05-18) | đỏ |
| gWhy | 05-19…05-21 | "vì sao có lãi?" (05-19); "giảm số mẫu + hợp lý hoá sản xuất → có lãi" (05-20); "nghiêng về: cắt mẫu" (05-21) | đen / đỏ |
| gLimit | 05-22…05-23 | "1 hãng · 1 nguồn" + "cùng năm ≠ vì cắt" (05-22); "Tissot · Longines: chưa có số" (05-23) | đỏ |
| gLesson | 05-24…05-25 | "cắt bớt: có thể quan trọng hơn tưởng" (05-24); "trước món mới → bỏ món cũ nào?" (05-25) | đỏ |
| gYou | 05-27…05-27 | "món nào giữ chỉ vì quen?" (05-27) | đỏ |

Dọn ảnh trước khi vẽ cần chỗ rộng (R6.1.7): 05-9 (dọn e38, e52), 05-12 (dọn e65, e66), 05-15 (dọn e67), 05-19 (dọn e46, e39), 05-22 (dọn e38, e68), 05-24 (dọn e10).

## Phủ ảnh

- Câu có ảnh mới rơi xuống: **14/27** (05-1, 05-2, 05-4, 05-5, 05-7, 05-9, 05-10, 05-12, 05-13, 05-15, 05-16, 05-19, 05-20, 05-23).
- Câu có ảnh trên bàn: 22/27; câu bàn trống: 5 (05-22, 05-24, 05-25, 05-26, 05-27).
- Câu có nét trên ảnh: 15; câu có nét vẽ trên giấy: 16; câu không có nét nào (chuyển ý ngắn): 05-26 (~0.9 s).
- Dải dài nhất không có ảnh mới rơi: **20.8 s** (97.83→118.63 s). Dải ≥ 12 s khác: 29.61→41.89 s (12.3 s); 44.27→57.70 s (13.4 s); 64.77→78.14 s (13.4 s); 81.11→97.83 s (16.7 s). Chỗ nào bàn không có ảnh mới thì có ảnh cũ đang được pick hoặc mực trên giấy; không có chỗ nào ~5 s kể chuyện trên giấy trắng.
- Đoạn mở 05-1…05-8 theo giai đoạn (chủ kênh chọn thêm ảnh đồng hồ `minh hoạ`, 2026-12-16): 1.600 mẫu e53 (0.7 s) → "cắt mạnh" e68 (6.11 s, trang Donzé) → 850 mẫu e49 (8.4 s) → 284 mẫu e50 (11.41 s) → có lãi e52 (16.85 s, mẫu cơ, tránh quartz). Mỗi ảnh đồng hồ rời bàn khi ảnh giai đoạn sau rơi; bàn luôn ≤ 2 ảnh. Các ảnh này không chứng minh gì (số mẫu chỉ có trên e38); nhãn tay "minh hoạ", lời không nói nhãn. Dải còn dài nhất trong đoạn mở: 16.85→21.69 s (4.8 s).
- Câu `fact` không có ảnh chứng minh: 05-3, 05-6, 05-18, 05-22 (4 câu). 05-3, 05-6 đi bằng mực giấy trên e38 và e68; 05-22, 05-18 là câu giới hạn nguồn (không có gì để chứng minh); đã đóng nhờ e65–e68: 05-2, 05-10, 05-11, 05-12→05-13, 05-20 (c41, c43, c45, vế "hợp lý hoá" của c46).

## Cờ

**Chung cho chương**
- `lệch số câu`: **đã đóng** (trace căn lại 27 hàng). `voice-parts/` chưa có.
- `ước lượng thời điểm`: mọi `start`, `dur`, `keyword_est` là ước lượng; không có voice-parts. Nét mực hiện ≤ từ khoá − 0,15 s theo ước lượng, phải căn lại bằng `tools/align` sau khi có giọng.
- Không có ảnh nào mức rủi ro bản quyền cao. e38, e39, e46, e65–e68 trung bình (trích tài liệu, trang web), e53 trung bình (ảnh đồng hồ do người đăng chụp, không nêu rõ bản gốc), e07, e09, e10 thấp.

**Theo câu**
- **05-1**: e53 là ảnh minh hoạ một chiếc Omega quartz (Constellation, "đầu thập niên 1980" chỉ có trong tên file Commons, ảnh chụp 2025): nhãn tay "minh hoạ" hiện cùng lúc ảnh rơi (0,7 s sau e38), lời không nói nhãn (R12.7); không chứng minh số mẫu, ảnh nhỏ 624×1051 có bàn tay người cầm, đừng zoom sát, rủi ro trung bình
- **05-1**: e53: chủ kênh chọn giữ (2026-12-16); e53 rời bàn ở 05-2 khi e68 rơi; không để e53 làm ảnh sắc nét lúc nói "cắt"
- **05-2**: e68 mới thu (Donzé tr. 42, mục 4.3 về Omega): "réduction drastique du nombre de modèles" là chữ của Donzé cho "cắt mạnh"; trang còn nói "cessation de la production de ses propres mouvements (1985)" và "vers 1986" (e38 nói "en 1986"): người xem đọc được trước 05-9 và 05-20; nét chỉ gạch vế giảm mẫu; nét bắt đầu 0,31 s trước từ khoá ước lượng (câu ngắn 0,73 s), cần căn lại bằng words.json
- **05-4**: e49 ảnh minh hoạ giai đoạn "850 mẫu": nhãn tay "minh hoạ" hiện cùng lúc ảnh rơi, lời không nói nhãn (R12.7); Seamaster 600 PloProf thập niên 1970 (chỉ có trong tên file), không phải mẫu bị giữ hay cắt; ảnh trông như chụp lại từ trang in, rủi ro bản quyền ảnh gốc chưa xác minh (evidence.md); chủ kênh chọn thêm ảnh minh hoạ theo giai đoạn (2026-12-16)
- **05-5**: e50 ảnh minh hoạ giai đoạn "284 mẫu": nhãn "minh hoạ"; Flightmaster thập niên 1970 (tên file), không phải mẫu còn lại sau cắt; ảnh trông như chụp lại từ trang in, rủi ro bản quyền ảnh gốc chưa xác minh
- **05-7**: e52 ảnh minh hoạ giai đoạn "có lãi": nhãn "minh hoạ"; Speedmaster cơ, ghi "circa 1978" ở tên file và chú thích người đăng (ảnh của một cửa hàng đồ cổ, 900×900); chọn mẫu cơ, không dùng quartz để không đọc ngược ý "quartz không phải nguyên nhân"
- **05-9**: e09 ảnh 2022 (cánh kính là công trình sau): nhãn tay "không phải xưởng thập niên 1980" hiện cùng lúc ảnh rơi
- **05-9**: e65 (Donzé tr. 14) chứng minh Omega và Longines là hai hãng "du groupe", thôi làm máy tại chỗ, phải mua của Eta SA (c41); không có câu nào trên trang nói thẳng "ETA cùng tập đoàn với Omega": phần "cùng tập đoàn" của ETA đi theo c41/c13 và "entre les sociétés du groupe" ở dòng 4
- **05-9**: e07 (ETA, ảnh 2009) chuyển sang 05-12
- **05-10**: e66 hiện 190/545 (34,9%) mà lời chỉ nói "một phần nhân viên": ảnh nói nhiều hơn lời, không nét nào đọc số; "transfert de 190 de" dở dang ở e65, nối sang e66
- **05-10**: nguồn gốc của Donzé là Journal de Genève 12.11.1985 (chú thích 34), chưa mở; kênh dẫn "theo Donzé" (đã nói trong câu)
- **05-11**: e66 nêu thêm 1984/1986/1988 (và 1988 sau mốc có lãi của Omega) mà lời không nói: ảnh nói nhiều hơn lời, nét gạch dừng ở 1986, không chạm 1988
- **05-11**: e18 (ảnh bay 1925) bỏ khỏi chương theo chủ kênh (2026-12-16)
- **05-12**: nét ETA bắt đầu 0,06 s sau khi ảnh rơi và 0,17 s trước từ khoá ước lượng "bán" (từ "ETA" là từ đầu câu, không kịp trước): chấp nhận vì ảnh chỉ nêu tên; căn lại bằng words.json
- **05-12**: ảnh e07 chỉ nêu tên ETA, nhãn tay "không phải xưởng thập niên 1980"; "hãng khác" chỉ có trên giấy (c43): e67 (câu sau) nói "vente de mouvements … pour le SG", không nêu ETA, không nêu hãng nhận
- **05-13**: e67 nói "326 millions" (lời chỉ nói "gần mười tám phần trăm"); "doanh thu tập đoàn" khớp "chiffre d'affaires consolidé"; chủ ngữ của trang là "la vente de mouvements … pour le SG", không nêu riêng ETA; ảnh ghi "(Swatch)" mà lời nói "phi kim loại" (đúng như c43; hạn chế e62/e63 áp dụng cho số xuất khẩu này)
- **05-14**: chữ đã đổi (chủ kênh yêu cầu, 2026-12-16): ý là dồn việc làm máy về ETA cũng tạo ra nguồn doanh thu; Donzé nói "la vente de mouvements est … une source importante de revenus pour le SG" (e67) và việc dồn sản xuất về Eta SA (e65); nối "dồn → doanh thu" là nhận định của người kể ("theo mình"), không phải câu của Donzé; render lại s_014.mp3
- **05-15**: e46 tiếng Đức, 672×105 px (nhỏ, phóng ~1,6× lên 1080): nét kèm gloss; chữ có thể mềm ở 9:16, nên kiểm trên điện thoại
- **05-15**: chữ đã đổi (chủ kênh chọn, 2026-12-16): "nhà tư vấn cho các ngân hàng" khớp e46 "Berater für die Banken"; render lại s_015.mp3
- **05-16**: thiếu ảnh: phía "một chín tám lăm" là trang lịch sử của hãng (c19). Đã thử tìm (2026-12-16) và không tìm được ảnh dùng được: trang swatchgroup.com/en/founder mở được nhưng chỉ ghi Chairman and Delegate từ 1986; mục 1985 ở trang lịch sử không mở được bằng URL thử và không chụp được. e39 chỉ chứng minh phía 1986 và cho thấy 1985 là năm mua đa số vốn, hai mốc khớp nhau, nên "lệch" chỉ nằm ở giấy mực (từ c19): chủ kênh chọn giữ e39 với gloss "laudatio 1996: 1986"
- **05-16**: e39 là tiếng Pháp, nét kèm gloss; câu "dépouille de leurs archaïsmes" là lời khen, không pick
- **05-18**: câu giới hạn nguồn (không claim): thiếu "theo mình" không áp dụng vì là kind fact; nếu chủ kênh muốn coi là ý kiến, đổi kind và mực
- **05-19**: e38 rơi lại một câu trước câu dùng nó (05-20), được phép (sớm tối đa một câu)
- **05-20**: e38 chứng minh vế "giảm số mẫu" ("réorganisation de l'offre … bénéficiaire en 1986"); e68 chứng minh vế "hợp lý hoá" ("une rationalisation qui permet à l'entreprise de redevenir rentable vers 1986"): hai trang của cùng Donzé, một nguồn; e68 nói "vers 1986", e38 nói "en 1986"; e38 còn hiện "En octobre 1987 … une centaine de modèles" cạnh vùng pick, câu không nói, nét không chạm vào dòng ấy
- **05-21**: ý kiến thiếu "theo mình": câu nói "Mình nghiêng về cách đọc đó", ngôi thứ nhất; chủ kênh quyết giữ nguyên (2026-12-16, review kế hoạch); 05-14, 05-24, 05-25 đã có "theo mình"
- **05-23**: e10 ảnh 2011 (nhãn tay "không phải xưởng thập niên 1980"), chỉ nêu tên Tissot; câu nói về cái không tìm được, ảnh không chứng minh gì; Longines không rơi ảnh mới (e18 đã dùng ở 05-11)
- **05-27**: ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 5), không phải nhận định; bỏ qua nếu chủ kênh đồng ý

## Cần người xem

Đã trả lời (2026-12-16): A1 dùng e65–e67 và giữ e53; A2 giữ e39, sửa gloss và giấy; A3 sửa 05-15 ("nhà tư vấn cho các ngân hàng"), giữ nguyên 05-21; A4 đồng ý căn lại trace. Thêm e68 cho vế "hợp lý hoá" (05-20). Còn lại:

1. **Giọng:** chủ kênh thu sau khi kịch bản chốt. Thời điểm câu và nét chỉ xác định được sau khi có audio và căn từ; đến lúc đó mọi số trong bảng là ước lượng. 05-15 đã đổi chữ (thu `s_015` theo bản mới).
2. **05-16, nguồn 1985: không tìm được ảnh.** Trang lịch sử Swatch Group ghi bổ nhiệm CEO 1985 (c19) không mở được bằng URL đã thử, không chụp được; `swatchgroup.com/en/founder` mở được nhưng chỉ ghi 1986. Giấy mực dựng "trang hãng: 1985" từ research, không có ảnh cho nó.
3. **e46** chỉ 672×105 px (phóng ~1,6×), chưa kiểm ở khung điện thoại thật; e38, e39, e65–e68 đọc được ở độ phân giải đã lưu.
4. **Ảnh Hayek** 1982–86 vẫn không có (chỉ e01, e02 năm 1993): 05-15…05-18 chỉ có trang e46, e39.
5. **Độ dài ước 118,6 s (~2,0 phút)**, dưới mức tham chiếu 3–5 phút của R10.2/R12 (409 chữ; review viewer đã ghi chương trọn một nhịp, không tính là lỗi). Số thật chỉ biết sau khi render giọng.
6. **05-22** (giới hạn) và **05-18** là `fact` không claim; mực đỏ do R6.1 (lời rào đón); nếu chủ kênh muốn coi là ý kiến, chỉ đổi `kind`.

## Còn mở

- Giọng, căn từ (`tools/align`), `script.en.txt`, builder (render): chưa làm.
- Báo gốc Journal de Genève (12.11.1985, 24.10.1987, 2.3.1988) chưa mở; Donzé dẫn lại.
- Kế hoạch chưa được chủ kênh duyệt.
