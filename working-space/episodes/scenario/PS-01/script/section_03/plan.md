# PS-01 — chương 03 — Ai làm ra chiếc Swatch? — kế hoạch dựng (video plan)

> Trạng thái: **bản nháp, chưa duyệt (G-gate)**. Agent lập: Claude (Sonnet 5.5); review do agent khác làm (R11.1). Không đổi chữ kịch bản. **Chưa có `voice-parts/` và `voice.mp3`**: mọi thời điểm là ước lượng theo số ký tự (0,0562 s/ký tự, hệ số chương 01 đo thật) + gap 0,522 s; nét mực bắt đầu 0,6 s trước từ khoá ước lượng, phải căn lại bằng `tools/align` sau khi có giọng.
> **Trace lệch kịch bản** (Cần người xem 1): `script-trace.md` có 15 dòng / 37 hàng của bản kịch bản cũ; `script.vi.txt` hiện có 10 dòng / 23 câu. Claim và ảnh của từng câu căn theo claim và ghi chú của hàng trace; chỗ nào suy từ nội dung thì `trace_match: inferred` trong `chapters.json` và có cờ.

## Chương 03: Ai làm ra chiếc Swatch?

**Nhịp:** lời hãng ("tia lửa", chiến lược Hayek) đối lại SRF (Mock và Müller ở ETA); Swatch ra đời 1983 (lệch 1982), ý tưởng của hai kỹ sư, Thomke đẩy vào sản xuất; Hayek mua vốn 1985, ghế 1986 (lệch năm hãng ghi); Donzé: "lầm tưởng"; câu hỏi ghi công và giả định gửi người xem; câu treo sang chương 4 (Swatch chiếm bao nhiêu).
**Cảm xúc:** serious → curious → steady → clear (hai lần) → curious (câu hỏi) → steady (ý kiến) → curious (treo). Bàn thưa ở lời hãng, vừa khi ảnh Swatch và ETA rơi, đầy ở chỗ nguồn lệch năm (03-13, 03-14: e39, e34, e35), thưa hẳn cho câu hỏi người xem (chỉ mực trên giấy), gọn ở cuối (hai ảnh Swatch nhỏ).

23 câu (`split_sentences` của `render_voice.py`, bỏ tiền tố `Narrator: [tag]`). Ước lượng tổng **106,93 s** (chưa có `voice.mp3`, chưa kiểm được). 1698 ký tự, 455 chữ. Đoạn dựng (cắt ở ranh giới câu): 03-1…03-11 (0–55,36 s: lời hãng, SRF, 1983, ý tưởng và Thomke), 03-12…03-23 (55,88–106,93 s: 1985/1986, Donzé, câu hỏi, câu treo).

**Quy ước bàn:** như chương 01 và 02: `lands` (ảnh rơi, ước lượng), `clear` (ảnh rời bàn, `how: fade`), `desk`, `focus` (ảnh sắc nét, ảnh còn lại mờ). Nhóm mực trên giấy khai ở `ink_plan` (id, vẽ gì, màu); toạ độ và thời điểm do bước render (`doodles.py`). Ảnh đồng hồ nhỏ (e05, e06, e03) `w` ≤ ~440, đứng cạnh nhau. Ảnh của 03-12 rơi sớm 0,6 s (cuối câu 03-11, tối đa 1 câu sớm) vì từ khoá "một chín tám lăm" đứng gần đầu câu.

