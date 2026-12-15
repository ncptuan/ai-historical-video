# PS-01 — chương 02 — review kế hoạch dựng

> Reviewer: Claude (Sonnet 5.5), độc lập với agent lập plan (R11.1). Ngày 2026-12-15.
> Đã đối chiếu: `plan.md`, `chapters.json`, `script.vi.txt`, `script-trace.md`, `evidence.md`, research PS-01 (c02, c08–c13, c31, c33, c39), `channel-rules.md`, `SKILL.md` của `channel-video-plan`. Đã mở ảnh e15, e21, e22, e23, e27, e28, e31, e45.
> Chưa có `voice-parts/` và `voice.mp3`: mọi thời điểm là ước lượng.

## 1. Kết luận ngắn

Plan **chưa duyệt được**. Chữ trong JSON khớp `script.vi.txt` (26 câu), 7 ảnh đặt đều có trong `evidence.md`, 9 nét ảnh đều đen cho câu fact, và nhãn "ảnh 2011" đã vào JSON. Nhưng:

- **`check_plan.py` không chạy nổi** trên JSON hiện tại (crash vì `audio: null`). Chạy trên bản sao có `audio` lấy từ `est` thì ra hơn 60 lỗi: `sfx` là chuỗi chứ không phải `{sound, at}`, `desk` và `density` không khớp, nhóm mực nằm trong `clear` dù không nằm trên bàn, ảnh rơi trước đầu câu, trace 44 dòng so với 26 câu.
- **Trace là của bản kịch bản cũ** (44 dòng với Frehner, Gross, Schröder, c33...). Mọi claim trong plan chỉ là suy luận.
- **Một câu nói ngược với trang nguồn** (02-18) và một câu nói "Mönch nghĩa là hợp nhất" tự mâu thuẫn với câu liền trước nó.
- **e45 (SRF) chứng minh đúng câu 02-2**, nhưng plan ghi là "không nhắc ngân hàng". Plan bỏ qua tấm ảnh duy nhất của hook.

Số mục: **A = 9** (đều của chủ kênh), **B = 9**, **C = 6**. B và C tôi sửa không cần hỏi.

## 2. A. Chặn, của chủ kênh

