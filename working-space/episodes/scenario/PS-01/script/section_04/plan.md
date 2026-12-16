# PS-01 — chương 04 — 16% — kế hoạch dựng (video plan)

> Trạng thái: **đã review (R11.1, `evaluation/plan_review.md`), chờ chủ kênh duyệt (G-gate)**. Agent lập: Claude (Sonnet 5.5); review do lượt khác làm. Chủ kênh đã trả lời các mục A ngày 2026-12-16.
> Trạng thái (render 2026-12-16): **đã có giọng**. Thời điểm câu đo từ `voice-parts/s_*.mp3` (tổng 121.43 s, `voice.mp3` 121.46 s); thời điểm nét mực căn từ bằng mlx-whisper (`words.json`), số/tên riêng là `aligned-approx`. Ba đoạn dựng: 04-1…04-10 (0.00–40.74 s); 04-11…04-18 (41.26–78.81 s); 04-19…04-28 (79.33–121.43 s). Không câu nào đổi lời so với plan. Nét mực trên giấy vẽ bằng `doodles.py`, `box` trên ảnh ghi bằng `boxes.py` (ước lượng theo số ký tự mỗi dòng).
> `script-trace.md` có 28 hàng, kịch bản 28 câu: khớp từng hàng (dòng.câu), không lệch.

## Chương 04 — 16%

**Nhịp:** câu đố đoán số (hàng đồng hồ nhựa chiếm bao nhiêu doanh thu tập đoàn) → Donzé đo 16,0% (1985–1990) và nói ngay giới hạn → hàng nhựa lớn nhanh (13,4 → 225,9 triệu franc) nhưng "không áp đảo" → sai số hai chiều, ví dụ 100 đồng, đỉnh 22,8%, 75–80% từ nơi khác → tách số liệu (Donzé) khỏi kết luận (người kể) → ý kiến "đủ để nghi ngờ, chưa đủ để nói vô nghĩa" → câu treo: phần còn lại là việc gì (Donzé: marketing mới, dọn gọn sản xuất).
**Cảm xúc:** curious → steady → clear (hai lần) → unsure (sai số) → steady (diễn giải, ý kiến) → curious (hỏi) → steady (kết luận) → quiet (treo). Bàn thưa suốt chương (tối đa 3 ảnh trên bàn lúc đầu, nay tối đa 2): mở bằng mực giấy, e37 là trang nền từ 04-4 đến 04-20, các trang Donzé khác rơi rồi rời theo từng ý; bàn sạch từ 04-21 để vẽ hai cột "số liệu / kết luận", rồi e70, e38 và e65 cho câu treo. Không có cảnh khủng hoảng ở chương này.

28 câu (tách như `render_voice.py`, bỏ tiền tố `Narrator: [tag]`). Tổng đo được **121.43 s**. Ba đoạn dựng (cắt ở ranh giới câu): 04-1…04-10 (0.00–40.74 s, 40.7 s); 04-11…04-18 (41.26–78.81 s, 37.5 s); 04-19…04-28 (79.33–121.43 s, 42.1 s). Đoạn 2 dài 37.6 s, trên sàn 30 s.

**Quy ước bàn:** như chương 01–03. Mỗi câu trong JSON có `lands`, `clear` (`how: fade`; nhóm mực giấy không ghi ở `clear`, do bước render thêm), `desk`, `focus`, `sfx` `{sound, at}` (`paper` khi ảnh rơi, `pen` cho nét trên ảnh, một `tick` ở khoảnh khắc 16,0%; tiếng bút cho nét giấy do bước render thêm), `labels`. Mọi ảnh dùng (e36, e37, e38, e61, e62, e63, e65, e70) là trang tài liệu `không áp dụng` về "đúng vật": **không có nhãn tay**, nhưng mọi ảnh đều hiện dòng `ref:` (Donzé, Neuchâtel 2011). Mọi nét có `target` là chữ đã mở và đọc được trên ảnh, `gloss` bằng tiếng Việt vì ảnh tiếng Pháp. Toạ độ khung (`box`) và thời điểm nét giấy do bước render (`doodles.py`) viết. **Cập nhật 2026-12-16 (`evaluation/video-review.md`):** 12 s đầu có thêm ba ảnh Swatch mới, nét mực giấy vẫn giữ: e71 (Swatch Compas GB105, chú thích Commons ghi 1983; nhãn `cùng mẫu`) ở 04-1; e72 (vỏ nhựa trong suốt, ảnh 2011; nhãn `minh hoạ`) ở 04-2 cạnh e71; e73 (ảnh 1984, tấm phủ Swatch khổng lồ trên toà Commerzbank; nhãn `minh hoạ: ảnh quảng bá 1984`) ở 04-3. Mỗi ảnh rời bàn khi ảnh Donzé rơi; không dùng lại e03–e06. Các ảnh Donzé khác vẫn không có nhãn.