| câu | thời điểm ước (s) | lời (rút gọn) | ảnh rơi | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ |
|---|---|---|---|---|---|---|
| 03-1 | 0.0 | Hãng Swatch gọi chiếc đồng hồ nhựa của họ là t… | e06 @0.0s (nhãn tay: "minh hoạ") | giấy: gSpark: "tia lửa của ngành" (đen) + "theo hãng" (đỏ, rào đón) | thưa · 1 ảnh / hold | nhãn minh hoạ chưa có trong lời: e06 là ảnh 2020 của một chiếc vỏ nhựa; nhãn tay "minh hoạ" phải hiện cùng lúc ảnh rơi, lời chưa nói (R12.7): đóng bằng một vế ngắn trong lời hoặc chủ kênh chấp nhận nhãn tay; ước lượng thời điểm |
| 03-2 | 5.92 | Họ gắn nó với chiến lược của ông Hayek. | — | giấy: gSpark: mũi tên "Swatch → chiến lược Hayek" (đen) | thưa · 1 ảnh / ink | thiếu ảnh: trang hãng không có trong evidence.md; e35 (trace gán cho dòng 1.1) là trang Donzé nói về "huyền thoại", đưa lên đây sẽ nói trước lời; để dành cho 03-14 (xem Cần người xem 3); ước lượng thời điểm |
| 03-3 | 8.63 | Nhưng theo đài SRF, tên người phát minh nằm ở… | e07 @8.63s (nhãn tay: "ảnh 2009, không phải xưởng 1983") | black: circle chữ ETA: ba hình tròn cam xếp dọc ở mép phải ảnh (E trên, T giữa, A dưới) @11.85s / giấy: gTeam: "Mock + Müller" (đen) + "theo SRF" (đỏ, rào đón) | vừa · 2 ảnh / in | chữ ETA nằm sát mép phải ảnh: camera/crop phải lấy mép phải, không để cắt mất chữ A (kiểm ở 9:16); nét "hai kỹ sư" không có ảnh để pick (e07 là toà nhà, không có người); chuyển sang nét vẽ trên giấy; ước lượng thời điểm |
| 03-4 | 17.08 | Không phải Hayek. | — | giấy: gTeam: "Mock + Müller" ≠ "Hayek" (đen, quan hệ A ≠ B) | vừa · 2 ảnh / ink | thiếu ảnh: c44 chỉ có e07 (toà nhà); không có ảnh nào ghi tên hai kỹ sư; nét vẽ giữ cho câu khỏi trống; ước lượng thời điểm |
| 03-5 | 18.56 | Vậy ai làm ra chiếc Swatch? | — | — | vừa · 2 ảnh / hold | ước lượng thời điểm |
| 03-6 | 20.6 | Mình quay lại năm một chín tám ba, năm diễn ra… | — | — | vừa · 2 ảnh / hold | không vẽ "1983" lên giấy: trace dòng 4.2 là transition, không có claim, nên số năm không có claim của câu đó (R6.1.4); ước lượng thời điểm |
| 03-7 | 25.0 | Hai nhóm sụt nặng vừa hợp nhất, và Hayek khi đ… | — | giấy: gBack: "2 nhóm → 1" + "Hayek: cố vấn (ngân hàng)" (đen) | vừa · 2 ảnh / ink | thiếu ảnh: trace không gán ảnh cho 4.3; e46 (SRF: Hayek làm cố vấn cho các ngân hàng, c32) và e34 (Donzé: cố vấn đến 1986, c18) khớp câu này; cần cập nhật trace nếu chủ kênh muốn dùng; ước lượng thời điểm |
| 03-8 | 30.24 | Theo Donzé và đài SRF, chiếc Swatch ra đời năm… | — | giấy: gYears: "1983 (Donzé, SRF)" ≠ "1982 (Từ điển Lịch sử Thụy Sĩ)" (đen) | vừa · 2 ảnh / ink | thiếu ảnh: trace không gán ảnh cho c22; e35 (Donzé) có câu "lancée sur le marché en 1983" ở dòng 2 và khớp "theo Donzé", nhưng chưa có trong trace; Từ điển Lịch sử Thụy Sĩ và SRF không có ảnh trong evidence.md; claims suy từ nội dung câu (trace lệch); ước lượng thời điểm |
| 03-9 | 37.06 | Nó là một chiếc đồng hồ quartz vỏ nhựa, chỉ có… | e05 @37.06s (nhãn tay: "cùng mẫu, không phải chiếc trong vụ này") | black: circle chữ "swatch QUARTZ" trên mặt số (giữa mặt số, phía trên tâm kim) @37.81s / giấy: gQuartz: "51 linh kiện" (đen) | vừa · 3 ảnh / in | nhãn minh hoạ chưa có trong lời: e05 là "cùng mẫu" (GB101, 1983 theo chú thích, năm không in trên mặt) và lời không nói; nhãn tay "cùng mẫu, không phải chiếc trong vụ này" phải hiện cùng lúc ảnh rơi; không khoanh năm trên e05: năm 1983 không in trên mặt đồng hồ; ước lượng thời điểm |
| 03-10 | 43.37 | Ý tưởng, theo một cuốn sách viết về chiếc đồng… | e03 @43.37s (nhãn tay: "minh hoạ, không phải ảnh dự án này") | giấy: gIdea: "Mock + Müller → ý tưởng" (đen) + "theo sách 2016" (đỏ, rào đón) | vừa · 2 ảnh / ink; dọn e06, e07 | nhãn minh hoạ chưa có trong lời: e03 là ảnh prototype do người đăng ghi "ký Mazlo", mặt không ghi Swatch, KHÔNG phải ảnh dự án của Mock và Müller; đặt cạnh câu "ý tưởng là của hai kỹ sư" dễ bị hiểu là ảnh dự án đó; nhãn tay "minh hoạ, không phải ảnh dự án này" bắt buộc; chủ kênh quyết định giữ hay bỏ (Cần người xem 4); ảnh không có chữ để pick, nét vẽ trên giấy thay; ước lượng thời điểm |
| 03-11 | 48.78 | Ông sếp Ernst Thomke, người phụ trách sản xuất… | e41 @48.78s (nhãn tay: "ảnh 1994, không phải thời ETA") | giấy: gChain: "Mock + Müller → Thomke → sản xuất" (đen) | vừa · 3 ảnh / hold | lời chưa nói e41 là ảnh 1994 (Hội nghị St. Gallen), không phải thời ETA 1983 (outline chương 3 yêu cầu); nhãn tay "ảnh 1994, không phải thời ETA"; tên người trong ảnh chỉ có ở chú thích Commons; ước lượng thời điểm |
| 03-12 | 55.88 | Hai năm sau, năm một chín tám lăm, Hayek cùng… | e39 @55.28s | black: circle "en 1985" ở dòng 4 của đoạn ("avant, en 1985, de reprendre la") @56.24s | vừa · 2 ảnh / in; dọn e05, e03 | e39 rơi sớm 0,6 s (cuối câu 03-11, tối đa 1 câu sớm) vì từ khoá đứng gần đầu câu và nét phải đến trước; ước lượng thời điểm |
| 03-13 | 60.9 | Còn ghế chủ tịch và điều hành, đa số nguồn ghi… | e34 @60.9s | black: link nối "présidence en 1986" (dòng 7 của đoạn e34: "Hayek en prend la présidence en 1986") với "en 1986, il est nommé Président" (dòng 5 của e39) @62.94s / giấy: gYear: "đa số nguồn: 1986" ≠ "trang hãng: CEO 1985" (đen) | đầy · 3 ảnh / in | thiếu ảnh: "trang lịch sử của hãng ghi CEO từ 1985" không có ảnh trong evidence.md; chỉ nét vẽ trên giấy (e39 chỉ nói 1985 là năm mua đa số vốn, không phải CEO); e34 nói "présidence en 1986" và e39 nói "Président et Administrateur-délégué" năm 1986: hai nguồn, nối bằng một nét link; trang e34 ghi tên Ernest Thomke, lời nói Ernst; ước lượng thời điểm |
| 03-14 | 68.74 | Sử gia Pierre-Yves Donzé coi chuyện Hayek tung… | e35 @68.74s | black: circle "La « légende de la Swatch »" (đầu dòng 5 của đoạn: "La « légende de la Swatch » veut ainsi que ce soit le lancement par Hayek") @75.56s | đầy · 3 ảnh / in; dọn e41 | chủ kênh xác nhận: ảnh nói "légende", lời nói "lầm tưởng phổ biến"; trace dòng 12.2 đã ghi cần xác nhận nghĩa không mạnh hơn nguồn; e35 bị cắt dòng đầu (chỉ thấy nửa dưới chữ); không khoanh dòng đó; ước lượng thời điểm |
| 03-15 | 77.75 | Câu hỏi chỗ này là về người. | — | giấy: gQ: ô trống chia đôi bàn (chuẩn bị cho câu hỏi) | thưa · 0 ảnh / ink; dọn e39, e34, e35 | bàn quá thưa kéo dài: 03-15…03-21 (7 câu) chỉ có nét vẽ trên giấy, cố ý để người xem tập trung vào câu hỏi; chủ kênh quyết định; ước lượng thời điểm |
| 03-16 | 79.84 | Vậy công của chiếc Swatch thuộc về ai? | — | giấy: gQ: "công của Swatch → ?" (đỏ, câu hỏi gửi người xem) | thưa · 0 ảnh / ink | ý kiến thiếu "theo mình": trace 13.1 ghi kind opinion nhưng câu là câu hỏi gửi người xem; đóng bằng cách chủ kênh xác nhận kind = transition/câu hỏi (không đổi lời); trace lệch: 3 câu kịch bản (8.1-8.3) với 2 dòng trace (13.1, 13.2); ước lượng thời điểm |
| 03-17 | 82.5 | Về Mock và Müller dưới quyền Thomke, hay về ch… | — | giấy: gQ: hai cột: "Mock + Müller (dưới Thomke)" và "chiến lược Hayek (theo hãng)" (đen); dấu "?" ở giữa (đỏ) | thưa · 0 ảnh / ink | ước lượng thời điểm |
| 03-18 | 87.12 | Theo mình, người làm ra chiếc đồng hồ nên được… | — | giấy: gCredit: khoanh tên "Mock + Müller" và viết "ghi tên trước" (đỏ, ý kiến) | thưa · 0 ảnh / ink | ước lượng thời điểm |
| 03-19 | 91.08 | Còn Hayek góp gì cho chính chiếc đồng hồ ấy th… | — | giấy: gCredit: "Hayek góp gì?" + "chưa rõ" (đỏ, giới hạn tư liệu) | thưa · 0 ảnh / ink | câu nói về giới hạn tư liệu, không có claim id trong trace; không cần ảnh; ước lượng thời điểm |
| 03-20 | 94.75 | Một câu hỏi giả định: nếu ngân hàng không hợp… | — | giấy: gIf: "giả định: không hợp nhất → có xưởng cho Mock + Müller?" (đỏ, nhãn giả định) | thưa · 0 ảnh / ink | câu dài ~6 s kể giả định, nên có nét vẽ (R6.1.1); "giả định" ghi tay đúng nhãn R2.3; trace chỉ 3 dòng cho 4 câu (14.1-14.3 vs 9.1-9.4); ước lượng thời điểm |
| 03-21 | 101.34 | Bạn thì sao? | — | — | thưa · 0 ảnh / hold | lệch số câu: câu 9.4 không có dòng trace; coi là transition; ước lượng thời điểm |
| 03-22 | 102.53 | Vậy Swatch thật sự chiếm bao nhiêu? | e05 @102.53s (nhãn tay: "cùng mẫu, không phải chiếc trong vụ này"), e06 @102.53s (nhãn tay: "minh hoạ") | giấy: gNext: "Swatch: bao nhiêu?" (đỏ, câu hỏi gửi người xem) | gọn · 2 ảnh / hold | nhãn minh hoạ chưa có trong lời: e05 "cùng mẫu", e06 "minh hoạ" quay lại cuối chương, lời không nói; nhãn tay bắt buộc; trace 15.1 (fact, c21) là câu cũ "kết ở câu tuyên bố của hãng"; câu mới là câu treo, không có claim; xếp transition (suy luận); ảnh nhỏ w ≤ 440, đứng cạnh nhau (R6.1.6); ước lượng thời điểm |
| 03-23 | 105.02 | Có con số, và nó làm mình bất ngờ. | — | giấy: gNext: dấu "!" (đỏ, cảm xúc của người kể) | gọn · 2 ảnh / out | lệch số câu: không có dòng trace; "làm mình bất ngờ" là cảm xúc người kể, không phải nhận định nên không cần "theo mình"; ước lượng thời điểm |

