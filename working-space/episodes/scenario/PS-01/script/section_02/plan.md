# PS-01 — chương 02 — kế hoạch dựng (video plan)

> Trạng thái: **bản nháp sau review lần 1 (`evaluation/plan_review.md`, đã xử lý A1–A9, B, C), chưa duyệt (G-gate)**. Agent lập: Claude (Sonnet 5.5); review: agent khác (R11.1). Kịch bản đổi ngày 2026-12-15 theo quyết định chủ kênh (02-3 "Theo SRF,", 02-4/02-5 phân loại Eiger/Jungfrau/Mönch, 02-8, 02-14, 02-18); `script-trace.md` đã căn lại 27 dòng theo 27 câu.
> **Chưa có `voice-parts/` và `voice.mp3`**: mọi thời điểm dưới đây là ước lượng theo số ký tự (0,05617 s/ký tự, hệ số rút từ chương 01), `audio.stale = true` ở mọi câu. Phải render lại giọng (27 file) rồi căn từ bằng `tools/align` trước khi dựng. Video không có phụ đề (R8.2); trường `en` không dùng.

## Chương 02 — Interlaken và ba cái tên núi

**Nhịp:** cuộc họp kín tháng 1/1983 (theo SRF) chọn "Mönch" (hợp nhất), Hayek đề xuất theo Donzé, đại hội cổ đông 29/6/1983, ai trả giá (cổ đông cũ mất 90%, liên bang chỉ còn 0,2% nếu không góp thêm), câu hỏi công bằng gửi người xem, câu treo sang chương 3 (ai làm ra chiếc Swatch).
**Cảm xúc:** curious → steady → serious (cái giá) → clear (lời chính phủ) → curious (câu hỏi) → quiet. Bàn có ảnh nguồn ở cả phần họp kín (e15, e45, e54), dọn khi sang Donzé và Fedlex, đầy nhất ở 02-20 (4 ảnh, vừa), dọn sạch cho câu hỏi người xem, gọn ở cuối.

27 câu (tách như `render_voice.py`, bỏ tiền tố `Narrator: [tag]`). Ước lượng tổng **103.0 s** (chương ngắn: 356 chữ, dưới sàn 420 chữ mà review.md đã ghi). Đoạn dựng (ước lượng, cắt ở ranh giới câu): 02-1…02-14 (0.0–57.0 s, họp kín và đổi nợ thành vốn), 02-15…02-27 (57.52–103.0 s, ai trả giá và câu hỏi).

**Quy ước bàn:** như chương 01. Mỗi câu trong JSON có `lands` (ảnh rơi, thời điểm; ảnh thứ hai cùng câu rơi sau 0,7 s), `clear` (ảnh rời bàn, `how: fade`, đầu câu), `desk` (ảnh trên bàn sau các sự kiện đó), `focus` (ảnh sắc nét, R6), `sfx` `{sound, at}`, và mỗi nét có `gloss` (nghĩa tiếng Việt của cụm được khoanh, vì mọi trang ở đây là tiếng Pháp, Đức hoặc Anh). `density` suy ra từ số ảnh trên bàn: ≤2 thưa, 3–4 vừa, 5–6 đầy, ≥7 chồng. Nhóm mực trên giấy khai ở `ink_plan` (id, vẽ gì, `from`, `until` = câu đầu và câu cuối nhóm còn trên giấy); toạ độ và thời điểm từng nét do bước render viết. Chương này không có ảnh đồng hồ.

