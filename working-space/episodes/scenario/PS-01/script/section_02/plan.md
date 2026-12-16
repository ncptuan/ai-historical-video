# PS-01 — chương 02 — kế hoạch dựng (video plan)

> Trạng thái: **bản nháp sau review lần 1 (`evaluation/plan_review.md`, đã xử lý A1–A9, B, C), chưa duyệt (G-gate)**. Agent lập: Claude (Sonnet 5.5); review: agent khác (R11.1). Kịch bản đổi ngày 2026-12-15 theo quyết định chủ kênh (02-3 "Theo SRF,", 02-4/02-5 phân loại Eiger/Jungfrau/Mönch, 02-8, 02-14, 02-18); `script-trace.md` đã căn lại 27 dòng theo 27 câu.
> **Cập nhật 2026-12-16:** chủ kênh đã review và sửa kịch bản (26 câu). `voice-parts/` và `voice.mp3` (105.60 s) đã dựng lại; thời điểm trong bảng lấy từ độ dài thật của từng câu và căn từ bằng `tools/align`. Câu đổi số/chữ so với bản trước: 02-1 (bỏ cuộc họp tháng Một, nay nói khủng hoảng hai nhóm), 02-2 (nay có khách sạn Victoria-Jungfrau và các nhà ngân hàng), 02-3…02-9, 02-21 (bỏ câu 'Nhưng câu hỏi vẫn là thật'), 02-24 (gộp 'Hai nhóm đã thành một' và 'Từ đây mình gọi…'), 02-25/02-26 (tách câu Swatch thành hai). Video không có phụ đề (R8.2); trường `en` không dùng.

## Chương 02 — Interlaken và ba cái tên núi

**Nhịp:** cuộc họp kín tháng 1/1983 (theo SRF) chọn "Mönch" (hợp nhất), Hayek đề xuất theo Donzé, đại hội cổ đông 29/6/1983, ai trả giá (cổ đông cũ mất 90%, liên bang chỉ còn 0,2% nếu không góp thêm), câu hỏi công bằng gửi người xem, câu treo sang chương 3 (ai làm ra chiếc Swatch).
**Cảm xúc:** curious → steady → serious (cái giá) → clear (lời chính phủ) → curious (câu hỏi) → quiet. Bàn có ảnh nguồn ở cả phần họp kín (e15, e45, e54), dọn khi sang Donzé và Fedlex, đầy nhất ở 02-20 (4 ảnh, vừa), dọn sạch cho câu hỏi người xem, gọn ở cuối.

26 câu (tách như `render_voice.py`, bỏ tiền tố `Narrator: [tag]`). Tổng **105.58 s** (đo thật). Hai đoạn dựng: 02-1…02-13 (0.0–54.78 s, họp kín và đại hội cổ đông), 02-14…02-26 (55.30–105.58 s, đổi nợ thành vốn, ai trả giá và câu hỏi).

**Quy ước bàn:** như chương 01. Mỗi câu trong JSON có `lands` (ảnh rơi, thời điểm; ảnh thứ hai cùng câu rơi sau 0,7 s), `clear` (ảnh rời bàn, `how: fade`, đầu câu), `desk` (ảnh trên bàn sau các sự kiện đó), `focus` (ảnh sắc nét, R6), `sfx` `{sound, at}`, và mỗi nét có `gloss` (nghĩa tiếng Việt của cụm được khoanh, vì mọi trang ở đây là tiếng Pháp, Đức hoặc Anh). `density` suy ra từ số ảnh trên bàn: ≤2 thưa, 3–4 vừa, 5–6 đầy, ≥7 chồng. Nhóm mực trên giấy khai ở `ink_plan` (id, vẽ gì, `from`, `until` = câu đầu và câu cuối nhóm còn trên giấy); toạ độ và thời điểm từng nét do bước render viết. Chương này không có ảnh đồng hồ.