| # | Chỗ | Vấn đề (bằng chứng từ file) | Lựa chọn | Đề nghị |
|---|---|---|---|---|
| A1 | `script-trace.md` | 44 dòng cho 26 câu. Dòng mồ côi: 2.1–3.3 (Frehner, Gross), 12.1–15.2 (c33, Schröder, e26), 17.1, 17.3. 02-3, 02-7, 02-12, 02-20, 02-24, 02-26 không có dòng, plan phải đoán claim. 02-21 và 02-23 là câu hỏi gửi người xem nhưng đang là `opinion` nên đòi "theo mình" (cùng chuyện 01-35/01-38 ở chương 1). | (a) Tôi căn lại trace theo 26 câu, giữ claim id và kind, đổi hai câu hỏi sang `transition` kèm ghi chú. (b) Chủ kênh tự căn. (c) Để nguyên: plan giữ cờ "claim suy từ nội dung". | **(a).** Cần "yes" của chủ kênh vì trace là của người viết kịch bản. |
| A2 | 02-18 | Lời: "nếu liên bang không góp thêm, phần ấy chỉ còn khoảng 0,2%". **Nhận định đầu của tôi (đọc riêng e22) là thiếu**: e22 viết "*la Confédération ne s'étant pas associée aux augmentations du capital – est désormais réduite à 600 000 francs … 0,2 pour cent*" (quá khứ, không có điều kiện). Sau khi mở PDF gốc, trang 980 có đúng vế điều kiện: "*une participation fédérale à l'ASUAG après la fusion ne représenterait plus que 0,2 pour cent du capital-actions si la Confédération continuait de s'abstenir de souscrire aux augmentations de capital*". Câu gốc đúng nguồn, nhưng trang e22 đặt cho câu không chứng minh vế điều kiện. | (a) Giữ câu + thu crop trang 980 (e57), thay e22. (b) Bỏ vế điều kiện. | **(a), chủ kênh chọn lại sau khi tôi đính chính.** Không re-render `s_018`. |
| A3 | 02-7 | "Mönch nghĩa là hợp nhất hai nhóm ấy thành một." Câu 02-5 vừa nói Mönch nghĩa là *thầy tu*. Từ không có nghĩa "hợp nhất"; **phương án** mang tên Mönch là hợp nhất (c31). Người nghe nhận hai nghĩa cho một từ. | (a) "Phương án Mönch là hợp nhất hai nhóm ấy thành một." (b) "Mönch tức là hợp nhất…". | **(a).** Re-render `s_007`. |
| A4 | 02-3…02-7 | c31 chỉ có SRF và sách 2016; research: "nói lên lời thì dẫn *theo SRF*". Chỉ 02-2 và 02-8 có "theo SRF". Ba tên mã, "tên của Mönch", khẩu hiệu (02-3, 02-5, 02-6) đứng như dữ kiện không nguồn. | (a) Thêm "Theo SRF," vào 02-3 ("Theo SRF, trên bàn là ba kịch bản…"). (b) Giữ nguyên, tin vào chuỗi từ 02-2. (c) Đổi 02-8 thành "SRF cho biết họ chọn…" | **(a).** Re-render `s_003`. |
| A5 | 02-2 (e45) | Trang e45 (SRF, tiếng Đức) viết: *Walter Frehner, damals Generaldirektor beim Bankverein … und Peter Gross, … der Schweizerischen Bankgesellschaft … versammeln im Januar 1983 … in Interlaken. Eine Geheimsitzung im noblen Hotel Viktoria-Jungfrau.* Đây là trang chứng minh "theo SRF … ít nhất hai nhà ngân hàng" và cả 02-1. Plan ghi sai: "đoạn đó không nhắc ngân hàng". Trace không gán e45 cho dòng nào, nên plan để câu trống. | (a) Thêm e45 vào 02-2 (trace thêm dòng), khoanh "Generaldirektor beim Bankverein" hoặc "Bankgesellschaft", kèm chú Việt. (b) Không dùng. | **(a).** Cần "yes" cho trace (gộp với A1). Không đổi chữ. |
| A6 | 02-3…02-10 | Hook: chỉ một ảnh (e15, ảnh mặt tiền 2011) trong 25 s đầu **kể cả** 02-3…02-10 (≈ 25,6 s) bàn trống hoàn toàn, toàn mực. Không ảnh nào có ba tên núi hay c39 (Donzé). R2: lỗ hổng là phát hiện, không lấy ảnh na ná che. | (a) Chấp nhận mực, ghi rõ trong plan. (b) Thu thêm: crop đoạn SRF có «Mönch … Alles unter einer Kutte» (cùng trang e45, đoạn kế tiếp) cho 02-3…02-8; crop trang Donzé 2017 có câu "proposed merging" (c39) cho 02-9. Theo `channel-slate-evidence`. | **(b)** nếu mở được trang. Tôi chỉ làm khi chủ kênh bảo. |
| A7 | 02-12, 02-13 | 02-12 "Ngân hàng xoá một phần nợ" đứng trên e23, nhưng e23 không có chuyện xoá nợ (chỉ "les banques … fournissent le nouveau capital-actions"). Số 30 triệu xoá nợ (c09) nằm ở trang khác, chưa có crop. 02-13 "nợ **còn lại**": e28 viết "392,5 **autres** millions" (thêm), không phải phần còn lại sau khi xoá 30. | (a) Sửa 02-13 thành "Gần bốn trăm triệu franc nợ nữa được đổi thành vốn" và thu crop có "jusqu'à concurrence de 30 millions" cho 02-12. (b) Chỉ sửa lời. (c) Giữ. | **(a).** Re-render `s_013`. |
| A8 | 02-17 | "Nhà nước **có** sáu triệu franc trong đó." e21 viết: "a pris une participation de 6 millions" (1931). Thì hiện tại cho một khoản góp 1931; e22 còn cho thấy tỉ lệ đã tụt 30% → 8% trước hợp nhất. | (a) "Nhà nước đã góp sáu triệu franc vào đó." (b) Giữ. | **(a).** Re-render `s_017`. |
| A9 | 02-4 | Mở trang SRF đầy đủ: «Eiger» là Mini-Lösung, «Jungfrau» và «Mönch» là Maxi-Lösung. Câu "Nội dung hai cái đầu thì mình không có" nói thiếu: một phần nội dung có trong nguồn. (Phát hiện khi thu e54.) | (a) Nêu loại theo SRF. (b) Chỉ thêm "chi tiết". (c) Giữ. | **(a).** Câu mới: "Eiger là giải pháp nhỏ, còn Jungfrau và Mönch là giải pháp lớn. Chi tiết hơn thì mình không có." (thêm một câu, ids dịch lên 1: 27 câu). |

