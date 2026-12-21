# PS-06 chương 02 — 75, 65, 55 — review kế hoạch dựng

Người review: Claude (Sonnet 5.5), agent thứ hai theo R11.1 (không lập kế hoạch này), chạy không giám sát (`AUTO_WORKFLOW=1`), 2026-12-21. Đã mở lại các ảnh e36, e43, e53, e55, e31, e10 và các PDF gốc COMCO 2016 (RPW 2016/4).

## Kết luận

Kế hoạch dùng được sau khi sửa. Phần số (lộ trình 75/65/55, thị phần ETA và Sellita) khớp ảnh. Hai chỗ lời và ảnh lệch nhau (02-8, 02-19), một câu có nguồn công khai nhưng chưa có ảnh (02-17), và cùng lỗi cấu trúc JSON như chương 01. Đã sửa B và C, đã thu e72 cho 02-17, đã đổi pick ở 02-8. Còn 6 mục A. Kế hoạch **chưa được duyệt**.

`check_plan.py` sau khi sửa: chỉ còn `script-trace.md has 30 rows for 31 sentences` (A1). Lời khớp 31 câu, 31 file `s_*.mp3`, tổng giọng 167,95 s khớp `voice.mp3`.

## A. Cần chủ kênh quyết

**A1. `script-trace.md`: 30 hàng cho 31 câu.** Dòng 5 của trace có 4 hàng, lời có 5 câu (thêm "COMCO chỉ công bố khoảng…"); cột `evidence` trống. Phương án: (a) agent căn lại, giữ claim và kind; (b) chủ kênh tự căn; (c) để nguyên. Khuyến nghị (a); chưa làm vì cần chủ kênh nói có.

**A2. 02-19: lời "Theo báo" mà ảnh là quyết định gốc COMCO, và hai bên không cùng ý.**
Lời: "Theo báo, lý do của COMCO là sửa lúc này sẽ đe doạ dự án của đối thủ." Ảnh e43 là Rz 129 quyết định 24.10.2016, tiếng Đức: "das öffentliche Interesse (der Marktteilnehmer) an der unveränderten Beibehaltung der evR … stärker zu gewichten … sodass dem Gesuch selbst bei Annahme einer wesentlichen Veränderung … nicht stattzugeben wäre" (lợi ích chung của các bên trên thị trường trong việc giữ nguyên thoả thuận nặng hơn lợi ích riêng của Swatch/ETA, nên dù có thay đổi đáng kể thì cũng không chấp thuận). Không có chữ "đối thủ" hay "dự án" trên ảnh, và ảnh không phải bài báo. Bài swissinfo 27.10.2016 có câu "would threaten the projects of competitors" nhưng bị banner cookie che hai lần (e43 thay cho nó; `evidence.md` mục Đã bỏ).
Phương án: (a) đổi lời thành "Theo quyết định của COMCO, lợi ích chung của thị trường khi giữ nguyên thoả thuận nặng hơn lợi ích riêng của Swatch." (khớp ảnh); (b) giữ lời "Theo báo" và đổi ảnh về bài swissinfo (cần chụp lại không bị banner); (c) giữ cả hai và chấp nhận ảnh nói khác lời.
Khuyến nghị: (a). Chưa làm vì chữ kịch bản là của chủ kênh; nếu chọn (a), phải thu lại `s_019.mp3` và mọi giờ sau nó cũ cho đến khi render lại.

**A3. 02-8: đã đổi pick, chủ kênh xác nhận.**
Kế hoạch cũ pick e36 (swissinfo 25.10.2013): "could reassess its decision if market conditions **deteriorate dramatically**" (xấu đi mạnh). Lời: "COMCO nói có thể xét lại nếu thị trường diễn ra **khác hẳn dự kiến**". Hai vế không trùng. Đã thêm e55 (thông cáo COMCO 15.7.2020, trang cắt có "falls sich die Marktverhältnisse nicht wie 2013 angenommen entwickeln würden") và đổi pick sang đó; e36 vẫn dùng cho 02-9 ("cushion the blow"). Giữ lời.
Giới hạn: e55 là thông cáo 2020 nhắc lại bảo lưu của 2013, không phải văn bản 2013; e53 (thông cáo 25.10.2013) không có vế này trong đoạn đã cắt. Cờ đã ghi.
Phương án: (a) giữ e55 (hiện tại); (b) về e36 và sửa lời thành "nếu thị trường xấu đi mạnh"; (c) giữ cả hai ảnh. Khuyến nghị (a).

