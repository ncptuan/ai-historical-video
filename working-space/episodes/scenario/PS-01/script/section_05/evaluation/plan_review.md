# Review kế hoạch dựng — PS-01, chương 05 (Từ 1.600 xuống 284)

Ngày 2026-12-16. Người review: agent thứ hai (R11.1), không lập plan này, không đổi chữ kịch bản. Đã mở: `plan.md`, `chapters.json`, `script.vi.txt`, `script-trace.md`, `evidence.md`, `evaluation/review.md`, `evaluation/script-check.md`, research (c17–c19, c25, c36, c41, c43, c45, c46, c47), và ảnh e38, e39, e46, e07, e09, e10 (mở từng tấm, đọc chữ). Chạy `check_plan.py`.

## Kết luận

Plan sạch ở chỗ khó nhất: 27 câu khớp từng chữ với `script.vi.txt`, 12 nét mực đều rơi đúng chữ có thật trên e38, e46, e39, e07, e09, e10 (trừ một mô tả sai ở e46, mục B2), không câu nào tự khẳng định thứ ảnh không chứng minh. **Chưa duyệt được** vì: (1) `script-trace.md` là bản cũ (34 hàng / 27 câu; thiếu c17, c18, c19) nên `check_plan.py` chưa về 0; (2) 8 câu `fact` đang nằm trên giấy trống vì "thiếu trang", mà ba trong số đó (c41, c43, c45) **nay đã có trang** (e65–e67, tôi vừa thu); (3) hai chỗ ảnh nói ít hơn hoặc khác lời (05-15, 05-16).

`check_plan.py` báo đúng ba dòng, đều là trace cũ: "34 rows for 27 sentences", "c17 not in script-trace", "c18/c19 not in script-trace". Đây là plan cũ đi lệch so với file chủ kênh đã đổi, không phải lỗi của JSON.

## A. Của chủ kênh (chặn)

**A1. Ba dải dài không có ảnh mới, trong khi trang chứng cứ có sẵn.** Đo trên thời điểm ước: ảnh mới rơi ở 0.0, 21.69, 35.44, 57.70, 64.77, 78.14, 97.83 s. Dải không ảnh mới: 0→21.7 s (05-2…05-8, bàn giữ e38 + e53), **35.4→57.7 s (22.3 s: 05-12…05-14, bàn trống từ 44.3 s)**, 78.1→97.8 s (19.7 s, e38 đứng yên), 97.8→118.6 s (20.8 s, bàn trống từ 103.1 s). Plan ghi "dải dài nhất 7 câu, ~16 s": số này sai (mục B1). Nguyên nhân: 05-10, 05-12, 05-13 là câu `fact` cần trang Donzé, plan ghi `thiếu ảnh`.
- Đã làm (xin ghi nhận, việc 4): thu **e65** (Donzé tr. 14: Omega và Longines là "fabriques … du groupe", thôi làm máy, "doivent s'approvisionner auprès d'Eta SA", Omega ngừng ébauche "décidée en 1985", "transfert de 190 de"), **e66** (tr. 15: "ses 545 employés (34.9%) chez Eta SA l'année suivante" + Longines 1984 / 1986 / 1988), **e67** (tr. 19: "326 millions de francs, soit 17.9% … similaire … montres non métalliques"). Đọc được, `check_evidence.py` exit 0. Đóng được c41 (Longines, "cùng tập đoàn", ETA làm máy), c43, c45 (một nửa: lời nói "một phần", không nói số). Vẫn không có trang cho: nguyên văn "hợp lý hoá" của c46 ngoài e64 (tóm tắt chung), ETA riêng "bán cho hãng ngoài" (trang nói cả SG), báo gốc Journal de Genève.
- Phương án desk đề xuất: 05-9 rơi e09 (Omega) rồi **e65** thay e07; 05-10 rơi **e66** (gạch "190 … 545 … l'année suivante"); 05-11 giữ e66, gạch dòng Longines (1984/1986/1988), bỏ e18 (ảnh 1925, không chứng minh gì); 05-12 rơi e07 (ETA, khoanh E-T-A); 05-13 rơi **e67** (khoanh "326 millions … 17.9%"); 05-14 e67 vẫn trên bàn. Dải còn dài: 0→21.7 (mở bằng nét giấy "1.600 → 284": giữ, vì đó là hình của câu), 78→118 (hỏi và rào đón, chủ ý).
- Quyết định: (a) dùng e65–e67 như trên; (b) e53 ở 05-1: giữ `minh hoạ`, hay đổi e49/e50/e51, hay bỏ. **Khuyến nghị:** (a) có; e53 giữ (R12.7 cần ≥1 ảnh đồng hồ thật), nhưng bỏ `focus` e53 ở 05-2, 05-3, 05-6 (đang để chiếc Constellation quartz làm ảnh sắc nét đúng lúc nói "Rồi hãng cắt. Cắt mạnh.": người xem đọc "chiếc này bị cắt", và quartz lại là thủ phạm của chương trước). Tôi sửa focus ở mục B.

