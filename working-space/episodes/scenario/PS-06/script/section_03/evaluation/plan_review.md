# PS-06 chương 03 — Hết hạn — review kế hoạch dựng

Người review: Claude (Sonnet 5.5), agent thứ hai theo R11.1 (không lập kế hoạch này), chạy không giám sát (`AUTO_WORKFLOW=1`), 2026-12-21. Đã mở lại các ảnh e06, e12, e22, e48, e49, e47, e56 và các PDF gốc COMCO 2019 và 2020, báo cáo Nivarox 2022 (để tìm đoạn cho 03-35).

## Kết luận

Kế hoạch dùng được sau khi sửa. Đây là chương nhiều nguồn nhất và các pick trên quyết định COMCO khớp chữ ảnh. Lỗi nặng nhất vẫn là cấu trúc JSON (như chương 01 và 02) và bảy câu "thiếu ảnh", trong đó năm câu nguồn công khai cho phép đóng. Đã đóng 03-6, 03-8, 03-13, 03-24, 03-33 bằng 5 vết cắt mới (e70, e71, e73, e74, e75). Còn 5 mục A, và một khoảng trống (03-11). Kế hoạch **chưa được duyệt**.

`check_plan.py` sau khi sửa: chỉ còn `script-trace.md has 34 rows for 37 sentences` (A1). Lời khớp 37 câu, 37 file `s_*.mp3`, tổng giọng 208,42 s khớp `voice.mp3`.

## A. Cần chủ kênh quyết

**A1. `script-trace.md`: 34 hàng cho 37 câu.** Dòng 12 của lời có 7 câu, trace chỉ có 5 hàng; trace thiếu hàng 1.3; cột `evidence` trống. Phương án: (a) agent căn lại, giữ claim và kind; (b) chủ kênh căn; (c) để nguyên. Khuyến nghị (a); chưa làm vì cần chủ kênh nói có.

**A2. 03-31: ảnh minh hoạ e56 dưới câu về Nivarox.**
Lời: "Còn một mảnh nhỏ chưa xong: bộ phận điều chỉnh của Nivarox." Ảnh e56: bánh cân bằng và dây tóc của Seiko 5 (theo mô tả Commons), nhãn "minh hoạ", không phải bộ phận của Nivarox. Chữ thật cho "bộ phận điều chỉnh" là e47 (ở 03-32).
Phương án: (a) giữ e56 với nhãn "minh hoạ" (hiện tại); (b) bỏ e56, để câu 03-31 trên bàn trống; (c) đổi sang e47 sớm một câu.
Khuyến nghị: (a), vì chủ kênh đã yêu cầu ảnh này ở bước evidence để người xem thấy độ mảnh của dây tóc. Không đề xuất câu "ảnh minh hoạ" trong lời.

**A3. 03-35: ảnh chỉ có một nửa câu.**
Lời: "Báo cáo thấy dấu hiệu vi phạm nhẹ nhưng không xin mở điều tra vì không tương xứng, và không kết luận Nivarox sai." Ảnh e22 (Rz 25, báo cáo 6.12.2022): "das Sekretariat entschied, die Vorabklärung aus Verhältnismässigkeitsgründen … einzustellen". Vế "dấu hiệu vi phạm nhẹ" (c45) không có trên ảnh; tôi đã đọc lại báo cáo (PDF 6.12.2022) và không thấy một đoạn nào nói "nhẹ" bằng một cụm riêng (kết luận nằm rải ở Rz 232–242).
Phương án: (a) giữ lời, mark chỉ trên vế có chữ ("không xin") và cờ (hiện tại); (b) bỏ vế "dấu hiệu vi phạm nhẹ" khỏi lời; (c) cắt Rz 232–242 và đọc lại (việc của bước evidence).
Khuyến nghị: (a) nếu chủ kênh chấp nhận một nửa câu không có ảnh, còn không thì (b).

**A4. 03-2: ảnh e05 (Cité du Temps, chụp 2020) không chứng minh gì.** Cảnh nền "tập đoàn", nhãn "chụp 2020". Phương án: giữ làm nền hoặc bỏ. Khuyến nghị: bỏ (bàn chỉ còn e60). Chưa làm vì chọn ảnh là việc chủ kênh.

**A5. Dòng dịch.** 29 trên 32 nét có `gloss` (3 nét còn lại là số hoặc chữ ký hiệu). Bản dịch do agent làm, chủ kênh kiểm. Khuyến nghị hiện gloss.