**A4. 02-10, 02-21: ảnh e64 (bộ máy, "minh hoạ") không nói gì về câu.**
02-10 "vị trí của ETA và Sellita đổi chỗ": ảnh là một bộ máy trần (theo chú thích người đăng là ETA Valjoux 7750, trong ảnh không đọc được chữ). Người xem rút ra "đây là bộ máy ETA" chứ không phải "đổi chỗ". 02-21 "dây chuyền vẫn phải giữ sẵn": ảnh cũng không phải dây chuyền. R12.7: ảnh minh hoạ dưới câu nói như thể là vật thật.
Phương án: (a) bỏ e64 ở cả hai câu, để chữ viết tay; (b) giữ ở 02-10 (câu chuyển, nhãn "minh hoạ"), bỏ ở 02-21; (c) giữ.
Khuyến nghị: (b). Chưa làm vì chọn ảnh là việc chủ kênh. Không đề xuất câu "ảnh minh hoạ" trong lời (luật của chủ kênh).

**A5. 02-24, 02-25 chỉ có chữ viết tay.** Câu "một bên gánh chi phí giữ máy móc / bên kia là các hãng dựng nguồn riêng" không có ảnh nào chứng minh; 02-23 đến 02-25 là 11,7 s trên bàn trống. Chi phí giữ máy chỉ có lời hãng (e31 ở 02-20–02-22). Nguồn công khai cho "các hãng dựng nguồn riêng chưa kịp đứng vững" là thông cáo COMCO 2020 (e55, đã có), nhưng e55 nay đã ở 02-8; có thể dùng lại làm e55@2 cho 02-25. Phương án: (a) giữ chữ viết tay (hiện tại); (b) e55@2 cho 02-25 (đoạn "Konkurrentinnen von ETA ihre Auf- und Ausbaupläne nicht wie vorgesehen realisieren können"). Khuyến nghị (b), chưa làm vì cần chủ kênh nói sau khi thấy A3 (e55 đã dùng một lần).

**A6. Dòng dịch.** 16 trên 21 nét đã có `gloss` (5 nét còn lại là số hoặc ngày). Bản dịch do agent làm, chủ kênh kiểm. Khuyến nghị hiện gloss.

## B. Lỗi của kế hoạch (đã sửa)

- JSON lệch schema (`lands.id`, `clear` và `sfx` là chuỗi) như chương 01; `check_plan.py` dừng bằng `KeyError`. Đã chuẩn hoá.
- Ảnh hạ cánh trước câu 0,3 s (14 chỗ); đã đặt trong câu.
- Mật độ ghi theo cảm xúc: 26 trên 31 câu đổi theo số ảnh trên bàn. Bàn chương này chỉ có tối đa 2 ảnh cùng lúc.
- Từ khoá chữ số ("75", "rồi 65", "rồi 55", "8", "1") không có trong lời; đã đổi sang "bảy mươi lăm", "sáu mươi lăm", "năm mươi lăm", "tám", "một".
- 02-6: nét bắt đầu đúng giờ từ khoá "hết" (đầu câu), không có 0,15 s đệm trước; đã kẹp vào đầu câu (`clamped_to_landing`). Giờ ASR của chương chưa thể nghe; nếu render lệch, căn lại.
- Đoạn dựng 02-25–02-31 mở bằng "Bên kia là các hãng…" khi "Một bên" ở 02-24, đoạn trước. Đổi biên: 02-1–02-9, 02-10–02-16, 02-17–02-23, 02-24–02-31 (36–50 s).
- 02-17 cũ: cờ "thiếu ảnh" và kind khác với trace; đã có ảnh e72 (đơn của Swatch 4.3.2016, Rz 2, RPW 2016/4 trang 1035: "Der ETA ist … zu erlauben, über die nicht ausgeschöpfte Jahresmenge frei verfügen zu können"). Nét đen trên e72, ảnh rời ở 02-18.
- Cờ 02-16, 02-27, 02-28, 02-29 ("ý kiến thiếu theo mình"): đúng, nằm trong khối "Theo mình" mở ở 02-15 và 02-26; giữ.
- `plan.md` dựng lại từ JSON: 15 trên 31 câu có ảnh mới rơi; 21 nét mực.