**A2. 05-16: e39 không cho thấy "nguồn kể lệch".** Lời: "…lên lãnh đạo tập đoàn, nhưng năm nào thì các nguồn kể lệch nhau: một chín tám lăm hay một chín tám sáu." e39 (laudatio 1996) chỉ nói: 1985 mua đa số vốn, **1986** được bổ nhiệm Président và Administrateur-délégué, và hai năm ấy khớp nhau. Người xem nhìn trang chỉ thấy một dòng thời gian êm; "lệch" chỉ có trên giấy ("nguồn A: 1985 ≠ nguồn B: 1986"), còn nguồn A (trang lịch sử của hãng: "nommé CEO" 1985, c19) không có hình. Trang `swatchgroup.com/en/founder` mở được từ máy này (HTTP 200) và ghi "Chairman and Delegate … from 1986", nhưng đoạn "nomination … as CEO" nằm trong mục 1985 của trang lịch sử (không mở được bằng URL tôi thử, 404); tôi chưa lưu ảnh nào (cần dựng trình duyệt).
- Phương án: (a) giữ e39, gạch "en 1986 … nommé Président", gloss "laudatio 1996: 1986", giấy ghi "trang hãng: 1985 ≠ laudatio: 1986", flag `thiếu ảnh` cho nguồn 1985; (b) bỏ e39 ở câu này, chỉ có mực giấy A ≠ B; (c) chờ thu trang hãng ghi 1985 rồi dựng cả hai. **Khuyến nghị (a)** (đúng sự thật hơn gloss hiện tại, vì gloss mới nói đúng cái e39 chứng minh), (c) là việc đóng cờ sau.

**A3. Chữ kịch bản (hai chỗ, chủ kênh chọn; tôi không tự đổi).**
- 05-15 "Hayek, **nhà tư vấn do ngân hàng thuê**": e46 viết "nur als Berater **für** die Banken tätig" (chỉ là cố vấn cho các ngân hàng). "Do ngân hàng thuê" chỉ có ở SRF/c07 (c32) như suy diễn, không có chữ nào trên trang. Gloss của plan đã ghi đúng ("cố vấn cho các ngân hàng") nên lời và gloss lệch nhau. Phương án: (a) sửa lời thành "nhà tư vấn cho các ngân hàng" (khớp e46, nên bám); (b) giữ, thêm "theo SRF"; (c) giữ nguyên. **Khuyến nghị (a).**
- 05-21 "Mình nghiêng về cách đọc đó hơn là câu chuyện chiếc Swatch cứu ngành.": câu `opinion` không có "theo mình" (R2, R12.6 yêu cầu); plan đang cờ. Phương án: (a) giữ, đã cờ (ngôi "mình nghiêng về" nói rõ đây là ý riêng; 05-14, 05-24, 05-25 đã có "theo mình" ba lần, bốn lần nghe như công thức); (b) "Theo mình, cách đọc đó nhỉnh hơn câu chuyện chiếc Swatch cứu ngành." (đổi nghĩa nhẹ: "nghiêng về" → "nhỉnh hơn"). **Khuyến nghị (b)** theo luật "luật thắng khẩu vị"; (a) chấp nhận được nếu bạn muốn giữ giọng.
- Nếu đổi chữ: `audio.stale` ở câu đó, tôi ghi vào `timing_note`; bạn render lại `s_015.mp3` / `s_021.mp3`, mọi `start` sau đó là ước lượng cho tới khi render.