| câu | thời điểm ước (s) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ (đầu tiên; đủ ở mục Cờ) |
|---|---|---|---|---|---|---|
| 02-1 | 0.0 | Cuộc họp tháng Một năm một chín tám ba ấy di… | e15 @0.0s | black: circle chữ vàng "VICTORIA" trên bảng mặt tiền @3.28s | thưa · 1 / in | nhãn tay "ảnh 2011, không phải cuộc họp" phải hiện cùng lúc ảnh rơi (evidence.md: không có ảnh cuộc họp) |
| 02-2 | 6.14 | Theo SRF, trong phòng có ít nhất hai nhà ngâ… | e45 @6.14s | black: underline "Generaldirektor beim Bankverein" @7.39s / black: underline "Generaldirektor der Schweizerischen Bankgesellschaft" @7.84s | thưa · 2 / in | e45 là trang SRF tiếng Đức: ảnh chứng minh "hai tổng giám đốc ngân hàng họp ở Interlaken tháng 1/1983", không nói họ có mặt cả ở đó vì lý do gì; hai nét mực kèm gloss tiếng Việt |
| 02-3 | 9.52 | Theo SRF, trên bàn là ba kịch bản, tên mã Ei… | e54 @9.52s | black: underline "drei Szenarien, um die Uhrenindustrie zu retten, alle unter Codenamen" @10.15s | thưa · 2 (dọn e15) / in | e54 tiếng Đức; câu đã thêm "Theo SRF," (A4) |
| 02-4 | 13.81 | Eiger là giải pháp nhỏ, còn Jungfrau và Mönc… | — | black: underline "«Eiger» für eine Mini-Lösung, «Jungfrau» und «Mönch» für die Maxi-Lösung" @13.81s | thưa · 2 / hold | câu mới theo quyết định chủ kênh (A9): phân loại nhỏ/lớn lấy từ SRF |
| 02-5 | 17.87 | Chi tiết hơn thì mình không có. | — | giấy gMount: "?" dưới Eiger và Jungfrau + "chi tiết: mình không có" (đỏ: lời của người kể) | thưa · 2 / hold | câu nói giới hạn tư liệu: không có ảnh nào để chứng minh, chỉ có mực trên giấy |
| 02-6 | 20.13 | Mönch, tiếng Đức nghĩa là thầy tu. | — | black: circle «Mönch» @20.13s | thưa · 2 / hold | nghĩa "thầy tu" là nghĩa từ điển, không nằm trên trang SRF: ảnh chỉ chỉ ra chữ «Mönch» |
| 02-7 | 22.56 | Khẩu hiệu của nó: tất cả dưới một chiếc áo t… | — | black: underline «Alles unter einer Kutte» @22.97s | thưa · 2 / hold | khẩu hiệu là câu của Frehner theo SRF ("wie Walter Frehner sagt") |
| 02-8 | 25.94 | Phương án Mönch là hợp nhất hai nhóm ấy thàn… | — | black: underline "Fusion der beiden Unternehmen SSIH @26.41s | thưa · 2 / hold | câu mới theo quyết định chủ kênh (A3): "Phương án Mönch là hợp nhất…" |
| 02-9 | 29.28 | Theo SRF, họ chọn phương án này. | — | black: circle "Schliesslich entscheiden sie sich für «Mönch»" @29.41s | thưa · 2 / hold |  |
| 02-10 | 31.6 | Theo sử gia Pierre-Yves Donzé, chính nhà tư… | e55 @31.6s | black: underline "Nicolas G. Hayek, who proposed merging the two biggest watch groups" @33.69s | thưa · 1 (dọn e45, e54) / in | e55 tiếng Anh; ảnh nói Hayek "đề xuất", không nói ai quyết và không nói thứ tự so với cuộc họp |
| 02-11 | 37.06 | Ý ấy có trước hay sau cuộc họp thì chưa rõ. | — | giấy gHayek: vạch thời gian: mốc "họp 1/1983" (đen); "ý của Hayek: trước ? sau ?" và "chưa rõ" (đỏ, lời rào đón) | thưa · 1 / hold | câu nói giới hạn tư liệu: không có ảnh nào chứng minh thứ tự, chỉ có mực trên giấy |
| 02-12 | 40.0 | Ngày hai mươi chín tháng Sáu năm một chín tá… | e23 @40.0s | black: circle "le 29 juin 1983" @40.47s / black: underline "sa fusion avec la Société suisse pour l'industrie horlogère SA @45.86s | thưa · 1 (dọn e55) / in | ảnh nói "la société" = ASUAG; lời nói "nhóm Longines" (tên gọi của kênh từ chương 1) |
| 02-13 | 48.33 | Ngân hàng xoá một phần nợ. | e56 @48.33s | black: underline "Les banques renoncent à leurs créances" @48.33s | thưa · 2 / in | câu mới của review (A7): ảnh e56 thu mới; con số 30 triệu nằm trên ảnh nhưng lời không nói |
| 02-14 | 50.32 | Gần bốn trăm triệu franc nợ nữa được đổi thà… | e28 @50.32s | black: circle "392,5 autres millions par imputation de créances" @50.32s / giấy gDebt: "nợ → cổ phần", "ngân hàng = chủ một phần" (đen) | vừa · 3 / in | "gần bốn trăm triệu" = làm tròn 392,5; chỉ khoanh 392,5, không khoanh "400 millions" (nền vốn mới, số khác) |
| 02-15 | 57.52 | Nhưng ai trả giá? | — | — | thưa · 0 (dọn e23, e56, e28) / out |  |
| 02-16 | 58.99 | Cổ đông cũ của nhóm Longines mất chín phần m… | e27 @58.99s | black: circle "de 90 pour cent de sa valeur ou de 67,5 millions de francs" @60.24s | thưa · 1 / in | khoảnh khắc then chốt của chương: tick duy nhất |
| 02-17 | 62.43 | Chính phủ liên bang cũng chịu. | — | — | thưa · 1 / hold | câu chuyển ngắn (~1,6 s), không nét |
| 02-18 | 64.64 | Nhà nước đã góp sáu triệu franc vào đó. | e21 @64.64s | black: circle "6 millions de francs" @64.94s | thưa · 2 / in | ảnh e21 có năm 1931 nhưng lời không nói năm; chỉ khoanh số |
| 02-19 | 67.36 | Sau hợp nhất, nếu liên bang không góp thêm,… | e57 @67.36s | black: underline "si la Confédération continuait de s'abstenir de souscrire" @68.33s / black: circle "0,2 pour cent du capi-tal-actions" @70.53s | vừa · 3 / in | câu giữ nguyên (A2): vế điều kiện nằm trên trang 980 (e57); e22 (cùng văn bản, trang khác) không dùng vì nó nói quá khứ |
| 02-20 | 74.23 | Chính phủ nhận là có rủi ro, nhưng gọi vụ hợ… | e31 @74.23s | black: circle "probablement la seule issue" @77.23s / black: underline "une chance de sauver l'industrie horlogère suisse" @79.92s | vừa · 4 / in | câu của Hội đồng Liên bang (e31), không phải của ban lãnh đạo; không dùng e29 |
| 02-21 | 83.29 | Nhưng câu hỏi vẫn là thật. | — | — | thưa · 0 (dọn e27, e21, e57, e31) / out | dọn bàn cho câu hỏi người xem; ~1,5 s không nét, chấp nhận (câu chuyển ngắn) |
| 02-22 | 85.27 | Xoá chín mươi phần trăm vốn cổ đông cũ để, n… | — | giấy gFair: "xoá 90% vốn cổ đông cũ" → "cứu cả ngành" (đen); "công bằng?" (đỏ, câu hỏi gửi người xem); hai cột "ngân hàng: nợ → vốn" | "cổ đông cũ: mất" (đen); "bạn nghĩ sao?" (đỏ) | thưa · 0 / ink | câu hỏi gửi người xem (loại 3), kind transition theo trace mới (A1); tiền đề c10, c11 đã nói ở trên; không có lập trường của kênh (chưa chốt) |
| 02-23 | 91.13 | Ngân hàng đã đổi nợ thành vốn, còn cổ đông c… | — | — | thưa · 0 / ink | thiếu ảnh: câu nói lại, nguồn đã nằm ở 02-14 và 02-16; bàn trống có chủ ý |
| 02-24 | 94.97 | Bạn nghĩ sao? | — | — | thưa · 0 / ink |  |
| 02-25 | 96.22 | Hai nhóm đã thành một. | — | giấy gOne: hai khung nhỏ "Longines" + "Omega" nhập thành một khung (đen); nhãn "tập đoàn hợp nhất" (đỏ: quy ước gọi tên của người kể) | thưa · 0 / ink | thiếu ảnh: câu nói lại; ba khối của c13 (e30) thuộc bản kịch bản cũ, câu hiện tại không nói |
| 02-26 | 97.98 | Từ đây mình gọi nó là tập đoàn hợp nhất. | — | — | thưa · 0 / ink |  |
| 02-27 | 100.75 | Ai làm ra chiếc Swatch, và ai nhận công? | — | giấy gWho: chữ "Swatch" (đen) + "ai làm ra?" "ai nhận công?" (đỏ, câu hỏi gửi người xem); không vẽ đồng hồ | thưa · 0 / ink | chương không có ảnh đồng hồ (R12.7): lời chưa nói "cùng mẫu"; trace cũ có e05, e06 cho câu này, không dùng |