## Phủ ảnh

- Có ảnh (evidence id theo trace, ảnh rơi mới): **9 câu**: 03-1, 03-3, 03-9, 03-10, 03-11, 03-12, 03-13, 03-14, 03-22. **14 câu không có ảnh mới** (03-2, 03-4 … 03-8, 03-15 … 03-21, 03-23); trong đó 03-2, 03-4…03-8 đứng trên ảnh đã nằm trên bàn (e06, e07), còn 03-15…03-21 bàn trống.
- Chuỗi dài nhất không có ảnh rơi mới: **7 câu, 03-15…03-21, ~24,3 s** (bàn trống, chỉ mực trên giấy; cố ý cho phần câu hỏi, nhưng là cờ cho chủ kênh). Chuỗi dài nhất không ảnh mới mà bàn vẫn có ảnh: 03-4…03-8 (5 câu).
- Câu `fact` không có ảnh: 03-2, 03-4, 03-7, 03-8 (và nửa sau 03-13 về trang hãng, 03-17, 03-19). Đó là chỗ trace không gán ảnh, không phải chỗ tôi thấy thiếu ảnh có sẵn.
- Nét trên ảnh: **5 nét, 5 đen / 0 đỏ** (03-3 e07 circle; 03-9 e05 circle; 03-12 e39 circle; 03-13 link e34↔e39; 03-14 e35 circle). Nhóm mực trên giấy: **12 nhóm** (gSpark, gTeam, gBack, gYears, gQuartz, gIdea, gChain, gYear, gQ, gCredit, gIf, gNext). Câu `opinion` (03-16, 03-18) chỉ có mực đỏ trên giấy, không nét trên ảnh.