**A4. `script-trace.md` là bản cũ** (17 dòng / 34 hàng / 489 chữ; script nay 14 dòng / 27 câu; còn cột `ảnh đồng hồ` e42–e44; thiếu c17, c18, c19, c45 theo câu mới). Trace của người viết, tôi chỉ căn lại khi bạn đồng ý: giữ claim và kind, một hàng một câu, ảnh theo desk đã chốt ở A1/A2. **Khuyến nghị: đồng ý** (không thì `check_plan.py` không bao giờ về 0).

## B. Lỗi của plan (tôi tự sửa)

1. **Số liệu phủ ảnh sai**: "dải dài nhất 7 câu (~16 s)" → thực 22.3 s (05-11 sau khi rơi đến 05-14). Số còn lại (7/27 rơi mới, 20/27 có ảnh, 7 bàn trống, 10 câu nét trên ảnh, 20 câu nét giấy, 12 nét) đã đếm lại từ JSON, đúng. Sẽ tính lại sau khi đổi desk.
2. **05-15, mô tả `target` sai vị trí**: plan ghi "die Mehrheit am fusionierten Konzern (cuối dòng 3, kèm "Im Jahr 1985" đầu dòng 3)". Trên e46, "Im Jahr 1985 übernahm er mit" nằm **cuối dòng 2**, dòng 3 là "anderen Investoren zusammen die Mehrheit am fusionierten Konzern." Sửa: gạch từ "Im Jahr 1985" tới hết "Konzern" (một nét hai dòng), để năm nằm trong nét.
3. **05-1, hai ảnh rơi cùng 0.0 s** (hai tiếng `paper` trùng). Quy ước: ảnh thứ hai cùng câu rơi sau ảnh đầu ~0.7 s. Sửa e53 → 0.7 s.
4. **Margin nét mực với thời điểm ước lượng**: mọi nét bắt đầu từ khoá − 0.6 s. Với từ khoá nằm sâu trong câu dài (05-9 "ETA" 4.4 s sau đầu câu, 05-15 "đa số vốn" 4.65 s, 05-16 …) sai số ước lượng theo ký tự lớn hơn 0.6 s. Nới tối thiểu thành từ khoá − 1.0 s cho các nét ở sâu hơn 3 s trong câu (05-9, 05-15), cho đến khi có `words.json`.
5. **`focus` e53 ở 05-2, 05-3, 05-6** (xem A1): chuyển sang e38.
6. **05-19, cờ "e38 rơi lại một câu trước"**: đúng luật (tối đa một câu sớm). Giữ; `clear` e38 ở 05-9 rồi rơi lại ở 05-19 là chủ ý.
7. Cờ lỗi thời sau khi có e65–e67: các cờ `thiếu ảnh` 05-10, 05-12, 05-13, "chưa có trang Donzé cho c41", "không trang nào nói ba hãng cùng tập đoàn" cần đóng/thu hẹp; "Cần người xem 3" bỏ (a)(b)(c)(f).
8. **`trace_note` / `Cần người xem 1`** ("Trace lỗi thời, chặn duyệt") giữ cho tới khi A4 xong.

## C. Thiếu cho builder

