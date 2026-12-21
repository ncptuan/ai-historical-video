# PS-06 chương 01 — Siêu thị bộ máy — review kế hoạch dựng

Người review: Claude (Sonnet 5.5), agent thứ hai theo R11.1 (không lập kế hoạch này), chạy không giám sát (`AUTO_WORKFLOW=1`), 2026-12-21. Đã mở lại các ảnh e23–e28, e32, e33, e24, e25, e45, e46, e60 để đối chiếu chữ trên ảnh với lời; mở các PDF gốc của COMCO để cắt ảnh mới.

## Kết luận

Kế hoạch dùng được sau khi sửa. Lời, ảnh và nét mực khớp nhau ở phần lớn các câu; các lỗi nặng nhất là lỗi cấu trúc của chính kế hoạch (JSON lệch schema mà builder và `check_plan.py` đọc) và sáu chỗ "thiếu ảnh" mà nguồn công khai cho phép đóng. Đã sửa các mục B và C, đã thu thêm 3 vết cắt (e67, e68, e69) cho 6 câu. Còn 5 mục A chờ chủ kênh. Kế hoạch **chưa được duyệt** (chỉ chủ kênh duyệt).

Cái `check_plan.py` báo trước tiên: sau khi sửa JSON thì chỉ còn một lỗi: `script-trace.md has 29 rows for 43 sentences`. Đó là trace cũ lệch với lời đã sửa ở bước viết (kịch bản đổi sau trace), không phải lỗi của plan; sửa trace cần chủ kênh đồng ý (A1). Lời trong `chapters.json` khớp từng câu của `script.vi.txt`, số câu = số file `s_*.mp3` = 43, tổng giọng 243,56 s khớp `voice.mp3`.

## A. Cần chủ kênh quyết

**A1. `script-trace.md` lệch số câu (29 hàng, lời có 43 câu).**
Ở đâu: cả file; hàng 5.2, 6.3, 7.2 không còn câu nào ứng; từ dòng 8 trace còn là bản cũ (nói "ba chuyện"). Cột `evidence` trống.
Phương án: (a) cho agent căn lại trace theo 43 câu, giữ nguyên claim id và kind; (b) chủ kênh/người viết tự căn; (c) để nguyên, chấp nhận `check_plan.py` báo lỗi.
Khuyến nghị: (a). Chưa làm vì skill chỉ cho sửa trace khi chủ kênh nói có.

**A2. 01-37: ảnh nói hẹp hơn lời.**
Lời: "Còn các hãng độc lập và COMCO nói cả ngành đang dựa vào ETA, nên rút tay đột ngột là dùng vị thế để ép người khác." Ảnh e33@2 (swissinfo 25.10.2013) ghi: "other Swiss watch companies, some of whom do not have the capacity to make their own parts, would suffer". Ảnh không nói "cả ngành dựa vào ETA" và không nói "ép người khác"; hai ý đó nằm ở c26 (e19, đã dùng ở 01-33).
Phương án: (a) giữ pick và cờ (hiện tại); (b) đổi lời thành "...nói một số hãng không đủ năng lực tự làm linh kiện sẽ chịu thiệt" (sửa chữ kịch bản, việc của chủ kênh); (c) bỏ e33@2, dùng e19@2.
Khuyến nghị: (b), vì ảnh và lời cùng nói một việc. Chưa làm: chỉ chủ kênh đổi chữ.

**A3. Mở đầu không có ảnh.**
01-1 dài 7,9 s, bàn trống, chỉ có chữ viết tay đỏ "ngừng bán = ?"; ảnh đầu tiên (e60) rơi ở 7,94 s. Dãy bàn trống dài nhất là 01-41 đến 01-43, 11,7 s ở cuối chương (chữ viết tay).
Phương án: (a) giữ, vì R2 cấm lấp bằng ảnh chỉ "trông giống"; (b) chủ kênh đưa ảnh thật cho câu mở đầu (ví dụ ảnh ETA e30 chụp 2009 đã nằm ở 01-3, có thể kéo lên đầu có nhãn "chụp 2009"); (c) rút câu.
Khuyến nghị: (a) cho đoạn cuối (câu chuyển), (b) nếu chủ kênh muốn có hình ngay giây đầu. Lệch nhịp ở mở đầu là chuyện của người xem, không phải lỗi nguồn.

**A4. "Bàn dày lên" chưa thành hình.**
Dòng Cảm xúc ghi "đầy dần (bàn dày lên)". Số ảnh trên bàn thật chỉ lên đến 3 (01-4, 01-16, 01-17, 01-19, 01-25, 01-26), vì mỗi nhóm ảnh bị dọn trước khi nhóm sau đến. Kế hoạch cũ gán "đầy" cho những câu chỉ có 1 ảnh; đã đổi mật độ theo đúng số ảnh (33 trên 43 câu đổi nhãn).
Phương án: (a) chấp nhận bàn thưa hơn (hiện tại); (b) giữ ảnh lâu hơn trước khi dọn (dễ rối chữ); (c) sửa dòng Cảm xúc.
Khuyến nghị: (a) và (c).