**Việc đã làm theo khuyến nghị, chủ kênh xác nhận hoặc huỷ** (ghi trong `decision-log.md`):
- 03-6: e70, cắt từ trang 42 quyết định 16.12.2019, Ziff. 4: "gelten längstens für die Dauer des Verfahrens … höchstens aber bis zum 31. Dezember 2020". 03-8: cùng ảnh, nét "für die Dauer des Verfahrens" cho "COMCO chưa phán quyết cuối cùng" (chữ gần nhất; ảnh không ghi đúng "chưa phán quyết cuối").
- 03-13: e75, đuôi Rz 135 quyết định 13.7.2020: "die Knappheit von mechanischen Uhrwerken aufgrund der sinkenden Nachfrage entschärfte" cho "hết khan hiếm vì cầu giảm". Ảnh bắt đầu giữa câu.
- 03-24: e73 (Rz 152, lời Swatch: tính "selektiv zulasten der Swatch Group") và e74 (Rz 154, COMCO: "für alle Marktteilnehmer in gleicher Weise berechnet"). e74 rơi theo lời "COMCO đáp", không cách e73 0,7 s (lệch quy tắc 0,7 s có chủ ý; đã ghi cờ).
- 03-33: e71, Rz 68 quyết định 13.7.2020: hành vi của Swatch/Nivarox về assortiments "nicht von Bedeutung" cho thủ tục xem lại. Không phải từng chữ "COMCO chỉ xét bộ máy của ETA"; Rz 66 nói rõ hơn nhưng nằm vắt hai trang, chưa ghép (cờ).

## B. Lỗi của kế hoạch (đã sửa)

- JSON lệch schema (`lands.id`, `clear` và `sfx` là chuỗi); đã chuẩn hoá. 22 ảnh hạ cánh trước câu 0,3 s; đã đặt trong câu.
- Mật độ: 29 trên 37 câu đổi theo số ảnh trên bàn. Đỉnh bàn là 4 ảnh (03-6, 03-24, 03-33).
- Từ khoá chữ số: "6" đổi thành "sáu"; "Công" (ASR nhận sai "COMCO") đổi thành "COMCO". Hai nét (03-5 "đầu", 03-18 "Đứng") nằm ở từ đầu câu, không có 0,15 s đệm; đã kẹp vào giờ ảnh rơi (`clamped_to_landing`). Giờ là ASR, chưa nghe.
- Đoạn dựng mở bằng đại từ: 03-32 ("Đó là lò xo…") và 03-33 ("Nó không nằm trong…") mở đoạn cũ, danh từ ở đoạn trước. Đổi biên: 03-1–03-8, 03-9–03-16, 03-17–03-24, 03-25–03-30, 03-31–03-37 (32–50 s). 03-25 ("COMCO chỉ công bố khoảng…") và 03-9 ("Swatch gọi quyết định…") mở đoạn nhưng vẫn đọc được vì danh từ nằm trong câu.
- Cờ cũ "thiếu ảnh" cho 03-6, 03-8, 03-13, 03-24, 03-33 đã thay bằng cờ giải thích ảnh. Cờ 03-12 ("e12 hạ cánh sớm một câu so với pick") đúng, giữ.
- `plan.md` dựng lại từ JSON: 23 trên 37 câu có ảnh mới rơi; 32 nét mực.
- Ghi chú không sửa: 03-15 lời nêu tên "Andreas Heinemann" mà ảnh e40 cắt cụt dòng tên (chỉ thấy "Heinemann." ở cuối đoạn trước, theo `evidence.md`). Ảnh chứng minh lời trích, không chứng minh người nói. Đây là giới hạn của ảnh đã cắt; cần chụp lại rộng hơn (xem `gaps.md`).

## C. Builder còn thiếu

C1 giờ và độ dài `ink` (kiểm nét cuối 03-37 "ai trả lời?"), C2 âm cho nét viết tay, C3 giá trị `clear[].how` (đặt `fade`), C4 chỗ và thời gian hiện `gloss`, C5 toạ độ cho ảnh mới e70, e71, e73, e74, e75 (hiện `pos` bằng lời). C6: `lands[].at` của e74 đặt theo lời nói, khác quy tắc 0,7 s.

## Tình trạng sau khi sửa

