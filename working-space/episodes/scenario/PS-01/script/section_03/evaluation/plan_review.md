# PS-01 · chương 03 · review kế hoạch dựng

Người review: Claude (Sonnet 5.5), không phải agent lập plan (R11.1). Ngày 2026-12-16. Đã mở: `script.vi.txt`, `script-trace.md`, `plan.md`, `chapters.json`, `evidence.md`, research (c17–c23, c32, c44) và các ảnh e03, e05, e06, e07, e34, e35, e39, e46. Chạy `check_plan.py` trước khi xét.

## Kết luận ngắn

`check_plan.py` chỉ báo một lỗi: **`script-trace.md` có 25 hàng, kịch bản có 29 câu**. Kế hoạch (29 câu) đã viết lại theo kịch bản mới, còn trace (10 dòng) thì chưa. Nghĩa là plan đã đúng với kịch bản nhưng căn trên một trace cũ. Mọi `trace_row` ở 03-6, 03-9, 03-16, 03-18, 03-23 là căn theo nội dung, không phải theo hàng thật.

Ngoài lỗi đó, plan sạch về chữ (`vi` khớp từng câu), id, màu mực, desk/lands/clear. Nhưng có **một chỗ bàn sai nghĩa** (34 s ảnh nhà máy ETA nằm trên bàn trong lúc lời nói về ngân hàng và về năm ra mắt), **một ảnh chọn sai nguồn** (03-14), **ba nhãn minh hoạ không có trong lời**, và **hai đoạn dựng mở bằng đại từ**. Plan chưa nên duyệt cho tới khi chủ kênh trả lời nhóm A.

Đếm: **A = 4**, **B = 7**, **C = 3**. Tình trạng từng mục ở bảng cuối.

---

## A. Chặn và là quyền của chủ kênh

### A1. Trace lệch kịch bản (25 hàng / 29 câu)
- **Ở đâu:** `script-trace.md`, nhất là hàng 3.2 (họp Interlaken, c31, câu đã bỏ khỏi kịch bản), không có hàng cho 03-6 ("Mình quay lại lúc ấy.") và 03-23 ("Khi nghe một chiến lược thành công…"); 4.1, 6.2, 7.1 mỗi hàng gộp hai câu.
- **Hệ quả:** trace còn ghi ảnh cho những câu cũ; ba ảnh đã có trong `evidence.md` mà trace không gán: **e46** (SRF "Anfänglich war er nur als Berater für die Banken tätig") cho 03-7, **e35** ("lancée sur le marché en 1983") cho 03-8, **e34** ("Ernest Thomke pour la production de montres", evidence.md ghi claim c18) cho 03-13. Plan không được tự thêm ảnh trace không cho.
- **Chọn:** (a) cho mình viết lại `script-trace.md` theo 29 câu, giữ nguyên claim id và kind, gán e46/e35/e34 như trên; (b) để người viết kịch bản làm.
- **Khuyến nghị: (a).** Chỉ căn lại số câu, không đổi claim; script-check cũng đã nhắc trace cần viết lại.

### A2. 34 s ảnh nhà máy trên bàn trong khi lời nói về chuyện khác (03-3 → 03-10)
- **Ở đâu:** e07 rơi ở 03-3 (8.63 s) và là ảnh sắc nét duy nhất cho tới 03-10 (43.09 s), tức 7 câu: Hayek chỉ là cố vấn ngân hàng (03-7), Swatch ra mắt 1983 hay 1982 (03-8, 03-9). Cạnh đó e06 (Swatch xanh 2020, có ô ngày "THU 21") nằm trên bàn từ 0 s tới 43 s.
- **Ảnh nói gì:** e07 chỉ chứng minh "có toà nhà ETA ở Grenchen" (ảnh 2009), không chứng minh hai kỹ sư làm ở đó hay phát minh ra gì. Để nó làm ảnh chính suốt 34 s, người xem rút ra "chuyện này xảy ra ở đây", trong khi câu 03-7 nói chuyện ngân hàng. Với câu "ra mắt 1983" thì e35 đã nói đúng câu đó, và với câu "cố vấn cho ngân hàng" thì e46 nói đúng câu đó, nhưng cả hai chưa lên bàn.
- **Chọn:** (a) rơi **e46 ở 03-7** (khoanh "nur als Berater für die Banken") và **e35 ở 03-8** (khoanh "lancée sur le marché en 1983"), dọn e06 ở 03-7 và e07 ở 03-8; (b) giữ như plan (chỉ mực trên giấy).
- **Khuyến nghị: (a)**, nhưng phụ thuộc A1 (trace phải gán e46, e35). Bàn không vượt 3 ảnh. 03-9 ("DHS ghi 1982") vẫn để e35 (1983) trên bàn và mực giấy vẽ dấu ≠; người xem thấy cả hai năm, năm 1982 chỉ có trong lời và mực.