| câu | thời điểm (s, đo từ voice-parts) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ (đầu tiên; đủ ở mục Cờ) |
|---|---|---|---|---|---|---|
| 04-1 | 0.00 | Bạn nghĩ hàng đồng hồ nhựa kiểu Swatch chiếm bao nhiêu phần… | — | giấy gQ: "hàng nhựa → ?% doanh thu" (đỏ, câu hỏi gửi người xem, không số) | thưa · 0 / ink | câu hỏi mở đầu ~5 s, trace ghi transition: giấy vẽ chữ đỏ để không để trống; bỏ được nếu chủ kênh muốn bàn tr… |
| 04-2 | 4.60 | Chính tập đoàn này gọi Swatch là tia lửa của cả ngành. | — | giấy gSpark: "tia lửa của ngành" (đen) + "theo hãng" (đỏ, lời rào đón) | thưa · 0 / ink | thiếu ảnh: lời hãng (c21), trace không có ảnh; evidence.md không có trang nào của hãng. Review vòng 3 gợi ý e… |
| 04-3 | 7.89 | Một sử gia Thụy Sĩ, Pierre-Yves Donzé, đem số liệu ra đo. | — | giấy gDonze: "Donzé · sử gia Thụy Sĩ" (đen) | thưa · 0 / ink | thiếu ảnh: không có ảnh Donzé trong evidence.md (e36, e37 chỉ là trang của ông, đặt ở câu sau); giấy mực thay… |
| 04-4 | 12.69 | Ông lấy toàn bộ đồng hồ xuất khẩu có vỏ phi kim loại, phần… | e37 @12.69s | black: underline chữ "montres non-" (cuối dòng 3 của ảnh) + "métalliques" (đầu dòng 4) @14.55s | thưa · 1 / in | e37 tiếng Pháp: nét kèm gloss. Chủ kênh chọn 2026-12-16: e37 rơi ở 04-4 (thay e36, vốn không có chữ "non-méta… |
| 04-5 | 17.26 | Mình gọi tắt nó là hàng đồng hồ nhựa. | — | giấy gDef: "= hàng đồng hồ nhựa" (đen, gọi tắt) | thưa · 1 / ink | câu chuyển ngắn (~3 s); chữ giấy gDef là tên gọi tắt, không nét trên ảnh (transition) |
| 04-6 | 20.02 | So với doanh thu của cả tập đoàn, con số là mười sáu phần t… | — | black: circle chữ "16.0%" ở cuối dòng 4 của ảnh (…ne s'élève en moyenne qu'à 16.0%.) @22.46s | thưa · 1 / in | e37 tiếng Pháp: nét kèm gloss. e40 (biểu đồ) bỏ khỏi chương theo chủ kênh 2026-12-16: không in số 16.0 và đườ… |
| 04-7 | 24.27 | Đó là trung bình các năm từ một chín tám lăm đến năm chín m… | — | black: underline chữ "Dans les années 1985-1990" (đầu dòng 4 của ảnh) @25.33s | thưa · 1 / in | e37 tiếng Pháp: nét kèm gloss; trace hàng 5.1 đã ghi e37 (2026-12-16) |
| 04-8 | 27.95 | Và là tỷ lệ của cả hàng đồng hồ nhựa, không phải doanh thu… | — | giấy gCaveat: "cả hàng nhựa" (đen) ≠ "riêng Swatch" (đỏ, lời rào đón) | thưa · 1 / ink | giới hạn bắt buộc (R2): không có ảnh nói điều này; e37 chìm mờ, nét trên giấy |
| 04-9 | 32.42 | Hàng đồng hồ nhựa ấy lớn lên rất nhanh. | e36 @32.42s | — | thưa · 2 / hold | e36 rơi theo trace 6.1; câu "lớn lên rất nhanh" chưa có nét (nét ở 04-10); e37 chìm mờ |
| 04-10 | 35.16 | Từ năm một chín tám mươi đến năm một chín tám lăm, nó tăng… | — | black: circle chữ "13.4 millions de francs en 1980" (cuối dòng 3 của ảnh) @38.30s / black: circle chữ "225.9 millions en 1985" (đầu dòng 4 của ảnh) @39.32s | thưa · 2 / in | lời làm tròn ("khoảng mười ba triệu", "hơn hai trăm triệu"): số đúng 13,4 và 225,9 nằm trên hình (trace); giữ… |
| 04-11 | 41.26 | Swatch lớn thật. | — | — | thưa · 2 / hold | câu ngắn (~1 s), chưa nét; e36 còn sắc nét |
| 04-12 | 42.50 | Donzé gọi Swatch là một nguồn lợi lớn. | e61 @42.50s | black: circle chữ "marge bénéficiaire importante" (cuối dòng 1 của ảnh) @43.66s | thưa · 2 / in | e61 tiếng Pháp: nét kèm gloss. Trang nói "marge bénéficiaire importante" (biên lợi nhuận đáng kể), không có c… |
| 04-13 | 45.31 | Nhưng theo ông, nó không đóng vai trò áp đảo như người ta t… | — | black: underline chữ "ce n'est pas par" (cuối dòng 2) + "son impact financier" (đầu dòng 3) @47.05s | thưa · 2 / in | e61 nói thêm "mais plutôt en tant qu'objet de marketing": ảnh dài hơn lời, người đọc tiếng Pháp thấy vế marke… |
| 04-14 | 49.54 | Con số này chỉ là ước tính, và nếu dùng nó để đo riêng Swat… | e62 @49.54s | black: circle chữ "très imparfaitement" (dòng 1 của ảnh) @50.20s | thưa · 2 / in | e62 tiếng Pháp: nét kèm gloss |
| 04-15 | 55.27 | Trong con số có cả hàng của hãng khác, nên có thể cao, dù D… | — | black: underline chữ "produits d'autres marques" (dòng 2 của ảnh) @56.33s / black: circle chữ "très faible" (cuối dòng 2 của ảnh) @59.55s | thưa · 2 / in | lời mới 2026-12-16 (chủ kênh chọn): thêm "dù Donzé ước phần này rất nhỏ"; chưa có voice-parts nên thời điểm l… |
| 04-16 | 60.98 | Nhưng thiếu Swatch bán ngay trong Thụy Sĩ, nên so với riêng… | e63 @60.98s | black: underline chữ "le marché suisse" (dòng 2 của ảnh) @62.02s | thưa · 2 / in | e63 tiếng Pháp: nét kèm gloss; ảnh có thêm "Swatch kim loại (ligne Ivory)" mà lời cố ý không nêu (research c4… |
| 04-17 | 66.25 | Nói cho dễ hình dung: cứ một trăm đồng tập đoàn thu về, tru… | — | giấy gHundred: "cứ 100 đồng" + "≈ 16 đồng" (đen) và "ví dụ cho dễ hình dung" (đỏ) | thưa · 1 / ink | "100 đồng" không phải số liệu (trace 9.1): chữ vẽ ghi "ví dụ" bằng mực đỏ (R6.1.4); chỉ 16 có trong claim c24 |
| 04-18 | 73.95 | Hồi đỉnh, giai đoạn một chín chín mươi đến chín lăm, con số… | — | black: circle chữ "22.8%" ở dòng 5 của ảnh (…en 1990-1995, la valeur … s'élève à 22.8% du chiffre d'affaires du SG) @77.69s | thưa · 1 / in | lời làm tròn 22,8% thành "khoảng hai mươi ba"; số đúng trên hình; e37 tiếng Pháp: nét kèm gloss |
| 04-19 | 79.33 | Còn theo Donzé, suốt thập niên tám mươi và chín mươi, khoản… | — | black: underline chữ "environ 75-80%" ở đầu dòng 7 của ảnh (Cela signifie qu'environ 75-80% du chiffre d'affaires du SG…) @82.23s | thưa · 1 / in | câu dài (~10 s) chỉ có một nét: chọn "75-80%" cho tai nghe theo; kịch bản có hai lần "khoảng" và hai mốc thập… |
| 04-20 | 88.96 | Theo mình, vậy là hàng đồng hồ nhựa không nhỏ, nhưng cũng k… | — | giấy gOpinion: "không nhỏ" + "không phải phần lớn" (đỏ, ý kiến theo mình) | thưa · 1 / ink | ý kiến có "theo mình" (có trong lời); không nét đỏ trên ảnh: ảnh e37 chỉ chứng minh số, không chứng minh nhận… |
| 04-21 | 93.76 | Vậy Swatch có cứu ngành không? | — | giấy gSplit: "Swatch cứu ngành?" (đỏ, câu hỏi gửi người xem) | thưa · 0 / ink | dọn bàn đầu câu để vẽ hai cột; câu chuyển, ngắn (~2 s) |
| 04-22 | 95.83 | Phần số liệu là của Donzé. | — | giấy gSplit: cột "số liệu → Donzé" (đen) | thưa · 0 / ink | câu chuyển ngắn (~2 s); nét giấy là quan hệ, không chép lời |
| 04-23 | 98.16 | Phần kết luận là của mình. | — | giấy gSplit: cột "kết luận → mình" (đỏ, ý của người kể) | thưa · 0 / ink | câu chuyển ngắn (~2 s) |
| 04-24 | 100.18 | Theo mình, con số này đủ để nghi ngờ câu Swatch cứu cả ngàn… | — | giấy gConc: "nghi ngờ: Swatch cứu ngành" (đỏ, ý kiến theo mình) | thưa · 0 / ink | ý kiến có "theo mình" (có trong lời) |
| 04-25 | 104.13 | Nhưng chưa đủ để nói Swatch vô nghĩa. | — | giấy gConc: "≠ vô nghĩa" (đỏ, ý kiến) | thưa · 0 / ink | ý kiến thiếu "theo mình": câu nối liền sau câu 04-24 có "theo mình" ("Nhưng chưa đủ…"); chấp nhận nếu reviewe… |
| 04-26 | 106.62 | Vậy nếu Swatch chỉ là một phần, thì phần còn lại là việc gì? | — | giấy gRest: "phần còn lại = ?" (đỏ, câu hỏi gửi người xem) | thưa · 0 / ink | câu chuyển ~4 s, giấy vẽ để khỏi trống |
| 04-27 | 110.56 | Donzé nói then chốt gồm hai việc: chiến lược thương hiệu mớ… | e70 @110.56s | black: circle chữ "stratégie marketing" (cuối dòng 1 của ảnh) @112.60s / black: circle chữ "transformation du système de production" (dòng 4-5 của ảnh) @114.46s | thưa · 1 / in | e70 tiếng Pháp (kết luận của Donzé ở mục 2.2): nét kèm gloss. Ảnh nói "stratégie marketing", lời nói "thương… |
| 04-28 | 115.69 | Việc thứ hai là cắt bớt số mẫu đồng hồ, và dồn việc làm bộ… | e38 @115.69s, e65 @117.82s | black: underline chữ "réduction drastique du nombre de modèles" (đầu dòng 1 của ảnh) @116.17s / black: underline chữ "s'approvisionner auprès d'Eta SA" (dòng 3 của ảnh) @120.59s | thưa · 2 / in | e38 là ví dụ Omega (1'600 → 850 → 284 mẫu): ảnh có số mà lời không đọc; chỉ chứng minh Omega, không chứng min… |

### Nhóm mực trên giấy (R6.1)

| câu | nhóm | vẽ gì | màu |
|---|---|---|---|
| 04-1 | gQ | "hàng nhựa → ?% doanh thu" (đỏ, câu hỏi gửi người xem, không số) | đỏ |
| 04-2 | gSpark | "tia lửa của ngành" (đen) + "theo hãng" (đỏ, lời rào đón) | đen + đỏ |
| 04-3 | gDonze | "Donzé · sử gia Thụy Sĩ" (đen) | đen |
| 04-5 | gDef | "= hàng đồng hồ nhựa" (đen, gọi tắt) | đen |
| 04-8 | gCaveat | "cả hàng nhựa" (đen) ≠ "riêng Swatch" (đỏ, lời rào đón) | đen + đỏ |
| 04-17 | gHundred | "cứ 100 đồng" + "≈ 16 đồng" (đen) và "ví dụ cho dễ hình dung" (đỏ) | đen + đỏ |
| 04-20 | gOpinion | "không nhỏ" + "không phải phần lớn" (đỏ, ý kiến theo mình) | đỏ |
| 04-21 | gSplit | "Swatch cứu ngành?" (đỏ, câu hỏi gửi người xem) | đỏ |
| 04-22 | gSplit | cột "số liệu → Donzé" (đen) | đen |
| 04-23 | gSplit | cột "kết luận → mình" (đỏ, ý của người kể) | đỏ |
| 04-24 | gConc | "nghi ngờ: Swatch cứu ngành" (đỏ, ý kiến theo mình) | đỏ |
| 04-25 | gConc | "≠ vô nghĩa" (đỏ, ý kiến) | đỏ |
| 04-26 | gRest | "phần còn lại = ?" (đỏ, câu hỏi gửi người xem) | đỏ |

Quy tắc đã theo: chữ giấy chỉ là từ khoá và quan hệ; số vẽ lên giấy chỉ có 16 (c24); "100 đồng" ghi "ví dụ" (đỏ); đỏ chỉ ở câu hỏi gửi người xem, lời rào đón ("theo hãng", "≠ riêng Swatch") và ý kiến "theo mình". Câu nào đã có ảnh để pick thì không vẽ lại lên giấy.

## Phủ ảnh

- Câu có ảnh mới rơi xuống: **7/28** (04-4, 04-9, 04-12, 04-14, 04-16, 04-27, 04-28). Câu có ảnh trên bàn: 19/28. Câu có nét trên ảnh: 13 (tổng 17 nét, 0 đỏ).
- Nét mực: 17 (đen 17, đỏ 0).
- Chuỗi dài nhất không có ảnh mới rơi: **10 câu (04-17…04-26, ~46.3 s)**: trong đó e37 nằm sẵn trên bàn tới 04-20 (04-17…04-20 có nét 22,8% và 75-80%); từ 04-21 đến 04-26 bàn trống (~16.2 s, mực đỏ trên giấy: hỏi, tách số liệu / kết luận, ý kiến), như chương 03. Mở chương: 04-1…04-3 (~12.96 s) chỉ có mực giấy, chủ kênh chọn giữ (2026-12-16).
- Câu fact không có ảnh riêng: 04-2, 04-3 (mở chương), 04-8, 04-11, 04-17.

## Cờ

- **04-1**: câu hỏi mở đầu ~5 s, trace ghi transition: giấy vẽ chữ đỏ để không để trống; bỏ được nếu chủ kênh muốn bàn trống ở câu đầu
- **04-1**: ước lượng thời điểm: chưa có voice-parts/, thời điểm câu theo độ dài chữ (~17,7 chữ/giây, gap 0,522 s), thời điểm từ khoá theo tỉ lệ vị trí chữ; nét bắt đầu 0,6 s trước từ khoá ước lượng
- **04-2**: thiếu ảnh: lời hãng (c21), trace không có ảnh; evidence.md không có trang nào của hãng. Review vòng 3 gợi ý e05 (cùng mẫu) hoặc e06 (minh hoạ, ảnh 2020): chỉ dùng nếu chủ kênh thêm vào trace, kèm nhãn tay trên hình
- **04-3**: thiếu ảnh: không có ảnh Donzé trong evidence.md (e36, e37 chỉ là trang của ông, đặt ở câu sau); giấy mực thay chỗ
- **04-4**: e37 tiếng Pháp: nét kèm gloss. Chủ kênh chọn 2026-12-16: e37 rơi ở 04-4 (thay e36, vốn không có chữ "non-métalliques"); dòng 1 của crop bị cắt nửa trên, nét đặt ở dòng 3-4 cho dễ đọc
- **04-4**: "phần lớn là Swatch": e37 không nói điều này; chỉ e62 (hãng khác "sans doute très faible") và e36 ("place de choix") gần ý đó, và chúng đến sau. Lời có hedge "phần lớn"; ảnh không chứng minh ở câu này
- **04-5**: câu chuyển ngắn (~3 s); chữ giấy gDef là tên gọi tắt, không nét trên ảnh (transition)
- **04-6**: e37 tiếng Pháp: nét kèm gloss. e40 (biểu đồ) bỏ khỏi chương theo chủ kênh 2026-12-16: không in số 16.0 và đường đỏ đỉnh ~29% (1993) dễ nhầm với "khoảng hai mươi ba"
- **04-7**: e37 tiếng Pháp: nét kèm gloss; trace hàng 5.1 đã ghi e37 (2026-12-16)
- **04-8**: giới hạn bắt buộc (R2): không có ảnh nói điều này; e37 chìm mờ, nét trên giấy
- **04-9**: e36 rơi theo trace 6.1; câu "lớn lên rất nhanh" chưa có nét (nét ở 04-10); e37 chìm mờ
- **04-10**: lời làm tròn ("khoảng mười ba triệu", "hơn hai trăm triệu"): số đúng 13,4 và 225,9 nằm trên hình (trace); giữ hai nét, mỗi nét một con số
- **04-10**: e36 tiếng Pháp: hai nét kèm gloss
- **04-11**: câu ngắn (~1 s), chưa nét; e36 còn sắc nét
- **04-12**: e61 tiếng Pháp: nét kèm gloss. Trang nói "marge bénéficiaire importante" (biên lợi nhuận đáng kể), không có chữ "nguồn lợi lớn" (cách nói của research c46, bản tiếng Anh chưa mở lại): ảnh đỡ ý, không trùng chữ
- **04-12**: ảnh mới e61 (thu 2026-12-16) chưa có trong trace bản cũ; trace hàng 7.1 đã cập nhật
- **04-13**: e61 nói thêm "mais plutôt en tant qu'objet de marketing": ảnh dài hơn lời, người đọc tiếng Pháp thấy vế marketing mà lời chương này không nói (chương 05 hoặc câu 04-27 có thể gánh); nét chỉ pick vế "không phải tác động tài chính"
- **04-14**: e62 tiếng Pháp: nét kèm gloss
- **04-14**: lời mới 2026-12-16 (chủ kênh chọn): nêu mốc so sánh "nếu dùng nó để đo riêng Swatch"; chưa có voice-parts nên thời điểm là ước lượng, render giọng từ script mới
- **04-15**: lời mới 2026-12-16 (chủ kênh chọn): thêm "dù Donzé ước phần này rất nhỏ"; chưa có voice-parts nên thời điểm là ước lượng, khi render giọng dùng bản script này
- **04-16**: e63 tiếng Pháp: nét kèm gloss; ảnh có thêm "Swatch kim loại (ligne Ivory)" mà lời cố ý không nêu (research c47)
- **04-16**: lời mới 2026-12-16 (chủ kênh chọn): thêm "so với riêng Swatch" để nói rõ mốc so sánh; render giọng từ script mới
- **04-17**: "100 đồng" không phải số liệu (trace 9.1): chữ vẽ ghi "ví dụ" bằng mực đỏ (R6.1.4); chỉ 16 có trong claim c24
- **04-17**: thiếu ảnh: câu diễn đạt lại 16,0% bằng ví dụ; e37 vẫn nằm mờ trên bàn
- **04-18**: lời làm tròn 22,8% thành "khoảng hai mươi ba"; số đúng trên hình; e37 tiếng Pháp: nét kèm gloss
- **04-19**: câu dài (~10 s) chỉ có một nét: chọn "75-80%" cho tai nghe theo; kịch bản có hai lần "khoảng" và hai mốc thập niên; e37 tiếng Pháp: nét kèm gloss
- **04-20**: ý kiến có "theo mình" (có trong lời); không nét đỏ trên ảnh: ảnh e37 chỉ chứng minh số, không chứng minh nhận định
- **04-21**: dọn bàn đầu câu để vẽ hai cột; câu chuyển, ngắn (~2 s)
- **04-22**: câu chuyển ngắn (~2 s); nét giấy là quan hệ, không chép lời
- **04-23**: câu chuyển ngắn (~2 s)
- **04-24**: ý kiến có "theo mình" (có trong lời)
- **04-25**: ý kiến thiếu "theo mình": câu nối liền sau câu 04-24 có "theo mình" ("Nhưng chưa đủ…"); chấp nhận nếu reviewer cho là còn trong cùng nhận định, hoặc thêm "theo mình" (đổi kịch bản, ngoài quyền plan)
- **04-26**: câu chuyển ~4 s, giấy vẽ để khỏi trống
- **04-27**: e70 tiếng Pháp (kết luận của Donzé ở mục 2.2): nét kèm gloss. Ảnh nói "stratégie marketing", lời nói "thương hiệu"; ảnh nói "d'abord … production", không có chữ "then chốt": đỡ ý, không trùng chữ. Thay e64 (tóm tắt bài) theo chủ kênh 2026-12-16
- **04-27**: ảnh mới e70 (thu 2026-12-16); trace hàng 13.2 đã cập nhật
- **04-28**: e38 là ví dụ Omega (1'600 → 850 → 284 mẫu): ảnh có số mà lời không đọc; chỉ chứng minh Omega, không chứng minh cắt mẫu toàn ngành
- **04-28**: e65 nói riêng Omega và Longines phải mua máy của Eta SA; không nói ETA là nơi duy nhất. e38, e65 tiếng Pháp: nét kèm gloss; ảnh mới e65 do lượt review chương 05 thu

## Cần người xem

1. **Mở chương ~13 s không ảnh** (04-1…04-3): chủ kênh đã chọn giữ mực giấy vì không có ảnh chứng minh lời hãng ("tia lửa", c21); trang swatchgroup.com không mở được từ máy làm review.
2. **04-12 / 04-13 và e61:** ảnh nói "biên lợi nhuận đáng kể" và "quan trọng vì marketing, không phải vì tác động tài chính". Lời nói "nguồn lợi lớn" và "không áp đảo" (theo research, từ bản tiếng Anh của Donzé chưa mở lại). Cần bản tiếng Anh nếu muốn khẳng định chữ "nguồn lợi lớn" là lời Donzé.
3. **04-25** ý kiến không có "theo mình" riêng (nối liền câu 04-24, có "theo mình"). Chấp nhận hay thêm chữ (đổi kịch bản).
4. **04-27 / e70** là kết luận của Donzé ở mục 2.2 (Swatch lớn về marketing, phục hồi trước hết nhờ sản xuất), cứng hơn e64. "Thương hiệu" trong lời vẫn gần "stratégie marketing" trên ảnh; chủ kênh có thể đổi lời thành "chiến lược marketing mới".
5. **04-28**: e65 chỉ nói Omega và Longines phải mua máy của Eta SA, không nói ETA là nơi duy nhất; lời "dồn về cùng một nhà máy là ETA" mạnh hơn trang.
6. **Đoạn dựng 2** sát sàn 30 s khi có giọng thật; đo lại.
7. Rủi ro bản quyền: tám trang PDF Donzé (Neuchâtel 2011), mức "trung bình" theo evidence.md; ref hiển thị trên hình. Mọi ảnh đã ghi "đọc được ở 9:16: có" nhưng chưa kiểm khung 9:16 thật ở bước render.

## Còn mở

`script.en.txt`; chủ kênh nghe lại ba đoạn `video-parts/seg_0N.mp4` và quyết định `gloss` có hiện trên hình không.