**A5. Dòng dịch cho chữ Đức và Anh trên ảnh.**
Mọi ảnh chữ ở chương này là tiếng Đức hoặc Anh. Đã thêm trường `gloss` cho 29 trên 30 nét (nét còn lại là chữ "ETA" trên mặt tiền, không cần dịch). Bản dịch do agent làm, chưa ai kiểm.
Phương án: (a) hiện gloss tiếng Việt cạnh nét mực; (b) không hiện, người xem tin lời kể.
Khuyến nghị: (a), vì lời trích dẫn của COMCO là bằng chứng. Chủ kênh kiểm bản dịch.

**Việc đã làm theo khuyến nghị, chủ kênh xác nhận hoặc huỷ** (ghi trong `decision-log.md`):
- 01-11: câu tháng 7.2011 không có ảnh, trong khi e24 đang nằm trên bàn và có chữ "independent brands are furious". Đã thêm nét. Vế "chủ yếu vì thời gian chuyển tiếp quá ngắn" không có chữ trên ảnh; đã ghi cờ.
- 01-14, 01-15: ảnh e68 (trang 106 quyết định COMCO 21.10.2013, Rz 450): Ban thư ký nói Sellita tự làm bộ máy ở quy mô công nghiệp và "bezieht eine grosse Anzahl" bộ máy ETA. 01-16: e69 (cùng trang, Rz 451): Sellita nói cuối 2010 chưa tự làm đủ nên "gezwungen … zuzukaufen".
- 01-24: e67 (trang 92, Ziff. 3a của thoả thuận đầu evR I): 70% (2014–15) đến 20% (2020–21). Ảnh còn 55% và 40% mà lời không nói; đó là bản không được duyệt (đã ghi cờ).
- 01-25: e27@2 (e27 hạ cánh lần hai) để có "85-95 per cent of 2010 levels" trước mặt khi nói "mức đang áp dụng"; e46 không có số này.

## B. Lỗi của kế hoạch (đã sửa, không hỏi)

- JSON lệch schema: `lands` dùng `id` thay vì `evidence`; `clear` và `sfx` là chuỗi thay vì `{evidence, at, how}` và `{sound, at}`; builder và `check_plan.py` không đọc được (`check_plan.py` dừng ngay bằng `KeyError: 'evidence'`).
- Ảnh hạ cánh 0,3 s TRƯỚC câu (20 chỗ): luật là rơi trong câu; đã đặt bằng giờ đầu câu, ảnh thứ hai cách 0,7 s.
- Mật độ ghi theo cảm xúc chứ không theo số ảnh trên bàn (33/43 câu); đã tính lại từ bàn.
- Từ khoá viết bằng chữ số ("80", "85", "2012") không có trong lời (lời viết "tám mươi"…); đã đổi sang đúng chữ nghe được, giữ giờ từ `words.json`. Hai từ khoá khác ("Công", "các lượng") là nhận sai của ASR, đã đổi sang chữ trong lời.
- Âm bút: nhóm chữ viết tay (`ink`) có `pen` nhưng không có nét; theo luật mỗi `pen` là một nét trên ảnh nên đã bỏ khỏi `sfx` (xem C2).
- Đoạn dựng mở bằng đại từ hoặc từ nối thiếu danh từ: 01-32 ("COMCO không loại trừ cắt về sau" mở đoạn, nội dung nối 01-31), 01-37 ("Còn các hãng…"). Đổi biên: 01-23–01-30, 01-31–01-35, 01-36–01-43 (31–40 s).
- Cờ cũ nói "thiếu ảnh" cho 01-11, 01-14, 01-15, 01-16, 01-24, 01-25 trong khi nay đã có ảnh: đã thay bằng cờ giải thích ảnh. `plan.md` dựng lại từ JSON (bảng, `Phủ ảnh`: 22/43 câu có ảnh mới rơi; 30 nét mực, `Cờ`).
- Cờ 01-30 và 01-39/01-40: nội dung đúng (ý kiến nằm trong khối "Theo mình" mở ở 01-38; 01-30 là lời nhắc), giữ.

## C. Builder còn thiếu

- **C1** Giờ bắt đầu và độ dài của từng nhóm `ink`: chưa có trong JSON, nên không kiểm được nét cuối chương (01-43 "ai thắng?") có kéo qua giọng + 0,8 s hay không. Cần trường `ink[].start` và `ink[].dur`.
- **C2** `sfx` cho việc viết tay: schema chỉ có `pen` cho nét trên ảnh. Cần một âm riêng cho `ink` hoặc chủ kênh nói không cần.
- **C3** `clear[].how`: đang đặt `fade` cho mọi chỗ (kế hoạch cũ không có). Builder cần danh sách giá trị hợp lệ.
- **C4** `gloss` mới thêm; builder cần biết đặt dòng dịch ở đâu và hiện bao lâu (không được đè lên ảnh, R6.1.9).
- **C5** Vị trí ảnh mới: e67, e68, e69 ghi `pos` bằng lời ("dưới e27", "cạnh e46"); builder cần toạ độ hoặc quy tắc xếp.
- Không có nét nào của chương này phải kẹp vào giờ ảnh rơi (`clamped_to_landing`); mọi nét bắt đầu đúng từ khoá trừ 0,15 s.