### Phủ ảnh
- Câu có ảnh mới rơi xuống: **11/27** (02-1, 02-2, 02-3, 02-10, 02-12, 02-13, 02-14, 02-16, 02-18, 02-19, 02-20). 16 câu không có ảnh mới (nhưng 02-4…02-9, 02-11, 02-17 vẫn có ảnh trên bàn).
- 11 ảnh dùng: e15, e21, e23, e27, e28, e31, e45, e54, e55, e56, e57. Chương **không có ảnh đồng hồ nào** (xem Cần người xem 2).
- **Hook:** ảnh đầu rơi ở 0 s (e15), ảnh thứ hai ở 6.14 s (e45), ảnh thứ ba ở 9.52 s (e54). Chuỗi dài nhất không ảnh mới là **02-4…02-9** (6 câu, ~17.8 s) nhưng e54 nằm trên bàn và các nét mực chỉ vào đoạn SRF; sau đó **02-21…02-27** (~19.7 s) bàn trống có chủ ý (câu hỏi người xem), chỉ mực trên giấy.
- Ảnh e22 (Fedlex, 600 000 franc / 8%) không dùng: câu 02-19 dùng e57 (trang 980 có vế điều kiện).

### Nét nhóm mực trên giấy (R6.1)
| nhóm | câu (from→until) | vẽ gì |
|---|---|---|
| gMount | 02-5→02-6 | "?" dưới Eiger và Jungfrau + "chi tiết: mình không có" (đỏ: lời của người kể) |
| gHayek | 02-11→02-11 | vạch thời gian: mốc "họp 1/1983" (đen); "ý của Hayek: trước ? sau ?" và "chưa rõ" (đỏ, lời rào đón) |
| gDebt | 02-14→02-14 | "nợ → cổ phần", "ngân hàng = chủ một phần" (đen) |
| gFair | 02-22→02-24 | "xoá 90% vốn cổ đông cũ" → "cứu cả ngành" (đen); "công bằng?" (đỏ, câu hỏi gửi người xem); hai cột "ngân hàng: nợ → vốn" | "cổ đông cũ: mất" (đen); "bạn nghĩ sao?" (đỏ) |
| gOne | 02-25→02-26 | hai khung nhỏ "Longines" + "Omega" nhập thành một khung (đen); nhãn "tập đoàn hợp nhất" (đỏ: quy ước gọi tên của người kể) |
| gWho | 02-27→02-27 | chữ "Swatch" (đen) + "ai làm ra?" "ai nhận công?" (đỏ, câu hỏi gửi người xem); không vẽ đồng hồ |