### A3. Ảnh cho 03-14 ("Hayek cùng một nhóm nhà đầu tư mua đa số vốn")
- **Ở đâu:** plan rơi **e39** (laudatio 1996) và khoanh "en 1985". Mình đọc ảnh: câu e39 là "avant, en 1985, **de reprendre la majorité du capital du nouveau couple SMH**". Ảnh **không** nói "cùng nhóm nhà đầu tư"; plan đã tự ghi cờ này. Trong khi **e46** (SRF) nói đúng: "Im Jahr 1985 übernahm er **mit anderen Investoren zusammen** die Mehrheit am fusionierten Konzern" (c32, chắc chắn; c17 cũng ghi "một nhóm nhà đầu tư").
- Lời của câu đi theo c17/c32, nên ảnh cũng nên là nguồn nói đúng điều đó. Ảnh e39 giữ cho 03-15 (1986: "en 1986, il est nommé Président").
- **Chọn:** (a) 03-14 rơi **e46** (khoanh "mit anderen Investoren zusammen" và "1985"), 03-15 rơi e39 và e34 (nối "présidence en 1986" với "en 1986, il est nommé Président"); (b) giữ e39 ở 03-14.
- **Khuyến nghị: (a).** Thêm: ở 03-13 rơi e34 với nét khoanh "Ernest Thomke pour la production de montres" (c18) để câu "ông phụ trách sản xuất" có trang đứng sau; e34 ở lại trên bàn tới 03-15.

### A4. Nhãn `minh hoạ` / `cùng mẫu` không có trong lời (R12.7)
Plan đã gắn nhãn tay và cờ; theo R12.7 lời phải tự nói. Mình đã mở ba ảnh:
- **03-1, e06**: Swatch xanh 2020 có ô ngày, đeo trên cổ tay lông. Dưới "Hãng Swatch gọi chiếc đồng hồ nhựa của họ…" người xem sẽ nghĩ đây là chiếc năm 1983.
- **03-10, e05**: Swatch quartz đen "swatch QUARTZ", mẫu GB101 (1983 theo chú thích Commons, năm không in trên mặt). Là `cùng mẫu`; lời nói "Nó là một chiếc đồng hồ quartz…" nhưng không nói "cùng mẫu".
- **03-11, e03**: tám chiếc đồng hồ đen/trắng ký tên tay, **mặt không ghi Swatch**, evidence.md ghi "không phải ảnh dự án Vulgaris". Dưới "Ý tưởng… là của hai kỹ sư Mock và Müller", người xem sẽ đọc hàng đồng hồ này là các nguyên mẫu của hai người. Đây là ảnh nói **nhiều hơn** câu.
- **Chọn cho mỗi ảnh:** (a) thêm vế lời ("ảnh minh hoạ" / "một chiếc cùng mẫu"), sửa `script.vi.txt` và render lại `s_NNN.mp3` (mình không render được); (b) bỏ ảnh, để bàn như trước; (c) giữ nhãn tay thôi (trái R12.7, chỉ khi chủ kênh chấp nhận ngoại lệ).
- **Khuyến nghị:** e03 → **bỏ** (b), vì không có câu nào của nó cần ảnh và nhãn không cứu được ảnh đọc ra thành bằng chứng; e05 → **(a)** vì ở đó ảnh thật sự cần (chữ "swatch QUARTZ" là bằng chứng c20); e06 → **(a)** vì là ảnh mở đầu, hoặc đổi lên e05 làm ảnh đầu (cũng cần nhãn). Nếu cả ba chọn (a) thì ba câu cần render lại; nếu chọn e03 bỏ thì 03-11 bàn chỉ còn e05.

Ngoài ra (không cần trả lời, theo R6.1 là hợp lệ): phần 03-19…03-29 (~43.9 s) chỉ có mực đỏ trên giấy. Khuyến nghị **giữ**; ghi là chủ kênh biết.

---

## B. Lỗi của chính plan (mình sửa không hỏi)

