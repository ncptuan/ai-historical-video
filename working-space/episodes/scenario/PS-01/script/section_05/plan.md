# PS-01 — chương 05 — Từ 1.600 xuống 284 — kế hoạch dựng (video plan)

> Trạng thái: **CHƯA DUYỆT (G-gate)**. Agent lập: Claude (Sonnet 5.5), 2026-12-16; review do agent khác làm (R11.1). Không đổi chữ kịch bản (27 câu = `script.vi.txt`, tách bằng splitter của `render_voice.py`).
> **Chưa có `voice-parts/`, chưa có `voice.mp3`**: thời điểm câu và nét mực là **ước lượng** (17.7 ký tự/s + gap 0.522 s, tổng ước **118.63 s**). Phải đo lại sau khi render voice, rồi căn từ (`tools/align`).
> **Trace lệch kịch bản**: `script-trace.md` có 34 hàng (bản cũ, 17 dòng, 489 chữ); kịch bản có 27 câu / 14 dòng. Không căn được từng câu vào hàng trace; mọi `trace_row` để trống. Claims lấy theo văn bản câu và research; ảnh theo evidence.md, outline và `evaluation/review.md`. Chi tiết ở Cần người xem 1.

## Chương 05 — Từ 1.600 xuống 284

**Nhịp:** Omega từ khoảng 1.600 mẫu cắt còn 850 (1985) rồi 284 (1986) và có lãi năm 1986 (theo Donzé); cùng lúc bộ máy dồn về ETA (Omega, Longines), ETA bán máy mang về gần 18% doanh thu; Hayek mua đa số vốn 1985 nhưng không có nguồn nói ông ký cắt mẫu; chương nghiêng về "cắt mẫu giúp có lãi" ở mức ý kiến, kèm giới hạn (một hãng, một nguồn); bài học "bỏ món cũ trước món mới"; câu hỏi cho người xem.
**Cảm xúc:** steady (hook, số liệu) → serious (có lãi, ngoặt) → clear (bộ máy, ETA) → steady (Hayek) → serious / unsure (giải thích và rào đón) → steady (giới hạn, bài học) → curious (hỏi người xem). Chương là chuyện **bớt đi**: bàn thưa, mỗi lần chuyển ý dọn bàn sạch rồi mới rơi ảnh mới; không có cảnh chồng chất (xem Cần người xem 4).

27 câu. Tổng ước **118.63 s** (2.0 phút). Ba đoạn dựng (30–60 s, cắt ở ranh giới câu): 05-1…05-11 (0.0–41.37 s, 41.37 s); 05-12…05-18 (41.89–77.61 s, 35.72 s); 05-19…05-27 (78.14–118.63 s, 40.49 s).

**Quy ước bàn:** như chương 01–03. Mỗi câu trong JSON có `lands` (ảnh rơi), `clear` (ảnh rời bàn, `fade`, đầu câu), `desk`, `focus` (chỉ ảnh đang pick sắc nét), `sfx` `{sound, at}` (`paper` khi ảnh rơi, `pen` cho nét trên ảnh, `tick` chỉ ở 05-7 và 05-25; tiếng bút của nét vẽ trên giấy do bước render thêm), `labels` (nhãn tay trên hình, R12.7: lời không nói nhãn), `ink_plan` (nhóm nét vẽ trên giấy: chỉ quyết định vẽ gì; toạ độ do `doodles.py` khi render). Mật độ theo số ảnh trên bàn (≤2 thưa, ≤4 vừa).
Nét mực: 12 (12 đen, 0 đỏ trên ảnh). Mọi nét có `target` là chữ hoặc vùng đã mở trên ảnh. Nét đỏ không có trên ảnh: các câu `opinion` (05-14, 05-21, 05-24, 05-25, 05-27) không có chữ nào trên ảnh để pick, ý kiến đi bằng nét đỏ trên giấy (R6.1).