### Mực trên ảnh
Nét mực: 20 (đều đen: 20 đen, 0 đỏ). Không có câu `opinion` nên không có nét đỏ trên ảnh; hai câu hỏi gửi người xem (02-22, 02-24) là `transition` theo trace mới. Mọi nét có `gloss` và `target` là chữ đọc được trên ảnh (đã mở e15, e21, e23, e27, e28, e31, e45, e54, e55, e56, e57).

### Cờ
- **02-1**: nhãn tay "ảnh 2011, không phải cuộc họp" phải hiện cùng lúc ảnh rơi (evidence.md: không có ảnh cuộc họp)
- **02-2**: e45 là trang SRF tiếng Đức: ảnh chứng minh "hai tổng giám đốc ngân hàng họp ở Interlaken tháng 1/1983", không nói họ có mặt cả ở đó vì lý do gì; hai nét mực kèm gloss tiếng Việt
- **02-2**: thêm sau review (A5): trace chưa từng gán e45 cho câu này
- **02-3**: e54 tiếng Đức; câu đã thêm "Theo SRF," (A4)
- **02-4**: câu mới theo quyết định chủ kênh (A9): phân loại nhỏ/lớn lấy từ SRF
- **02-5**: câu nói giới hạn tư liệu: không có ảnh nào để chứng minh, chỉ có mực trên giấy
- **02-6**: nghĩa "thầy tu" là nghĩa từ điển, không nằm trên trang SRF: ảnh chỉ chỉ ra chữ «Mönch»
- **02-7**: khẩu hiệu là câu của Frehner theo SRF ("wie Walter Frehner sagt")
- **02-8**: câu mới theo quyết định chủ kênh (A3): "Phương án Mönch là hợp nhất…"
- **02-10**: e55 tiếng Anh; ảnh nói Hayek "đề xuất", không nói ai quyết và không nói thứ tự so với cuộc họp
- **02-11**: câu nói giới hạn tư liệu: không có ảnh nào chứng minh thứ tự, chỉ có mực trên giấy
- **02-12**: ảnh nói "la société" = ASUAG; lời nói "nhóm Longines" (tên gọi của kênh từ chương 1)
- **02-12**: ảnh rơi ở đầu câu mà ngày nằm ngay đầu câu: nét mực đầu chỉ cách ảnh rơi ~0,5 s
- **02-13**: câu mới của review (A7): ảnh e56 thu mới; con số 30 triệu nằm trên ảnh nhưng lời không nói
- **02-14**: "gần bốn trăm triệu" = làm tròn 392,5; chỉ khoanh 392,5, không khoanh "400 millions" (nền vốn mới, số khác)
- **02-14**: câu mới (A7): "nợ nữa" thay "nợ còn lại", đúng chữ "autres" trên ảnh
- **02-16**: khoảnh khắc then chốt của chương: tick duy nhất
- **02-17**: câu chuyển ngắn (~1,6 s), không nét
- **02-18**: ảnh e21 có năm 1931 nhưng lời không nói năm; chỉ khoanh số
- **02-18**: câu mới (A8): "đã góp"
- **02-19**: câu giữ nguyên (A2): vế điều kiện nằm trên trang 980 (e57); e22 (cùng văn bản, trang khác) không dùng vì nó nói quá khứ
- **02-20**: câu của Hội đồng Liên bang (e31), không phải của ban lãnh đạo; không dùng e29
- **02-21**: dọn bàn cho câu hỏi người xem; ~1,5 s không nét, chấp nhận (câu chuyển ngắn)
- **02-22**: câu hỏi gửi người xem (loại 3), kind transition theo trace mới (A1); tiền đề c10, c11 đã nói ở trên; không có lập trường của kênh (chưa chốt)
- **02-23**: thiếu ảnh: câu nói lại, nguồn đã nằm ở 02-14 và 02-16; bàn trống có chủ ý
- **02-25**: thiếu ảnh: câu nói lại; ba khối của c13 (e30) thuộc bản kịch bản cũ, câu hiện tại không nói
- **02-27**: chương không có ảnh đồng hồ (R12.7): lời chưa nói "cùng mẫu"; trace cũ có e05, e06 cho câu này, không dùng
- **toàn chương**: ước lượng thời điểm (chưa có voice-parts); `audio.stale` ở mọi câu.

### Cần người xem
1. **Voice:** render lại `voice-parts/` (27 file), rồi căn từ; các câu đổi chữ: 02-3, 02-4, 02-5 (mới), 02-8, 02-14, 02-18.
2. **Chương không có ảnh đồng hồ (R12.7).** Trace cũ có e05 (cùng mẫu) và e06 (minh hoạ) cho câu Swatch ở cuối, nhưng lời chưa nói "cùng mẫu"; muốn có ảnh đồng hồ thì thêm vế lời, chủ kênh quyết.
3. **02-22, 02-24 là câu hỏi gửi người xem**: trace kind `transition`, không đòi "theo mình"; không có lập trường của kênh (chưa chốt).
4. e15 (ảnh 2011) và e45/e54 (chụp trang web SRF) chưa chiếu lên điện thoại 9:16 thật.
5. e45, e54, e55 là ảnh trang chụp rủi ro `trung bình` (R9): crop ngắn để dẫn nguồn.

### Còn mở
Giọng (`voice-parts/`, `voice.mp3`), căn từ nét mực, toạ độ nét (`box`) và nhóm mực (render, `doodles.py`), người build. Plan chờ chủ kênh duyệt.