## C. Builder còn thiếu

Giống chương 01: C1 giờ và độ dài của nhóm `ink` (kiểm nét cuối chương 02-31 "ngừng bán thật?"), C2 âm cho nét viết tay, C3 giá trị `clear[].how` (đặt `fade`), C4 chỗ và thời gian hiện `gloss`, C5 `pos` bằng lời cho e55 và e72.

## Tình trạng sau khi sửa

| Mục | Trạng thái |
|---|---|
| A1 trace | mở |
| A2 02-19 "Theo báo" | mở, chờ chủ kênh |
| A3 02-8 | đã đổi pick sang e55; chờ chủ kênh xác nhận |
| A4 e64 | mở |
| A5 02-24/02-25 | mở |
| A6 gloss | đã dịch, chờ kiểm |
| 02-17 | đã đóng (e72) |
| B | đã sửa |
| C1–C5 | mở |

## Chưa kiểm

- Không nghe âm thanh; giờ nét từ ASR. 02-6 không có đệm.
- Không mở lại bài swissinfo 2013 và 2016 gốc; chỉ đọc ảnh cắt.
- Nhãn `minh hoạ` của e63 (02-3), e64: đã có nhãn, chưa kiểm giấy phép từng ảnh ngoài cột `ref`.
- e72 chưa kiểm ở khung 9:16 thật (một cột hẹp của RPW, 790 px).


## Vòng 2: sau ý kiến của chủ kênh về video (2026-12-21, chế độ review video)

Giữ nguyên các mục A, B, C ở trên; chỉ đối chiếu phần plan đã đổi sau giọng thu lại và ý kiến render-prep.

**B, đã sửa**
- **B-giờ:** `audio_total` và `voice_mp3` ở đầu `chapters.json` vẫn là giờ giọng cũ, trong khi các câu đã tính lại. Đã đổi sang độ dài thật của `voice.mp3` (ffprobe): ch01 244,24 s, ch02 171,53 s, ch03 209,41 s; `diff_vs_voice` = 0. `timing_note` ghi thêm giờ đã tính lại theo giọng mới.

**Đối chiếu ý kiến chủ kênh**
- **Mở đầu 0–4 s:** nhóm `gOpen` bắt đầu 0,6 s, ảnh e17 rơi 3,24 s: màn hình không trống.
- **1:06–1:12 (ý chủ kênh).** Đã đối chiếu: các câu 02-12 (65,0–68,9 s) và 02-13 (69,3–73,9 s) giờ dùng `highlight` trên e16 với hộp mỏng một dòng (cao 0,035), không còn vòng tròn. Đúng ý chủ kênh. 02-15 trước là `link`, nay là `highlight`.
- Nhóm mực cuối chương kết thúc 171,37 s, giọng hết 171,53 s + 0,8 s giữ = 172,33 s: nét không kéo qua cuối chương.
- **Vòng tròn trên ảnh dày chữ (R6.2):** đã kiểm cả chương; mọi mark trên ảnh `chữ` là `highlight` hoặc `underline`. Trường `type_cu` còn ghi loại cũ (`circle`/`link`) ở một số mark; chỉ để tham khảo, builder phải đọc `type`.

**C, mới**
- **C6** `check_plan.py` chưa biết các nhóm mực độc lập (`ink`): báo "clears gX which is not on the desk" và "N pen sounds for 0 marks" cho các câu có nhóm mực (id nhóm ở `clear`, `sfx` có `ink: true`). Đây là hai kiểu mục của nhóm mực, không phải ảnh, nên tôi để nguyên và không đưa id nhóm vào `desk` (sẽ làm sai `desk`/mật độ). Cần sửa script (ngoài phạm vi chạy tự động) cho bỏ qua `ink: true`. Kiểm tay: id nhóm được dọn đúng ở câu sau, và `sfx` `pen` kèm `ink: true` khớp từng nét.
- **C7** `draw[].at_s` là `null` ở nhiều mục: bước dựng lấy giờ theo `keyword` trong `words.json`.
- **C1 cũ đã đóng:** JSON giờ có `t0`/`t1` cho từng nét mực, kiểm được nét cuối chương (xem trên).

**Chưa kiểm ở vòng này:** không nghe lại giọng mới; không dựng khung hình nên chưa thấy còn trắng hay không; `script-trace.md` vẫn lệch số câu, chờ chủ kênh (A1).