## Cờ

1. **lệch số câu** (toàn chương): script 23 câu / 10 dòng, trace 37 hàng / 15 dòng, `voice-parts/` chưa có (0 file `s_*.mp3`). Căn theo claim và ghi chú của hàng; các câu 03-2, 03-8, 03-15, 03-16, 03-20, 03-22 căn suy luận, 03-21 và 03-23 không có hàng.
2. **ước lượng thời điểm** (mọi câu): chưa có giọng; cần voice-parts và căn từ.
3. 03-1 nhãn minh hoạ chưa có trong lời (e06). Đóng: thêm một vế vào lời (chủ kênh quyết) hoặc chủ kênh chấp nhận nhãn tay.
4. 03-2 thiếu ảnh (trang hãng không có trong evidence.md; e35 không dùng sớm).
5. 03-3 chữ ETA ở sát mép phải ảnh e07: kiểm crop 9:16; hai kỹ sư không có ảnh để pick (nét giấy).
6. 03-4, 03-7, 03-8 thiếu ảnh (xem Cần người xem 2).
7. 03-9 nhãn "cùng mẫu" chưa có trong lời (e05); năm 1983 không in trên mặt nên không khoanh năm.
8. 03-10 nhãn "minh hoạ" chưa có trong lời (e03); nguy cơ bị hiểu là ảnh dự án (Cần người xem 4).
9. 03-11 e41 là ảnh 1994, lời chưa nói.
10. 03-13 thiếu ảnh cho "trang lịch sử của hãng ghi 1985"; tên Ernest/Ernst lệch giữa e34 và lời.
11. 03-14 "légende" (ảnh) vs "lầm tưởng phổ biến" (lời): chủ kênh xác nhận nghĩa không mạnh hơn nguồn (trace 12.2); e35 bị cắt dòng đầu.
12. 03-16 ý kiến thiếu "theo mình" (trace ghi opinion cho một câu hỏi).
13. 03-22 nhãn minh hoạ/cùng mẫu chưa có trong lời (e05, e06 quay lại).
14. bàn quá thưa kéo dài: 03-15…03-21 (~24 s, cố ý).