## Tình trạng sau khi sửa

| Mục | Trạng thái |
|---|---|
| A1 trace | mở, chờ chủ kênh |
| A2 01-37 | mở, chờ chủ kênh |
| A3 mở đầu 7,9 s | mở, chờ chủ kênh |
| A4 bàn dày lên | mở, chờ chủ kênh |
| A5 gloss | đã thêm bản dịch, chờ chủ kênh kiểm |
| 01-11, 01-14–16, 01-24, 01-25 | đã sửa (ảnh mới e67–e69, e24, e27@2); chờ chủ kênh xác nhận |
| 01-20 (thoả thuận riêng của Swatch 2013, c26) | còn thiếu ảnh; xem `gaps.md` |
| B (schema, hạ cánh, mật độ, từ khoá, biên đoạn, `plan.md`) | đã sửa; `check_plan.py` chỉ còn lỗi trace |
| C1–C5 | mở |

## Chưa kiểm

- Không nghe âm thanh; thời điểm nét lấy từ `words.json` (ASR) và chưa đối chiếu với tai.
- Không kiểm nét mực cuối chương (C1).
- Ảnh e03, e04, e30, e62 đã đọc nhãn "chụp năm"; không kiểm giấy phép từng ảnh ngoài cột `ref` của `evidence.md`.
- Vết cắt mới e67–e69 mở và đọc ở dạng ảnh; chưa kiểm ở khung 9:16 thật (chữ cỡ vừa, rộng 880–965 px).
- Không mở lại bài swissinfo gốc cho e23–e28, e32, e33; chỉ đọc ảnh đã cắt.


## Vòng 2: sau ý kiến của chủ kênh về video (2026-12-21, chế độ review video)

Giữ nguyên các mục A, B, C ở trên; chỉ đối chiếu phần plan đã đổi sau giọng thu lại và ý kiến render-prep.

**B, đã sửa**
- **B-giờ:** `audio_total` và `voice_mp3` ở đầu `chapters.json` vẫn là giờ giọng cũ, trong khi các câu đã tính lại. Đã đổi sang độ dài thật của `voice.mp3` (ffprobe): ch01 244,24 s, ch02 171,53 s, ch03 209,41 s; `diff_vs_voice` = 0. `timing_note` ghi thêm giờ đã tính lại theo giọng mới.

**Đối chiếu ý kiến chủ kênh**
- **Mở đầu 0–4 s (ý chủ kênh render-prep).** `plan.md` đã ghi `draw` cho 01-1: nhà máy từ 0,2 s, bánh răng từ 1,4 s, dấu hỏi đỏ. Nhưng `doodles.py` và nhóm `gA` trong `chapters.json` vẫn là bản cũ: nét đầu tiên là chữ "ngừng bán = ?" lúc 4,6 s, ảnh đầu (e60) rơi 7,87 s. Nghĩa là nếu dựng ngay thì 0–4,6 s vẫn trắng. Đây là việc của bước dựng (viết lại `doodles.py` theo `draw`), không phải lỗi kế hoạch; ghi lại để bước dựng không bỏ sót. 13 mục `draw` có `at_s: null` (chưa có giờ): bước dựng lấy giờ từ `words.json` theo `keyword`.
- **Chữ viết tay đã có ở 01-1, 01-9, 01-17, 01-20, 01-22, 01-30, 01-34, 01-35..43**; 8 câu có `draw`. Không còn câu nào dài hơn 5 s mà bàn trống và không có nét nào.
- **Vòng tròn trên ảnh dày chữ (R6.2):** đã kiểm cả chương; mọi mark trên ảnh `chữ` là `highlight` hoặc `underline`. Trường `type_cu` còn ghi loại cũ (`circle`/`link`) ở một số mark; chỉ để tham khảo, builder phải đọc `type`.

**C, mới**
- **C6** `check_plan.py` chưa biết các nhóm mực độc lập (`ink`): báo "clears gX which is not on the desk" và "N pen sounds for 0 marks" cho các câu có nhóm mực (id nhóm ở `clear`, `sfx` có `ink: true`). Đây là hai kiểu mục của nhóm mực, không phải ảnh, nên tôi để nguyên và không đưa id nhóm vào `desk` (sẽ làm sai `desk`/mật độ). Cần sửa script (ngoài phạm vi chạy tự động) cho bỏ qua `ink: true`. Kiểm tay: id nhóm được dọn đúng ở câu sau, và `sfx` `pen` kèm `ink: true` khớp từng nét.
- **C7** `draw[].at_s` là `null` ở nhiều mục: bước dựng lấy giờ theo `keyword` trong `words.json`.
- **C1 cũ đã đóng:** JSON giờ có `t0`/`t1` cho từng nét mực, kiểm được nét cuối chương (xem trên).

**Chưa kiểm ở vòng này:** không nghe lại giọng mới; không dựng khung hình nên chưa thấy còn trắng hay không; `script-trace.md` vẫn lệch số câu, chờ chủ kênh (A1).