| câu | thời điểm (s) | lời | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ (đầu tiên; đủ ở mục Cờ) |
|---|---|---|---|---|---|---|
| 02-1 | 0.0 | Hai tập đoàn đồng hồ lớn nhất Thụy Sĩ, nhóm Omega và nhóm Longines, đang lâm vào khủng hoảng. | e15 @0.0s | — | thưa · 1 / in | nhãn tay "ảnh 2011, không phải cuộc họp" phải hiện cùng lúc ảnh rơi (evidence.md: không có ảnh cuộc họp) |
| 02-2 | 5.99 | Tháng Một năm một chín tám ba, trong khách sạn sang Victoria-Jungfrau ở Interlaken, các nhà ngân hàng ngồi lại tính đường ra. | e45 @5.99s | black: circle chữ vàng "VICTORIA" trên bảng mặt tiền (góc trên trái; bên phải là "GR @8.11s / black: underline "Generaldirektor beim Bankverein" (dòng 1) @10.47s / black: underline "Generaldirektor der Schweizerischen Bankgesellschaft" (dòng 2-3) @10.81s | thưa · 2 / in | e45 là trang SRF tiếng Đức: ảnh chứng minh "hai tổng giám đốc ngân hàng họp ở Interlaken tháng 1/1983", không nói họ có mặt cả ở đó vì lý do gì; hai nét mực kèm gloss tiếng Việt |
| 02-3 | 13.19 | Trên bàn là ba phương án, tên mã Eiger, Jungfrau và Mönch. | e54 @13.19s | black: underline "drei Szenarien, um die Uhrenindustrie zu retten, alle unter Codenamen @13.45s | thưa · 2 (dọn e15) / in | e54 tiếng Đức; câu đã thêm "Theo SRF," (A4) |
| 02-4 | 17.56 | Eiger là giải pháp nhỏ, còn Jungfrau và Mönch là giải pháp lớn. | — | black: underline "«Eiger» für eine Mini-Lösung, «Jungfrau» und «Mönch» für die Maxi-Lös @17.86s | thưa · 2 / hold | câu mới theo quyết định chủ kênh (A9): phân loại nhỏ/lớn lấy từ SRF |
| 02-5 | 21.98 | Chi tiết hơn thì mình không có. | — | giấy gMount: "?" dưới Eiger và Jungfrau + "chi tiết: mình không có" (đỏ: lời của người kể) | thưa · 2 / hold | câu nói giới hạn tư liệu: không có ảnh nào để chứng minh, chỉ có mực trên giấy |
| 02-6 | 24.17 | Mönch, tiếng Đức nghĩa là thầy tu. | — | giấy gMount: "Mönch = thầy tu" (đen) (không khoanh trên e54: tiếng Đức, chủ kênh bỏ) | thưa · 2 / ink | nghĩa "thầy tu" là nghĩa từ điển, không nằm trên trang SRF: ảnh chỉ chỉ ra chữ «Mönch» |
| 02-7 | 26.75 | Khẩu hiệu của nó: tất cả dưới một chiếc áo thầy tu. | — | giấy gMount: "khẩu hiệu: tất cả dưới một chiếc áo thầy tu" (đen) (không khoanh trên e54: tiếng Đức, chủ kênh bỏ) | thưa · 2 / ink | khẩu hiệu là câu của Frehner theo SRF ("wie Walter Frehner sagt") |
| 02-8 | 30.2 | Mönch là hợp nhất nhóm Omega và nhóm Longines thành một. | — | giấy gMount: "Mönch = hợp nhất", "Omega + Longines → một" (đen) (không khoanh trên e54: tiếng Đức, chủ kênh bỏ) | thưa · 2 / ink | câu mới theo quyết định chủ kênh (A3): "Phương án Mönch là hợp nhất…" |
| 02-9 | 33.86 | Theo SRF, các nhà ngân hàng chọn Mönch. | — | giấy gMount: khung "ngân hàng chọn Mönch" (đen) (không khoanh trên e54: tiếng Đức, chủ kênh bỏ) | thưa · 2 / ink | căn từ ASR (mlx-whisper) |
| 02-10 | 36.9 | Theo sử gia Pierre-Yves Donzé, chính nhà tư vấn Nicolas Hayek là người đề xuất hợp nhất. | e55 @36.9s | black: underline "Nicolas G. Hayek, who proposed merging the two biggest watch groups"  @39.52s | thưa · 1 (dọn e45, e54) / in | e55 tiếng Anh; ảnh nói Hayek "đề xuất", không nói ai quyết và không nói thứ tự so với cuộc họp |
| 02-11 | 42.63 | Ý ấy có trước hay sau cuộc họp thì chưa rõ. | — | giấy gHayek: vạch thời gian: mốc "họp 1/1983" (đen); "ý của Hayek: trước ? sau ?" và "chưa rõ" (đỏ, lời rào đón) | thưa · 1 / hold | câu nói giới hạn tư liệu: không có ảnh nào chứng minh thứ tự, chỉ có mực trên giấy |
| 02-12 | 45.58 | Ngày hai mươi chín tháng Sáu năm một chín tám ba, đại hội cổ đông của nhóm Longines thông qua việc tái cấu trúc và hợp nhất với nhóm Omega. | e23 @45.58s | black: circle "le 29 juin 1983" (cuối dòng 3 sang đầu dòng 4) @45.84s / black: underline "sa fusion avec la Société suisse pour l'industrie horlogère SA (SSIH) @50.8s | thưa · 1 (dọn e55) / in | ảnh nói "la société" = ASUAG; lời nói "nhóm Longines" (tên gọi của kênh từ chương 1) |
| 02-13 | 53.22 | Ngân hàng xoá một phần nợ. | e56 @53.22s | black: underline "Les banques renoncent à leurs créances" (dòng 2) @53.36s | thưa · 2 / in | câu mới của review (A7): ảnh e56 thu mới; con số 30 triệu nằm trên ảnh nhưng lời không nói |
| 02-14 | 55.3 | Gần bốn trăm triệu franc nợ nữa được đổi thành vốn: ngân hàng thôi đòi tiền, đổi lại họ thành chủ của một phần công ty. | e28 @55.3s | black: circle "392,5 autres millions par imputation de créances" (dòng 2) @55.3s / giấy gDebt: "nợ → cổ phần", "ngân hàng = chủ một phần" (đen) | vừa · 3 / in | "gần bốn trăm triệu" = làm tròn 392,5; chỉ khoanh 392,5, không khoanh "400 millions" (nền vốn mới, số khác) |
| 02-15 | 62.26 | Nhưng ai trả giá? | — | — | thưa · 0 (dọn e23, e56, e28) / out |  |
| 02-16 | 63.81 | Cổ đông cũ của nhóm Longines mất chín phần mười vốn. | e27 @63.81s | black: circle "de 90 pour cent de sa valeur ou de 67,5 millions de francs" (dòng 4) @65.29s | thưa · 1 / in | khoảnh khắc then chốt của chương: tick duy nhất |
| 02-17 | 67.11 | Chính phủ liên bang cũng chịu. | — | — | thưa · 1 / hold | câu chuyển ngắn (~1,6 s), không nét |
| 02-18 | 69.07 | Từ năm một chín ba mươi mốt, nhà nước đã góp sáu triệu franc vào nhóm Longines. | e21 @69.07s | black: circle "6 millions de francs" (dòng 2, bên phải) @71.07s | thưa · 2 / in | ảnh e21 có năm 1931 nhưng lời không nói năm; chỉ khoanh số |
| 02-19 | 73.78 | Nếu liên bang không góp thêm, phần của họ chỉ còn khoảng không phẩy hai phần trăm vốn của tập đoàn mới. | e57 @73.78s | black: underline "si la Confédération continuait de s'abstenir de souscrire" (dòng 3) @74.06s / black: circle "0,2 pour cent du capi-tal-actions" (dòng 2, bên phải) @76.32s | vừa · 3 / in | câu giữ nguyên (A2): vế điều kiện nằm trên trang 980 (e57); e22 (cùng văn bản, trang khác) không dùng vì nó nói quá khứ |
| 02-20 | 79.38 | Chính phủ nhận là có rủi ro, nhưng gọi vụ hợp nhất này có lẽ là lối thoát duy nhất của hai doanh nghiệp, và là cơ hội cứu cả ngành cùng nhiều việc làm. | e31 @79.38s | black: circle "probablement la seule issue" (dòng 2) @82.76s / black: underline "une chance de sauver l'industrie horlogère suisse" (dòng 5-6) @85.12s | vừa · 4 / in | câu của Hội đồng Liên bang (e31), không phải của ban lãnh đạo; không dùng e29 |
| 02-21 | 87.91 | Xoá chín mươi phần trăm vốn cổ đông cũ để, như chính phủ nói, cứu cả ngành: có công bằng không? | — | giấy gFair: "xoá 90% vốn cổ đông cũ" → "cứu cả ngành" (đen); "công bằng?" (đỏ, câu hỏi gửi người xem); hai cột "ngân hàng: nợ → vốn" | "cổ đông cũ: mất" (đen); "bạn nghĩ sao?" (đỏ) | thưa · 0 (dọn e27, e21, e57, e31) / ink | câu hỏi gửi người xem (loại 3), kind transition theo trace mới (A1); tiền đề c10, c11 đã nói ở trên; không có lập trường của kênh (chưa chốt) |
| 02-22 | 93.76 | Ngân hàng đã đổi nợ thành vốn, còn cổ đông cũ là người mất. | — | — | thưa · 0 / ink | thiếu ảnh: câu nói lại, nguồn đã nằm ở 02-14 và 02-16; bàn trống có chủ ý |
| 02-23 | 97.69 | Bạn nghĩ sao? | — | — | thưa · 0 / ink |  |
| 02-24 | 99.05 | Hai nhóm đã thành một: tập đoàn hợp nhất. | — | giấy gOne: hai khung nhỏ "Longines" + "Omega" nhập thành một khung (đen); nhãn "tập đoàn hợp nhất" (đỏ: quy ước gọi tên của người kể) | thưa · 0 / ink | thiếu ảnh: câu nói lại; ba khối của c13 (e30) thuộc bản kịch bản cũ, câu hiện tại không nói |
| 02-25 | 101.81 | Còn Swatch thì sao? | — | giấy gWho: chữ "Swatch" (đen) + "ai làm ra?" "ai nhận công?" (đỏ, câu hỏi gửi người xem); không vẽ đồng hồ | thưa · 0 / ink | tách từ 02-27 cũ: 'Còn Swatch thì sao?' |
| 02-26 | 103.35 | Ai làm ra nó, và ai nhận công? | — | — | thưa · 0 / ink | tách từ 02-27 cũ: 'Ai làm ra nó, và ai nhận công?' |

### Phủ ảnh
- Câu có ảnh mới rơi xuống: **11/26** (02-1, 02-2, 02-3, 02-10, 02-12, 02-13, 02-14, 02-16, 02-18, 02-19, 02-20). 15 câu không có ảnh mới (nhưng 02-4…02-9, 02-11, 02-17 vẫn có ảnh trên bàn).
- 11 ảnh dùng: e15, e21, e23, e27, e28, e31, e45, e54, e55, e56, e57. Chương **không có ảnh đồng hồ nào** (xem Cần người xem 2).
- **Hook:** ảnh đầu rơi ở 0 s (e15), ảnh thứ hai ở 5.99 s (e45), ảnh thứ ba ở 13.19 s (e54). Chuỗi dài nhất không ảnh mới là **02-4…02-9** (6 câu, ~17.8 s) nhưng e54 nằm trên bàn và các nét mực chỉ vào đoạn SRF; sau đó **02-21…02-26** (~17 s) bàn trống có chủ ý (câu hỏi người xem), chỉ mực trên giấy.
- Ảnh e22 (Fedlex, 600 000 franc / 8%) không dùng: câu 02-19 dùng e57 (trang 980 có vế điều kiện).

### Nét nhóm mực trên giấy (R6.1)
| nhóm | câu (from→until) | vẽ gì |
|---|---|---|
| gMount | 02-5→02-6 | "?" dưới Eiger và Jungfrau + "chi tiết: mình không có" (đỏ: lời của người kể) |
| gHayek | 02-11→02-11 | vạch thời gian: mốc "họp 1/1983" (đen); "ý của Hayek: trước ? sau ?" và "chưa rõ" (đỏ, lời rào đón) |
| gDebt | 02-14→02-14 | "nợ → cổ phần", "ngân hàng = chủ một phần" (đen) |
| gFair | 02-21→02-23 | "xoá 90% vốn cổ đông cũ" → "cứu cả ngành" (đen); "công bằng?" (đỏ, câu hỏi gửi người xem); hai cột "ngân hàng: nợ → vốn" / "cổ đông cũ: mất" (đen); "bạn nghĩ sao?" (đỏ) |
| gOne | 02-24→02-24 | hai khung nhỏ "Longines" + "Omega" nhập thành một khung (đen); nhãn "tập đoàn hợp nhất" (đỏ: quy ước gọi tên của người kể) |
| gWho | 02-25→02-26 | chữ "Swatch" (đen) + "ai làm ra?" "ai nhận công?" (đỏ, câu hỏi gửi người xem); không vẽ đồng hồ |

### Mực trên ảnh
Nét mực: 20 (đều đen: 20 đen, 0 đỏ). Không có câu `opinion` nên không có nét đỏ trên ảnh; hai câu hỏi gửi người xem (02-21, 02-23) là `transition` theo trace mới. Mọi nét có `gloss` và `target` là chữ đọc được trên ảnh (đã mở e15, e21, e23, e27, e28, e31, e45, e54, e55, e56, e57).

### Cờ
- **02-1**: nhãn tay "ảnh 2011, không phải cuộc họp" phải hiện cùng lúc ảnh rơi (evidence.md: không có ảnh cuộc họp)
- **02-1**: căn từ ASR (mlx-whisper)
- **02-2**: e45 là trang SRF tiếng Đức: ảnh chứng minh "hai tổng giám đốc ngân hàng họp ở Interlaken tháng 1/1983", không nói họ có mặt cả ở đó vì lý do gì; hai nét mực kèm gloss tiếng Việt
- **02-2**: thêm sau review (A5): trace chưa từng gán e45 cho câu này
- **02-2**: căn từ ASR (mlx-whisper)
- **02-3**: e54 tiếng Đức; câu đã thêm "Theo SRF," (A4)
- **02-3**: căn từ ASR (mlx-whisper)
- **02-4**: câu mới theo quyết định chủ kênh (A9): phân loại nhỏ/lớn lấy từ SRF
- **02-4**: căn từ ASR (mlx-whisper)
- **02-5**: câu nói giới hạn tư liệu: không có ảnh nào để chứng minh, chỉ có mực trên giấy
- **02-6**: nghĩa "thầy tu" là nghĩa từ điển, không nằm trên trang SRF: ảnh chỉ chỉ ra chữ «Mönch»
- **02-6**: căn từ ASR (mlx-whisper)
- **02-7**: khẩu hiệu là câu của Frehner theo SRF ("wie Walter Frehner sagt")
- **02-7**: căn từ ASR (mlx-whisper)
- **02-8**: câu mới theo quyết định chủ kênh (A3): "Phương án Mönch là hợp nhất…"
- **02-8**: căn từ ASR (mlx-whisper)
- **02-9**: căn từ ASR (mlx-whisper)
- **02-10**: e55 tiếng Anh; ảnh nói Hayek "đề xuất", không nói ai quyết và không nói thứ tự so với cuộc họp
- **02-10**: căn từ ASR (mlx-whisper)
- **02-11**: câu nói giới hạn tư liệu: không có ảnh nào chứng minh thứ tự, chỉ có mực trên giấy
- **02-12**: ảnh nói "la société" = ASUAG; lời nói "nhóm Longines" (tên gọi của kênh từ chương 1)
- **02-12**: ảnh rơi ở đầu câu mà ngày nằm ngay đầu câu: nét mực đầu chỉ cách ảnh rơi ~0,5 s
- **02-12**: căn từ ASR (mlx-whisper)
- **02-13**: câu mới của review (A7): ảnh e56 thu mới; con số 30 triệu nằm trên ảnh nhưng lời không nói
- **02-13**: căn từ ASR (mlx-whisper)
- **02-14**: "gần bốn trăm triệu" = làm tròn 392,5; chỉ khoanh 392,5, không khoanh "400 millions" (nền vốn mới, số khác)
- **02-14**: câu mới (A7): "nợ nữa" thay "nợ còn lại", đúng chữ "autres" trên ảnh
- **02-14**: căn từ ASR (mlx-whisper)
- **02-16**: khoảnh khắc then chốt của chương: tick duy nhất
- **02-16**: căn từ ASR (mlx-whisper)
- **02-17**: câu chuyển ngắn (~1,6 s), không nét
- **02-18**: ảnh e21 có năm 1931 nhưng lời không nói năm; chỉ khoanh số
- **02-18**: câu mới (A8): "đã góp"
- **02-18**: căn từ ASR (mlx-whisper)
- **02-19**: câu giữ nguyên (A2): vế điều kiện nằm trên trang 980 (e57); e22 (cùng văn bản, trang khác) không dùng vì nó nói quá khứ
- **02-19**: căn từ ASR (mlx-whisper)
- **02-20**: câu của Hội đồng Liên bang (e31), không phải của ban lãnh đạo; không dùng e29
- **02-20**: căn từ ASR (mlx-whisper)
- **02-21**: câu hỏi gửi người xem (loại 3), kind transition theo trace mới (A1); tiền đề c10, c11 đã nói ở trên; không có lập trường của kênh (chưa chốt)
- **02-21**: dọn bàn ở đầu câu (câu chuyển 'Nhưng câu hỏi vẫn là thật' đã bỏ khỏi kịch bản)
- **02-22**: thiếu ảnh: câu nói lại, nguồn đã nằm ở 02-14 và 02-16; bàn trống có chủ ý
- **02-24**: thiếu ảnh: câu nói lại; ba khối của c13 (e30) thuộc bản kịch bản cũ, câu hiện tại không nói
- **02-24**: gộp từ 02-25 + 02-26 cũ
- **02-25**: tách từ 02-27 cũ: 'Còn Swatch thì sao?'
- **02-25**: chương không có ảnh đồng hồ (R12.7): lời chưa nói "cùng mẫu"; trace cũ có e05, e06 cho câu này, không dùng
- **02-26**: tách từ 02-27 cũ: 'Ai làm ra nó, và ai nhận công?'
- **toàn chương**: thời điểm lấy từ độ dài thật của `voice-parts/` và căn từ bằng `tools/align` (2026-12-16); nét mực trên giấy còn ước lượng theo từ khoá.

### Cần người xem
1. **Câu đổi chữ so với plan cũ:** 02-1, 02-2, 02-3 (Eiger/Jungfrau/Mönch viết đúng chính tả), 02-4…02-9, 02-21→02-26 (xem đầu file). Từ khoá nét đổi: 02-2 'Victoria-Jungfrau' (nét khoanh e15 chuyển từ 02-1 sang 02-2 vì khách sạn nay được nói ở 02-2), 02-2 'hai'→'các nhà', 02-3 'ba kịch bản'→'ba phương án'.
2. **Chương không có ảnh đồng hồ (R12.7).** Trace cũ có e05 (cùng mẫu) và e06 (minh hoạ) cho câu Swatch ở cuối, nhưng lời chưa nói "cùng mẫu"; muốn có ảnh đồng hồ thì thêm vế lời, chủ kênh quyết.
3. **02-21, 02-23 là câu hỏi gửi người xem**: trace kind `transition`, không đòi "theo mình"; không có lập trường của kênh (chưa chốt).
4. e15 (ảnh 2011) và e45/e54 (chụp trang web SRF) chưa chiếu lên điện thoại 9:16 thật.
5. e45, e54, e55 là ảnh trang chụp rủi ro `trung bình` (R9): crop ngắn để dẫn nguồn.

### Còn mở
Toạ độ nét (`box`) và nhóm mực (render, `doodles.py`), người build. Plan chờ chủ kênh duyệt.