- **B1. Đoạn dựng mở bằng đại từ.** Đoạn 2 mở ở 03-10 "**Nó** là một chiếc đồng hồ quartz…" ("nó" = Swatch, ở 03-8 thuộc đoạn 1); đoạn 3 mở ở 03-18 "**Nghĩa là** chuyện được kể đi kể lại…" (giải thích câu "huyền thoại Swatch" ở đoạn 2). Sửa cắt lại: 03-1…03-10 (0–48.88 s), 03-11…03-18 (49.4–88.62 s, 39.2 s), 03-19…03-29 (89.15–133.09 s, 43.9 s). Cả ba trong 30–60 s.
- **B2. Nhãn có trong cờ nhưng không có trong JSON:** 03-3 (e07) cờ nói nhãn tay "ảnh 2009, không phải xưởng 1983" nhưng `label` là `null`. Điền vào JSON.
- **B3. Vị trí nét khai sai dòng:** 03-14 ghi "en 1985" ở "dòng 4 của đoạn thứ hai", thực tế ở **dòng 3** ("SSIH, qu'il dépouille… avant, en 1985, de reprendre la"); 03-15 ghi "dòng 5 của e39" cho "en 1986, il est nommé Président", thực tế là **dòng 4 của đoạn thứ hai**; "đầu dòng 7" của e34 thực ra là cuối dòng 7 và đầu dòng 8. Viết lại `target` theo chữ, không theo số dòng.
- **B4. Ảnh đang nằm trên bàn mà không phải của câu:** e06 (03-1) vẫn nằm trên bàn qua 03-9. Sau A2 sẽ dọn ở 03-7; nếu chủ kênh chọn (b) ở A2 thì dọn e06 ở 03-3 (ảnh Swatch 2020 không còn việc gì khi bàn nói chuyện ETA).
- **B5. `Phủ ảnh` và `Cờ` phải đếm lại** sau các thay đổi (hiện "8/29 câu có ảnh mới", "fact không ảnh: 7 câu").
- **B6. Cờ nói "ảnh 03-17 duy nhất tick"** đúng, nhưng 03-18 có hai nét `pen` cách nhau ~1.8 s mà không có `focus`/`lands`; không lỗi, ghi lại để builder không tưởng thiếu ảnh. Không đổi.
- **B7. Mực kết thúc:** 03-29 chỉ có dấu "!" trên giấy, nên `ink` không vượt quá hạn chót (giọng + 0.8 s). Chưa có `box`/thời điểm thật để tính; để bước render kiểm khi có audio.

## C. Builder còn thiếu

- **C1.** `label` là một chuỗi cho cả câu; câu có hai ảnh rơi (03-15 sau A3) không nói được nhãn của ảnh nào. Đề xuất `labels: {evidence_id: text}` song song với `label`.
- **C2.** Camera `in` không nói **nhìn vào đâu**. e07: chữ ETA nằm sát mép phải (x > 90% bề rộng), khung 9:16 cắt giữa sẽ mất; e35/e34/e39/e46 là dải chữ ngang, phải biết hàng nào để zoom. Đề xuất `camera.target` = `{evidence, region}` hoặc dùng `box` của nét.
- **C3.** `audio.file: null` + `estimated: true` + `stale: true` trên cả 29 câu: `stale` ở đây nghĩa "chưa có audio", chứ không phải "audio cũ". Nên tách `audio.status` (`none` / `current` / `stale`).

---

## Chưa kiểm

- Chưa nghe giọng (chưa có `voice-parts/`, `voice.mp3`); mọi thời điểm là ước lượng 0.0562 s/ký tự. Nét bắt đầu 0.6 s trước từ khoá (hơn mức 0.15 s của R6, nhưng chưa phải căn từ). Câu dài như 03-17 (từ khoá ở giây thứ ~3.6) có thể lệch hơn 0.6 s; cần `tools/align` trước khi dựng.
- Chưa chiếu 9:16 thật; chữ trên e34, e35, e39 là dải chữ 5–7 dòng.
- Chưa mở lại trang DHS, trang hãng, Reuters (không có trong evidence.md), và chú thích SRF 2013 (c44, nguồn của 03-3/03-4/03-25 nhưng không có ảnh trang). Nếu muốn ảnh cho "theo SRF, Mock và Müller" hay "Hayek cùng Thomke tung ra", cần thu thêm crop trang SRF 2013 (qua `channel-slate-evidence`); mình chưa làm vì chủ kênh chưa yêu cầu.

---

## Tình trạng sau khi sửa

Chủ kênh trả lời 2026-12-16. `check_plan.py` thoát 0 (29 câu, 10 nét, 10 câu có ảnh rơi). Sau khi sửa chữ và thêm ảnh: `check_plan.py` thoát 0 (29 câu, 13 nét, 11 câu có ảnh rơi); ước lượng tổng 136.12 s; ba đoạn dựng 0–48.88 s, 49.4–88.62 s, 89.15–136.12 s.