## Cần người xem

1. **Trace lệch kịch bản** (37 hàng vs 23 câu). Đề nghị chạy lại căn trace (như đã làm cho chương 01) trước khi dựng; plan này căn theo claim.
2. **Ảnh có sẵn mà trace không gán**: e46 (SRF: Hayek cố vấn ngân hàng, c32) và e34 cho 03-7; e35 (có câu "lancée sur le marché en 1983") cho 03-8; e34 (dòng "Ernest Thomke pour la production de montres") cho 03-11. Có dùng không? Nếu có thì cập nhật trace, plan sẽ thêm.
3. **e35 ở 03-1/03-2**: trace hàng 1.1 gán e35 cho câu "hãng gọi là tia lửa", nhưng e35 là trang Donzé nói về "huyền thoại", không phải trang hãng. Tôi chỉ dùng e35 ở 03-14. Đồng ý không?
4. **e03 ở 03-10**: giữ (kèm nhãn tay) hay bỏ để câu chỉ có nét giấy? Evidence ghi rõ không phải ảnh dự án.
5. **Nhãn minh hoạ/cùng mẫu/ảnh năm khác (03-1, 03-9, 03-10, 03-11, 03-22)**: lời chưa nói; sửa lời hay chấp nhận nhãn tay? (R12.7 muốn cả hai.)
6. **03-14**: "lầm tưởng phổ biến" so với "légende" (xem cờ 11).
7. **03-16**: kind `opinion` cho câu hỏi người xem (cờ 12).
8. Chương ngắn so với sàn 420 chữ? Có 455 chữ nên đạt. Hình cuối: hai ảnh Swatch, đã chấp nhận ở trace 15.1.
9. Còn mở: thời điểm từng từ (ASR/alignment), `script.en.txt`, builder (`doodles.py` của chương 03 chưa có).