1. `ink_plan` (nét giấy) chỉ có `draws`, `from`, `until`; **không có `start`/`keyword`**, nên không kiểm được "mực chạy quá cuối chương" cho 05-27 (câu cuối, ~3.2 s, TAIL = 0.8 s trong `build_part.py`). Cần `doodles.py` vẽ gYou xong trước `end + 0.8 s`; ghi lại khi có `words.json`. (Cùng thiết kế với chương 04; không đổi schema ở đây, báo để builder biết.)
2. Chưa có `voice-parts/`, `voice.mp3`, `words.json`: mọi `start`, `dur`, `keyword_est` là ước lượng. Sau render: đo lại bằng ffprobe, căn từ, rồi đổi `timing` từ `estimated`.
3. Nét giấy 05-5/05-6 ("1.600 → 284", "< 1/5") và 05-13 ("≈ 18%") có số suy từ lời; `1/5`, `≈ 18%` đã nằm trong lời nói; không cần nhãn `hình phác`.

## Đã kiểm, không có vấn đề

- Câu đúng thứ tự, `vi` bằng script; marks nằm trong câu, sau lúc ảnh rơi; mọi `evidence` tồn tại; ý kiến 05-14/24/25 có "theo mình"; mực `opinion` đỏ, `fact` đen; chuyển ý không có nét.
- "khoảng một nghìn sáu trăm" khớp e38 "près de 1'600", không phải "hơn 1.600" của c36 (đúng theo e38). Số 850/1985, 284/1986, "bénéficiaire en 1986 … pour la première fois depuis de nombreuses années" có trên e38 và đúng chỗ plan ghi.
- Segments 41.37 / 35.72 / 40.49 s, cắt ở ranh giới câu, không đoạn nào mở bằng đại từ thiếu danh từ.
- `Phủ ảnh`, `Cờ` khớp JSON, trừ mục B1.
- Điều tôi thấy ngoài phạm vi (cho chủ kênh biết): Donzé tr. 13 viết rationalisation giúp **tập đoàn** "redevenir bénéficiaire depuis 1984", còn lời chương nói Omega có lãi 1986; hai mốc ở hai tầng khác nhau (tập đoàn vs Omega), không mâu thuẫn, nhưng đừng để một câu nào nói "tập đoàn có lãi 1986".

## Chưa kiểm

- Không nghe được âm thanh (chưa có voice). Mọi thời điểm là ước lượng.
- Không mở lại Journal de Genève (12.11.1985, 24.10.1987, 2.3.1988), Laudatio gốc, SRF gốc; dựa trên ảnh chụp trong evidence và research.
- Không chiếu ảnh lên khung 9:16 thật; e46 (672×105 px) vẫn là rủi ro mềm.
- Trang lịch sử của Swatch Group ghi 1985 (c19): chưa mở/chụp được.
- Cùng họ model với agent lập plan; độc lập về phiên và tài liệu, không độc lập về cách đọc.

## Tình trạng sau khi sửa