| mục | trả lời / việc đã làm | tình trạng |
|---|---|---|
| A1 trace | Chủ kênh: "có, mình viết lại". `script-trace.md` viết lại 29 hàng (11 dòng), giữ claim id và kind; gán e46 (03-7, 03-14), e35 (03-8), e34 (03-13); bỏ e03/e04 và các ảnh cũ không còn dùng | xong |
| A2 ảnh 03-7, 03-8 | Chủ kênh: theo đề xuất. e46 rơi 03-7 (dọn e06), e35 rơi 03-8 (dọn e07), cả hai dọn ở 03-10; nét mới ở 03-7 và 03-8 | xong |
| A3 ảnh 03-13…03-15 | Chủ kênh: theo đề xuất. e34 rơi 03-13 (khoanh Thomke), e46 thay e39 ở 03-14, e39 rơi 03-15 nối với e34 | xong |
| A4 nhãn | Chủ kênh: bỏ e03. Sau đó chủ kênh đặt rule mới: **lời kể không thêm vế "ảnh minh hoạ / cùng mẫu"** (nghe như trích dẫn); nhãn chỉ nằm trên hình. Đã gỡ hai vế ở 03-1 và 03-10 (script về chữ cũ), thêm rule vào R12.7 (`channel-rules.md`) và sửa ba skill (`channel-video-plan`, `channel-video-plan-review`) để không còn đề xuất vế lời nhãn. Cờ nhãn đóng; nhãn tay giữ trên e06, e05, e41, e07 | xong |
| A5 (03-26, ETA) | Chủ kênh đồng ý thêm vế ETA và muốn nói rõ hai nhóm: "nếu ngân hàng không hợp nhất nhóm Omega và nhóm Longines, mà ETA lúc đó thuộc nhóm Longines, …" (cách gọi của chương 1, 2). Đã sửa script, JSON, trace. Lưu ý: "ETA thuộc nhóm Longines (ASUAG)" chưa có claim id trong research | xong về chữ; **mở**: thêm claim vào research, render lại `s_026.mp3` |
| Thu ảnh | Chủ kênh cho skill tự thu. Thêm e58 (DHS "Lancée en 1982 (Eta)", cho 03-9), e59 (SRF 2013, Mock và Müller ở ETA, cho 03-3), e60 (SRF 2013, "sagte Thomke Ja und förderte die beiden Tüftler", cho 03-12); `check_evidence.py` thoát 0 (54 ảnh). Không lưu trang Swatch Group (chữ mờ, hộp cookie che mục 1985); không lấy được chú thích "Erfinder der Swatch" và "Hayek und Thomke lancierten 1983" (nằm trong loạt ảnh SRF) | xong một phần; 03-4, 03-16, 03-25 vẫn chưa có ảnh |
| Phần cuối 03-19…03-29 | Chủ kênh: giữ chỉ mực trên giấy | đóng |
| B1 đoạn dựng | Cắt lại 03-1…03-10 (48.88 s), 03-11…03-18 (39.22 s), 03-19…03-29 (43.94 s) | xong |
| B2 nhãn 03-3 | `label` = "ảnh 2009, không phải xưởng 1983" | xong |
| B3 vị trí nét | `target` viết lại theo chữ trên ảnh (e46, e35, e34, e39) | xong |
| B4 e06 trên bàn | dọn ở 03-7 | xong |
| B5 đếm | `plan.md`: Phủ ảnh, Cờ, Cần người xem, bảng, nhóm mực dựng lại từ JSON | xong |
| B6 | không đổi | đóng |
| B7 mực cuối | chưa tính được vì chưa có audio | mở, chờ render |
| C1 `labels` | thêm `labels {evidence: nhãn}` | xong |
| C2 `camera_target` | thêm `camera_target {evidence, region}` cho 'in' | xong |
| C3 `audio.status` | thêm `audio.status: none` (giữ `stale` cũ) | xong |

Phát hiện thêm khi sửa: 03-9 vẫn để e35 (1983) trên bàn khi lời nói DHS ghi 1982; đã ghi vào cờ 03-9, mực giấy vẽ dấu ≠.

Còn mở: render lại `s_026.mp3` (hoặc gen cả chương khi chốt) rồi căn từ; thêm claim "ETA thuộc nhóm Longines" vào research; ảnh cho 03-4, 03-16, 03-25. Kế hoạch **chưa duyệt**; chờ chủ kênh nói duyệt.

## Duyệt (2026-12-16)

Chủ kênh duyệt kế hoạch chương 03. Cùng lúc chủ kênh đã gen `voice.mp3` và `voice-parts/` (29 câu, `s_026.mp3` theo chữ mới): mình đo thời điểm thật (137,03 s; `voice.mp3` 137,05 s), cập nhật `chapters.json` và `plan.md`; ba đoạn dựng 0–50.17 s, 50.69–89.57 s, 90.1–137.03 s. Thời điểm từ khoá vẫn ước lượng. Mình **chưa nghe** audio, chỉ đo độ dài và đọc `s_NNN.txt` (phiên âm tên riêng; câu 03-26 đã có "nhóm Ô-mê…").