| câu | thời điểm (s, ước) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ (đầu tiên; đủ ở mục Cờ) |
|---|---|---|---|---|---|---|
| 05-1 | 0.0 | Omega, hãng đồng hồ Thụy Sĩ, từng làm khoảng một nghìn sáu tr… | e38 @0.0s, e53 @0.0s | black: circle chữ "près de 1'600" ở dòng 2 của đoạn ("…qui s'élev… @1.94s | thưa · 2 / in | e53 là ảnh minh hoạ một chiếc Omega quartz (Constellation, "đầu thập niên 1980" chỉ có tr… |
| 05-2 | 6.11 | Rồi hãng cắt. | — | giấy gCut: chữ "CẮT" (đen, nét đậm, run nhẹ) trên giấy | thưa · 2 / in |  |
| 05-3 | 7.36 | Cắt mạnh. | — | giấy gCut: "CẮT" đậm hơn, gạch hai nét (đen) | thưa · 2 / in |  |
| 05-4 | 8.4 | Năm một chín tám lăm, còn tám trăm năm mươi. | — | black: circle "850 en 1985" ở dòng 2 của đoạn ("…chute à 850 en 1… @9.27s | thưa · 2 / in |  |
| 05-5 | 11.41 | Năm một chín tám sáu, còn hai trăm tám mươi bốn. | — | black: circle "284" cuối dòng 2 và "en 1986" đầu dòng 3 (một vòng… @12.28s / giấy gCut: "1.600 → 284" (đen; hai số có trong c25) | thưa · 2 / in |  |
| 05-6 | 14.64 | Chỉ còn chưa đầy một phần năm. | — | giấy gCut: "< 1/5" cạnh cặp "1.600 → 284" (đen; tỉ số suy ra từ hai số của c25,… | thưa · 2 / out |  |
| 05-7 | 16.85 | Cũng năm một chín tám sáu, Omega có lãi. | — | black: circle "bénéficiaire en / 1986" (cuối dòng 4, đầu dòng 5) @18.11s | thưa · 2 / in |  |
| 05-8 | 19.63 | Lần đầu tiên sau nhiều năm. | — | black: underline "pour la première fois depuis de nombreuses années"… @19.63s | thưa · 2 / in |  |
| 05-9 | 21.69 | Cùng lúc, Omega thôi tự làm cái ruột đồng hồ, tức bộ máy; phầ… | e09 @21.69s, e07 @24.9s | black: circle chữ OMEGA to ở mặt tiền toà nhà (…NTRES OMEGA, cột… @21.79s / black: circle ba vòng tròn cam xếp dọc ở mép phải ảnh: chữ E (trê… @25.5s | thưa · 2 (dọn e38, e53) / in | e09 ảnh 2022 (cánh kính là công trình sau), e07 ảnh 2009: nhãn tay "không phải xưởng thập… |
| 05-10 | 29.61 | Theo Donzé, quyết định ấy năm một chín tám lăm, và năm sau mộ… | — | giấy gHub: mốc "1985: thôi làm bộ máy" → "1986: một phần nhân viên → ETA" (đen,… | thưa · 2 / ink | thiếu ảnh: c45 (ngừng làm bộ máy 1985, 190/545 nhân viên sang ETA 1986) không có trang nà… |
| 05-11 | 35.44 | Longines, cũng cùng tập đoàn, đi đường ấy: cũng theo ông, ETA… | e18 @35.44s | giấy gHub: "Longines → ETA" (đen) cạnh "Omega → ETA"; dưới: "quản sản xuất → làm… | thưa · 2 (dọn e09) / ink | e18 là ảnh 1925 (public domain), nhãn tay "ảnh 1925"; chỉ nêu tên Longines, không chứng m… |
| 05-12 | 41.89 | ETA bán bộ máy cho các hãng khác. | — | giấy gHub: "ETA → bán máy → hãng khác" (đen, mũi tên ra khỏi ETA) | thưa · 1 (dọn e18) / ink | thiếu ảnh: c43 (ETA bán bộ máy cho hãng khác) không có trang trong evidence.md; ảnh e07 v… |
| 05-13 | 44.27 | Riêng năm một chín tám sáu khoản này mang về gần mười tám phầ… | — | giấy gHub: "1986: ≈ 18% doanh thu tập đoàn" và "≈ xuất khẩu đồng hồ phi kim loại… | thưa · 0 (dọn e07) / out | thiếu ảnh: không trang nào trong evidence.md chứng minh 326 triệu / 17,9% (c43). e36 (tra… |
| 05-14 | 53.73 | Theo mình, nghĩa là gom máy cũng là một nguồn doanh thu thật. | — | giấy gHub: "gom máy = doanh thu thật" (đỏ, ý của mình) | thưa · 0 / ink |  |
| 05-15 | 57.7 | Cũng lúc này, năm một chín tám lăm, Hayek, nhà tư vấn do ngân… | e46 @57.7s | black: underline "nur als Berater für die Banken tätig" (dòng 2 của… @59.53s / black: underline "die Mehrheit am fusionierten Konzern" (cuối dòng 3… @62.35s | thưa · 1 / in | e46 tiếng Đức, 672×105 px (nhỏ, phóng ~1,6× lên 1080): nét kèm gloss; chữ có thể mềm ở 9:… |
| 05-16 | 64.77 | Rồi ông lên lãnh đạo tập đoàn, nhưng năm nào thì các nguồn kể… | e39 @64.77s | black: underline "en 1986, il est nommé Président et / Administrateu… @64.87s / giấy gYear: "nguồn A: 1985" ≠ "nguồn B: 1986" (đen, quan hệ A ≠ B; hai năm có tro… | thưa · 2 / in | thiếu ảnh: phía "một chín tám lăm" là trang lịch sử của hãng (c19), không có trong eviden… |
| 05-17 | 71.56 | Vậy ông có ký quyết định cắt mẫu không? | — | giấy gHayek: "Hayek ký cắt mẫu?" (đỏ, câu hỏi gửi người xem) | thưa · 2 / ink |  |
| 05-18 | 74.28 | Mình không có nguồn nào nói vậy, nên không dám gán cho ông. | — | giấy gHayek: "chưa có nguồn nào nói vậy" (đỏ, lời rào đón) bên cạnh dấu hỏi | thưa · 2 / ink | câu giới hạn nguồn (không claim): thiếu "theo mình" không áp dụng vì là kind fact; nếu ch… |
| 05-19 | 78.14 | Vậy cái gì kéo Omega về có lãi? | e38 @78.14s | giấy gWhy: "vì sao có lãi?" (đỏ, câu hỏi gửi người xem) | thưa · 1 (dọn e46, e39) / hold | e38 rơi lại một câu trước câu dùng nó (05-20), được phép (sớm tối đa một câu) |
| 05-20 | 80.41 | Theo Donzé, là việc giảm số mẫu, cùng đợt hợp lý hoá sản xuất. | — | black: underline "Cette réorganisation de l'offre permet à Omega de… @80.94s / giấy gWhy: "giảm số mẫu + hợp lý hoá sản xuất → có lãi" (đen, A → B; theo Donzé) | thưa · 1 / in | e38 chỉ chứng minh vế "giảm số mẫu" ("réorganisation de l'offre", đứng ngay sau câu nói g… |
| 05-21 | 84.43 | Mình nghiêng về cách đọc đó hơn là câu chuyện chiếc Swatch cứ… | — | giấy gWhy: "nghiêng về: cắt mẫu" (đỏ) đặt cạnh "Swatch cứu ngành?" (đỏ, dấu hỏi) | thưa · 1 / ink | ý kiến thiếu "theo mình": câu nói "Mình nghiêng về cách đọc đó", ngôi thứ nhất nhưng khôn… |
| 05-22 | 88.85 | Mình chỉ có một hãng và một nguồn, lại không tách được hai vi… | — | giấy gLimit: "1 hãng · 1 nguồn" + "cùng năm ≠ vì cắt" (đỏ, lời rào đón; chưa phải… | thưa · 0 (dọn e38) / ink |  |
| 05-23 | 97.79 | Với các hãng khác như Tissot hay Longines, mình không tìm đượ… | e10 @97.83s | black: circle biển "TISSOT" (có logo chữ thập đỏ) trên nóc toà nh… @98.43s / giấy gLimit: "Tissot · Longines: chưa có số" (đỏ, lời rào đón) | thưa · 1 / in | e10 ảnh 2011 (nhãn tay "không phải xưởng thập niên 1980"), chỉ nêu tên Tissot; câu nói về… |
| 05-24 | 103.12 | Nhưng theo mình, trường hợp Omega cho thấy cắt bớt có thể qua… | — | giấy gLesson: "cắt bớt: có thể quan trọng hơn tưởng" (đỏ, ý của mình) | thưa · 0 (dọn e10) / out |  |
| 05-25 | 108.61 | Theo mình, nếu chỉ rút một điều: trước khi nghĩ đến món mới,… | — | giấy gLesson: "trước món mới → bỏ món cũ nào?" (đỏ, khung bài học, nét mượt) | thưa · 0 / ink |  |
| 05-26 | 114.05 | Còn bạn thì sao? | — | — | thưa · 0 / hold |  |
| 05-27 | 115.47 | Trong chỗ bạn làm, món nào đang được giữ chỉ vì đã quen? | — | giấy gYou: "món nào giữ chỉ vì quen?" (đỏ, câu hỏi gửi người xem) | thưa · 0 / ink | ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 5), không phải nhận định; bỏ qua… |

## Nhóm nét vẽ trên giấy (R6.1)

Chỉ keyword và quan hệ, không chép lại lời; số và năm đều có trong claim của câu; không có sơ đồ nào dựa vào số không có nguồn nên không cần nhãn "hình phác". Không vẽ đồng hồ (ảnh đồng hồ duy nhất là e53 thật).

| nhóm | câu | vẽ gì | màu |
|---|---|---|---|
| gCut | 05-2…05-6 | "CẮT" đậm (05-2, 05-3); "1.600 → 284" (05-5); "< 1/5" (05-6) | đen |
| gHub | 05-10…05-14 | mốc 1985 / 1986 (05-10); "Longines → ETA" cạnh "Omega → ETA" (05-11); "ETA → bán máy → hãng khác" (05-12); "1986: ≈ 18% doanh thu", "≈ xuất khẩu phi kim loại" (05-13); "gom máy = doanh thu thật" (05-14) | đen; 05-14 đỏ |
| gYear | 05-16 | "nguồn A: 1985" ≠ "nguồn B: 1986" | đen |
| gHayek | 05-17…05-18 | "Hayek ký cắt mẫu?"; "chưa có nguồn nào nói vậy" | đỏ |
| gWhy | 05-19…05-21 | "vì sao có lãi?"; "giảm số mẫu + hợp lý hoá sản xuất → có lãi"; "nghiêng về: cắt mẫu" vs "Swatch cứu ngành?" | đỏ / đen (05-20) |
| gLimit | 05-22…05-23 | "1 hãng · 1 nguồn", "cùng năm ≠ vì cắt"; "Tissot · Longines: chưa có số" | đỏ |
| gLesson | 05-24…05-25 | "cắt bớt: có thể quan trọng hơn tưởng"; "trước món mới → bỏ món cũ nào?" | đỏ |
| gYou | 05-27 | "món nào giữ chỉ vì quen?" | đỏ |

Dọn ảnh trước khi vẽ cần chỗ rộng (R6.1.7): 05-13 (bàn trống cho 18%), 05-19, 05-22, 05-24.

## Phủ ảnh

- Câu có ảnh mới rơi xuống: **7/27** (05-1, 05-9, 05-11, 05-15, 05-16, 05-19, 05-23).
- Câu có ảnh trên bàn: 20/27; câu bàn trống: 7 (05-13, 05-14, 05-22, 05-24, 05-25, 05-26, 05-27).
- Câu có nét trên ảnh: 10; câu có nét vẽ trên giấy: 20; câu không có nét nào (đúng ra là chuyển ý ngắn): 05-26 (~1 s).
- Dải dài nhất không có ảnh mới rơi: **7 câu** (05-2…05-8, ~16 s). Dải liền 05-10…05-14 chỉ rơi 05-11 (e18); 05-12…05-14 (~16 s) chỉ có mực trên giấy, vì không có trang nào chứng minh c43 (xem cờ 05-12, 05-13).
- Câu `fact` không có ảnh chứng minh: 05-2, 05-3, 05-6, 05-10, 05-12, 05-13, 05-18, 05-22 (8 câu). Phần lớn do thiếu trang tài liệu, không phải do bỏ sót: xem Cờ `thiếu ảnh`.

## Cờ

**Chung cho chương**
- `lệch số câu`: script-trace.md 34 hàng (17 dòng) / kịch bản 27 câu (14 dòng) / `voice-parts/` chưa có. Không căn được từng câu; `trace_row` trống.
- `ước lượng thời điểm`: mọi `start`, `dur`, `keyword_est` là ước lượng; không có voice-parts. Nét mực hiện ở ≤ từ khoá − 0,15 s theo ước lượng, phải căn lại bằng `tools/align` sau khi có giọng.
- Không có ảnh nào mức rủi ro bản quyền cao. e38, e39, e46 trung bình (trích tài liệu, trang web), e53 trung bình (ảnh đồng hồ do người đăng chụp, không nêu rõ bản gốc), e07, e09, e10, e18 thấp.

**Theo câu**
- **05-1**: e53 là ảnh minh hoạ một chiếc Omega quartz (Constellation, "đầu thập niên 1980" chỉ có trong tên file Commons, ảnh chụp 2025): nhãn tay "minh hoạ" hiện cùng lúc ảnh rơi, lời không nói nhãn (R12.7); không chứng minh số mẫu, ảnh nhỏ 624×1051 có bàn tay người cầm, đừng zoom sát, rủi ro trung bình
- **05-1**: ảnh đồng hồ e53 không nằm trong trace (trace lỗi thời); lấy từ evidence.md (e49–e53 thu cho cảnh "khoảng 1.600 mẫu"): chủ kênh xác nhận chọn e53 hay e49/e50/e51
- **05-9**: e09 ảnh 2022 (cánh kính là công trình sau), e07 ảnh 2009: nhãn tay "không phải xưởng thập niên 1980" hiện cùng lúc ảnh rơi
- **05-9**: ảnh chỉ nêu tên Omega và ETA, không chứng minh việc chuyển bộ máy (c45) hay "cùng tập đoàn" (c41); chưa có trang Donzé cho hai ý này
- **05-10**: thiếu ảnh: c45 (ngừng làm bộ máy 1985, 190/545 nhân viên sang ETA 1986) không có trang nào trong evidence.md, nguồn gốc là Journal de Genève 12.11.1985 chưa mở được; câu giữ e09, e07 trên bàn, giấy mực thay chỗ; lời nói "một phần", không nói 190/545. Đóng bằng: thu trang Donzé 2011 chứa c45
- **05-11**: e18 là ảnh 1925 (public domain), nhãn tay "ảnh 1925"; chỉ nêu tên Longines, không chứng minh c41 (ETA quản sản xuất Longines từ 1984, làm máy từ 1986): thiếu trang Donzé cho c41 (lời không nói mốc năm; ảnh purpose "ảnh", không có chữ để pick, không nét trên ảnh)
- **05-11**: câu nói "cùng tập đoàn" (Omega, ETA, Longines): không có trang nào trong evidence.md nói ba hãng cùng nhóm; e30 (ba khối) không nêu tên hãng. Nên honesty-check chốt c41/c13 trước khi dựng
- **05-12**: thiếu ảnh: c43 (ETA bán bộ máy cho hãng khác) không có trang trong evidence.md; ảnh e07 vẫn trên bàn; giấy mực thay chỗ
- **05-13**: thiếu ảnh: không trang nào trong evidence.md chứng minh 326 triệu / 17,9% (c43). e36 (trace cũ gán cho câu này) chỉ có 13,4 triệu (1980), 225,9 triệu (1985), 798,7 triệu (1993) của mục phi kim loại, không có 1986 và không có 17,9%; kế hoạch không rơi e36 ở đây. Đóng bằng: thu trang Donzé 2011 chứa "326 millions"/"17,9%" (review viewer cũng đã đòi)
- **05-15**: e46 tiếng Đức, 672×105 px (nhỏ, phóng ~1,6× lên 1080): nét kèm gloss; chữ có thể mềm ở 9:16, nên kiểm trên điện thoại
- **05-15**: "do ngân hàng thuê": e46 chỉ chứng minh "cố vấn cho ngân hàng"; "ngân hàng thuê" chỉ có ở SRF (c07/c32 ghi nên dẫn "theo SRF" khi nói lên lời) mà câu không dẫn SRF: honesty-check xem có cần thêm
- **05-15**: claim c17 không có trong script-trace.md (trace lỗi thời)
- **05-16**: thiếu ảnh: phía "một chín tám lăm" là trang lịch sử của hãng (c19), không có trong evidence.md; ảnh e39 chỉ chứng minh phía 1986; giấy mực kéo hai năm lại thành A ≠ B
- **05-16**: claims c18, c19 không có trong script-trace.md (trace lỗi thời)
- **05-16**: e39 là tiếng Pháp, nét kèm gloss; câu "dépouille de leurs archaïsmes" là lời khen, không pick
- **05-18**: câu giới hạn nguồn (không claim): thiếu "theo mình" không áp dụng vì là kind fact; nếu chủ kênh muốn coi là ý kiến, đổi kind và mực
- **05-19**: e38 rơi lại một câu trước câu dùng nó (05-20), được phép (sớm tối đa một câu)
- **05-20**: e38 chỉ chứng minh vế "giảm số mẫu" ("réorganisation de l'offre", đứng ngay sau câu nói giảm mẫu); vế "hợp lý hoá sản xuất" (c46 trích Journal de Genève 24.10.1987) không có trên ảnh nào trong evidence.md: thiếu trang cho vế này, giấy mực viết cả hai vế như lời nói
- **05-20**: e38 còn hiện "En octobre 1987… une centaine de modèles" (khoảng 100 mẫu) ngay cạnh vùng pick; câu không nói, nét không chạm vào dòng ấy
- **05-21**: ý kiến thiếu "theo mình": câu nói "Mình nghiêng về cách đọc đó", ngôi thứ nhất nhưng không đúng cụm "theo mình"; chủ kênh quyết giữ hay thêm "theo mình" (đóng bằng sửa kịch bản)
- **05-23**: e10 ảnh 2011 (nhãn tay "không phải xưởng thập niên 1980"), chỉ nêu tên Tissot; câu nói về cái không tìm được, ảnh không chứng minh gì; Longines không rơi ảnh mới (e18 đã dùng ở 05-11)
- **05-27**: ý kiến thiếu "theo mình": câu hỏi gửi người xem (R5 loại 5), không phải nhận định; bỏ qua nếu chủ kênh đồng ý

## Cần người xem

1. **Trace lỗi thời (chặn duyệt):** `script-trace.md` còn bản 17 dòng / 34 hàng, kịch bản nay 14 dòng / 27 câu; cột `ảnh đồng hồ` còn e42–e44 (đã bỏ). Cần chạy lại bước trace (không thuộc bước này) rồi căn `trace_row`; `check_plan.py` sẽ báo lỗi số hàng cho đến lúc đó.
2. **Ảnh đồng hồ:** R12.7 muốn ≥ 1 ảnh đồng hồ thật mỗi chương. Kế hoạch dùng **e53** (Omega Constellation quartz, `minh hoạ`) ở 05-1 cho "khoảng 1.600 mẫu", rời bàn ở 05-9. Ảnh này không chứng minh số mẫu và không phải mẫu bị cắt; Omega đời 1980 rõ năm không có. Chủ kênh chọn: giữ e53, đổi sang e49/e50/e51 (cũng 1970–đầu 80, minh hoạ), hoặc không dùng ảnh đồng hồ (bàn chỉ còn e38 ở 05-1).
3. **Thiếu trang chứng cứ (đóng bằng `channel-evidence-review`):** (a) 326 triệu / 17,9% (05-13), e36 không chứa; (b) c45 ngừng làm bộ máy 1985, 190/545 nhân viên (05-10); (c) c41 Longines, ETA quản sản xuất 1984 / làm máy 1986 (05-11); (d) vế "hợp lý hoá sản xuất" của c46 (05-20); (e) trang lịch sử của hãng ghi 1985 (05-16); (f) trang nói Omega, ETA, Longines cùng một tập đoàn (05-9, 05-11).
4. **Bàn thưa cả chương (chủ ý):** nhiều nhất 2 ảnh trên bàn, vì chương nói về bỏ bớt. Nếu chủ kênh muốn có một cảnh đầy ("gom máy về ETA" ở 05-9…05-11: giữ e38, e53 + e09, e07, e18 trên bàn, mờ phía sau), nói để đổi `clear` ở 05-9.
5. **05-15 "do ngân hàng thuê":** e46 chỉ nói cố vấn cho ngân hàng; "thuê" chỉ có ở SRF mà câu không dẫn SRF. Honesty-check xem có cần "theo SRF".
6. **05-21 "Mình nghiêng về…"** không có cụm "theo mình" (R2/R6). Giữ hay sửa kịch bản.
7. **05-17 và 05-19 là câu hỏi** (kind `transition`, không có claim); 05-22 và 05-18 là câu giới hạn nguồn (kind `fact`). Nếu chủ kênh muốn coi 05-22 là ý kiến, mực đã đỏ, chỉ đổi `kind`.
8. **e46 chỉ 672×105 px** (phóng ~1,6×), chưa kiểm ở khung điện thoại thật; e38 (1288×223) và e39 đọc được. Kiểm 9:16 trước khi render.
9. Không có ảnh Hayek 1982–86 (chỉ e01, e02 chụp 1993): kế hoạch không dùng chân dung; 05-15…05-18 chỉ có trang e46, e39.
10. **Độ dài ước 118,6 s (~2,0 phút)**, dưới mức tham chiếu 3–5 phút của R10.2/R12 (405 chữ; review viewer đã ghi chương trọn một nhịp, không tính là lỗi). Số thật chỉ biết sau khi render giọng.

## Còn mở

- Giọng: chạy `render_voice.py` để có `voice-parts/` (27 file) và `voice.mp3`, rồi cập nhật thời điểm.
- Căn từ (`tools/align`), `script.en.txt`, builder (render): chưa làm.
- Kế hoạch chưa được chủ kênh duyệt; một agent khác review (R11.1).