| Mục | Trạng thái |
|---|---|
| A1 trace | mở |
| A2 e56 | mở, chờ chủ kênh |
| A3 03-35 | mở, chờ chủ kênh |
| A4 e05 | mở, chờ chủ kênh |
| A5 gloss | đã dịch, chờ kiểm |
| 03-6, 03-8, 03-13, 03-24, 03-33 | đã đóng bằng e70, e71, e73, e74, e75; chờ chủ kênh xác nhận |
| 03-11 (Swatch cân nhắc kiện đòi bồi thường, c22) | còn thiếu ảnh: xem `gaps.md` |
| B | đã sửa |
| C1–C6 | mở |

## Chưa kiểm

- Không nghe âm thanh; giờ nét từ ASR.
- Không kiểm nét mực cuối chương (C1).
- Vết cắt mới e70–e75 mở và đọc dưới dạng ảnh; chưa kiểm ở khung 9:16 thật. e75 là đuôi của một đoạn, e74 bắt đầu giữa câu.
- Không mở lại bài swissinfo gốc cho e38–e41; chỉ đọc ảnh đã cắt. Có tải HTML bài 19.12.2019 để tìm câu về "damages" (03-11): câu có trong bài, chưa chụp được (xem `gaps.md`).


## Vòng 2: sau ý kiến của chủ kênh về video (2026-12-21, chế độ review video)

Giữ nguyên các mục A, B, C ở trên; chỉ đối chiếu phần plan đã đổi sau giọng thu lại và ý kiến render-prep.

**B, đã sửa**
- **B-giờ:** `audio_total` và `voice_mp3` ở đầu `chapters.json` vẫn là giờ giọng cũ, trong khi các câu đã tính lại. Đã đổi sang độ dài thật của `voice.mp3` (ffprobe): ch01 244,24 s, ch02 171,53 s, ch03 209,41 s; `diff_vs_voice` = 0. `timing_note` ghi thêm giờ đã tính lại theo giọng mới.

**Đối chiếu ý kiến chủ kênh**
- **Mở đầu 0–4 s:** nhóm `i03_001` bắt đầu 0,3 s, ảnh e60 rơi 3,37 s, e05 rơi 4,07 s: không trống.
- Không còn `circle` nào trên ảnh chữ dày; 5 mark của chương đều là `highlight` hoặc `underline`.
- Nhóm mực cuối chương kết thúc 209,04 s, giọng hết 209,41 s + 0,8 s giữ = 210,21 s: không kéo qua cuối chương.
- Ý chủ kênh về 03-8 (giọng đọc như đùa) và chữ "cắt" đọc thành "cất": là việc của bước giọng đọc và `pronounce.json`, không sửa ở kế hoạch. Nếu chủ kênh muốn đổi lời 03-8 thì đó là quyết định lời, chưa có chỉ dẫn.
- **Vòng tròn trên ảnh dày chữ (R6.2):** đã kiểm cả chương; mọi mark trên ảnh `chữ` là `highlight` hoặc `underline`. Trường `type_cu` còn ghi loại cũ (`circle`/`link`) ở một số mark; chỉ để tham khảo, builder phải đọc `type`.

**C, mới**
- **C6** `check_plan.py` chưa biết các nhóm mực độc lập (`ink`): báo "clears gX which is not on the desk" và "N pen sounds for 0 marks" cho các câu có nhóm mực (id nhóm ở `clear`, `sfx` có `ink: true`). Đây là hai kiểu mục của nhóm mực, không phải ảnh, nên tôi để nguyên và không đưa id nhóm vào `desk` (sẽ làm sai `desk`/mật độ). Cần sửa script (ngoài phạm vi chạy tự động) cho bỏ qua `ink: true`. Kiểm tay: id nhóm được dọn đúng ở câu sau, và `sfx` `pen` kèm `ink: true` khớp từng nét.
- **C7** `draw[].at_s` là `null` ở nhiều mục: bước dựng lấy giờ theo `keyword` trong `words.json`.
- **C1 cũ đã đóng:** JSON giờ có `t0`/`t1` cho từng nét mực, kiểm được nét cuối chương (xem trên).

**Chưa kiểm ở vòng này:** không nghe lại giọng mới; không dựng khung hình nên chưa thấy còn trắng hay không; `script-trace.md` vẫn lệch số câu, chờ chủ kênh (A1).