## 3. B. Lỗi của plan (tôi sửa)

| # | Vấn đề | Sửa |
|---|---|---|
| B1 | `audio: null`, checker crash. | Điền `audio {file, start, dur, stale: true}` từ `est`; giữ `timing_note`. |
| B2 | `sfx` là chuỗi; số tiếng `pen` ≠ số nét (02-1, 02-11…). | Đổi sang `{sound, at}`, đúng một `pen` cho mỗi nét ảnh. |
| B3 | `density` sai so với bàn: 02-11 "vừa" (1 ảnh), 02-17 "đầy" (2 ảnh), 02-18 "đầy" (3), 02-19 "đầy" (4), 02-24…26 "gọn" (bàn trống phải là thưa). Plan còn viết "đầy dần… cao nhất 4 ảnh". | Tính lại theo số ảnh trên bàn; sửa lời trong `plan.md`. |
| B4 | `lands` của e23, e28, e21 nằm **trước** đầu câu (34,98 < 35,60; 45,01 < 45,91; 60,23 < 60,46). Checker không cho. | Rơi ở đầu câu; nét mực đẩy tới sau đó; ghi lại trong `timing_note` rằng biên 0,28–0,6 s chỉ chắc sau căn từ. |
| B5 | `clear` có `at: "đầu câu"` (chuỗi) và có nhóm mực (gRoom, gMount…) không nằm trong `desk`. | `at` bằng số; nhóm mực chuyển sang `ink_plan` với `from`/`until`. |
| B6 | Vị trí chữ sai: e22 "dòng 2" thật ra dòng 4 ("représente plus que 0,2 pour cent du nouveau capital-actions"); e23 gạch "sa fusion … (SSIH)" chạy qua dòng 4 và 5. | Sửa `target`. |
| B7 | Cờ nói "bàn thưa kéo dài" đúng nhưng "02-2…02-10" còn đếm 29 s; 02-2 có e15 trên bàn, 02-3…02-10 bàn trống. Đầu `plan.md` ghi "trace 17 dòng / 46 câu" (thật: 44 dòng). | Viết lại từ JSON. |
| B8 | Cờ "ảnh không có trong trace nhưng có trong evidence" nói e45 "không nhắc ngân hàng": sai (xem A5). | Sửa cờ. |
| B9 | `focus` chưa ghi cho câu có hai ảnh trên bàn (chỉ ảnh đang pick sắc nét). | Ghi `focus` theo ảnh vừa rơi. |

## 4. C. Builder còn thiếu