| Mục | Tình trạng |
|---|---|
| A1 desk | **Đã sửa** (chủ kênh: dùng e65–e67, giữ e53). 05-9 e09+e65 (bỏ e07 khỏi câu này), 05-10 e66, 05-11 giữ e65/e66 (bỏ e18), 05-12 e07, 05-13 e67 (hai nét), 05-14 giữ e67. Thu thêm **e68** (Donzé tr. 42, Omega: ngừng làm máy 1985 + giảm mẫu = rationalisation → có lãi "vers 1986") cho vế "hợp lý hoá" của 05-20. Ảnh mới rơi 7 → 10 câu; dải dài nhất 21 s (hook, mực giấy làm hình) và 20,8 s (cuối chương, chủ ý). |
| A2 05-16 | **Đã sửa** (giữ e39): gloss "laudatio 1996: 1986 được bổ nhiệm chủ tịch"; giấy "trang hãng: 1985 ≠ laudatio 1996: 1986"; cờ `thiếu ảnh` giữ cho nguồn 1985 (mở). |
| A3 chữ | **05-15 đã đổi** thành "nhà tư vấn cho các ngân hàng" (`script.vi.txt`, `chapters.json`, trace); `audio.stale` ở 05-15, ghi trong `timing_note`: **render lại `s_015.mp3`**. 05-21 chủ kênh giữ nguyên, cờ giữ. |
| A4 trace | **Đã căn lại** 27 hàng (claim, kind giữ; ảnh theo desk mới; ghi chú theo câu). |
| B1 | Đã sửa số dải dài nhất và dựng lại `Phủ ảnh` từ JSON (10/27 rơi mới, 22/27 có ảnh, 5 bàn trống, 14 câu nét trên ảnh, 17 câu nét giấy, 20 nét). |
| B2 | Đã sửa `target` e46 05-15 (nét một mạch từ "Im Jahr 1985" đến "Konzern", hai dòng). |
| B3 | Đã sửa: e53 rơi 0,7 s sau e38. |
| B4 | Đã nới: nét sâu trong câu (05-9 ETA, 05-13 phi kim loại, 05-15 đa số vốn) bắt đầu từ khoá − 1,0 s. |
| B5 | Đã sửa `focus` e38 ở 05-2, 05-3, 05-6. |
| B6–B8 | Cờ cũ đóng/thu hẹp theo desk mới; `Cần người xem` viết lại; trace_note cập nhật. |
| C1–C3 | Còn mở, báo builder: nét giấy chưa có thời điểm; chưa voice/`words.json`. |
| Mở | Render giọng (27 file, `s_015` đã đổi chữ); căn từ; ảnh trang Swatch Group ghi 1985 (c19); Journal de Genève gốc; e46 ở 9:16. |

`check_plan.py`: exit 0 (27 câu, 20 nét, 10 câu có ảnh rơi). `check_evidence.py`: exit 0 (62 ảnh, thêm e65–e68).

### Vòng 2 (2026-12-16, sau phản hồi của chủ kênh)

| Mục | Tình trạng |
|---|---|
| Giọng, căn từ | Chủ kênh thu sau khi kịch bản chốt; thời điểm chỉ xác định được sau khi có audio và căn từ, đến lúc đó là ước lượng. |
| 05-16, nguồn 1985 | Ghi rõ "không tìm được ảnh" trong cờ 05-16 và `Cần người xem` 2. |
| Dải mở đầu 21 s | Chủ kênh yêu cầu thêm ảnh. Dùng e68 ("réduction drastique du nombre de modèles") rơi ở 05-2 khi e53 rời bàn: dải đầu còn 15,6 s (6.11→21.69). Không có trang nào khác chứa 850, 284 hay mốc có lãi; ảnh đồng hồ 1980 không tìm được (Commons trả kết quả nghèo). Còn mở: dùng e49–e52 `minh hoạ` ở 05-4…05-6 (chủ kênh quyết). Dải dài nhất giờ là 20,8 s ở cuối chương (hỏi và rào đón, chủ ý). |

`check_plan.py` exit 0: 27 câu, 21 nét, 11 câu có ảnh rơi.

**Vòng 2b (chủ kênh chọn thêm ảnh đồng hồ `minh hoạ` theo giai đoạn):** 05-4 e49 (850 mẫu), 05-5 e50 (284 mẫu), 05-7 e52 (có lãi, mẫu cơ; không dùng quartz để không đọc ngược ý chương trước). Mỗi ảnh rời khi ảnh giai đoạn sau rơi, bàn luôn ≤ 2. Nhãn tay "minh hoạ", lời không nói nhãn. Ảnh có rủi ro cần chủ kênh biết: e49, e50 trông như chụp lại từ trang in (rủi ro bản quyền ảnh gốc chưa xác minh, theo evidence.md); e52 là ảnh cửa hàng đồ cổ 900×900. Dải đầu 15,6 s → còn 4,8 s (16.85→21.69). Ảnh mới rơi 11 → 14/27. `check_plan.py` exit 0.