| # | Thiếu | Thêm |
|---|---|---|
| C1 | Không có `gloss` cho nét nào: 9 nét đều trên trang Pháp, e45 là tiếng Đức. Người xem Việt không đọc được chữ được khoanh. | `gloss` cho từng nét (nghĩa ngắn, lấy từ chính chữ trên trang). |
| C2 | Nhóm mực chỉ có tên ở `ink_plan`, không có lúc nào hiện và lúc nào rời. | `from`, `until` mỗi nhóm. |
| C3 | Không có `keyword_est`/`start` cho mực trên giấy (tuỳ renderer): chấp nhận, nhưng cần ghi. | Ghi `timing_note`. |
| C4 | Chưa có căn từ. | Chạy sau khi có giọng. |
| C5 | `segments` dùng `est`. | Cập nhật khi có audio. |
| C6 | Ảnh e45 và e15 chưa có `refs` đủ trong JSON. | Điền `refs`, nhãn. |

## 5. Những chỗ đúng

- Chữ 26 câu khớp `script.vi.txt`.
- e31 đúng là câu của Hội đồng Liên bang, không dùng e29 (câu của ban lãnh đạo).
- e28: chỉ khoanh 392,5, không khoanh 400: đúng.
- Đoạn dựng 02-1…02-13 (52,8 s) và 02-14…02-26 (45,4 s): cắt ở ranh giới câu; đoạn 2 mở bằng "Nhưng ai trả giá?" không có đại từ treo.
- Câu hỏi người xem: bàn dọn trống có chủ ý.

## 6. Chưa kiểm

- Chưa nghe audio (chưa có). Mọi thời điểm là ước lượng.
- Chưa mở PDF gốc của Feuille fédérale: A2 và A7 dựa trên crop, không phải toàn bộ trang; có thể c12 dựa vào đoạn khác chưa crop.
- Chưa mở trang SRF đầy đủ hay bài Donzé 2017.
- Chưa chiếu e15 và e45 lên khung 9:16 thật.

## 7. Tình trạng sau khi sửa

Cập nhật 2026-12-15, sau khi chủ kênh trả lời. `check_plan.py` exit 0 (27 câu, 20 nét, 11 câu có ảnh rơi).

| # | Quyết định của chủ kênh | Đã làm | Còn mở |
|---|---|---|---|
| A1 | Có: căn lại trace | `script-trace.md` viết lại 27 dòng (giữ claim và kind; 02-22 và 02-24 chuyển `transition`) | — |
| A2 | Đính chính: giữ câu gốc + crop mới | Câu giữ nguyên; thu **e57** (trang 980); e22 không dùng | — |
| A3 | Sửa 02-7 | "Phương án Mönch là hợp nhất…" (nay là 02-8) | render lại audio |
| A4 | Thêm "Theo SRF," | 02-3 | render lại audio |
| A5 | Thêm e45 vào 02-2 (cùng quyết định A1) | e45 rơi ở 02-2, hai nét có gloss | — |
| A6 | Thu thêm evidence | **e54** (SRF: Eiger, Jungfrau, Mönch), **e55** (Donzé 2017 tr. 202, c39); `check_evidence.py` exit 0 | e54, e55 chưa chiếu 9:16 thật |
| A7 | Sửa 02-13 + thu crop 30 triệu | "nợ nữa được đổi thành vốn" (nay 02-14); **e56** cho 02-13 (crop cắt dòng, không để lộ 22,5 triệu) | render lại audio |
| A8 | Sửa 02-17 | "Nhà nước đã góp sáu triệu franc vào đó." (nay 02-18) | render lại audio |
| A9 | Nêu loại theo SRF | 02-4 và 02-5 mới | render lại audio |
| B1–B9, C1–C2 | (không cần hỏi) | Sửa hết trong `chapters.json` (audio, sfx `{sound, at}`, density, lands/clear số, `ink_plan` có `from/until`, vị trí chữ, `gloss`, `focus`); `plan.md` dựng lại từ JSON | — |
| C3–C5 | — | ghi vào `timing_note` | căn từ sau khi có giọng |

**Phải render lại** `s_*.mp3`: 02-3, 02-4, 02-5, 02-8, 02-14, 02-18 và, vì số câu đổi từ 26 lên 27, **toàn bộ 27 file** (chưa có file nào). Mọi thời điểm là ước lượng cho tới khi có giọng và căn từ.
