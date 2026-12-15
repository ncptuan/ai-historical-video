# PS-01 — chương 01 — review kế hoạch dựng

> **Cập nhật 2026-12-15:** phần A và B đã được xử lý trong `plan.md`, `chapters.json`, `script-trace.md`, `script.vi.txt`, `evidence.md` (e45, e46). Xem phần "Tình trạng sau khi sửa" ở cuối file. Nội dung bên dưới là bản review gốc. (`plan.md` + `chapters.json`)

> Reviewer: Claude (Sonnet 5.5), review độc lập với agent lập plan (R11.1). Ngày 2026-12-15.
> Đã đối chiếu: `plan.md`, `chapters.json`, `script.vi.txt`, `script-trace.md`, `voice-parts/`, `evidence.md` + ảnh e24, e38, `deep-research/PS-01.md` (c01–c08, c23–c25, c31–c36), `channel-rules.md`, `SKILL.md` của `channel-video-plan`.
> Không sửa file nào ngoài file này.

## 1. Kết luận ngắn

Plan **chưa duyệt được (G-gate chưa qua)**, nhưng nền khá chắc: không file nào bị sửa chữ, thời điểm câu khớp tổng (156,32 s vs 156,34 s), 41 câu = 41 `s_*.mp3`, mọi `vi` trong JSON khớp đúng `script.vi.txt` (đã kiểm bằng máy), 7 nét mực đều `black` cho câu `fact`, 8 ảnh đặt đều có trong `evidence.md`, các cờ trung thực (thiếu ảnh, lệch trace) đều được nêu.

Còn thiếu ở ba nhóm:
- **A. Lỗi nội dung / trung thực** cần chủ kênh quyết (1.600 "hơn" vs "gần", ảnh minh hoạ e42, các câu "theo SRF" không có ảnh nguồn).
- **B. Plan sót cờ hoặc tự mâu thuẫn** (e20 chưa kiểm 9:16, nhãn e15 chưa vào JSON, 01-32 không ghi ảnh trên bàn, nét mực bắt đầu quá sát từ khoá).
- **C. Thiếu thông tin để render** (không có trạng thái bàn/ảnh rời bàn, không có thời điểm ảnh rơi, chưa có căn từ).

## 2. Việc phải làm trước khi duyệt (chặn)

| # | Vấn đề | Chỗ | Cần làm | Ai quyết |
|---|---|---|---|---|
| A1 | **Lời nói "hơn 1.600" nhưng chữ trên ảnh là "près de 1'600" (gần 1.600).** Đã mở e38: chữ đúng là "près de 1'600". Research c36 ghi "plus de 1600" từ một bài khác của Donzé; c25 ghi "some 1,600". Hai văn bản của cùng một tác giả lệch nhau, nét mực lại khoanh đúng chữ "gần". Người xem vừa nghe "hơn" vừa thấy "gần". Số này còn trả lại ở chương 5. | 01-25 (script dòng 10.3) | Đổi lời thành "khoảng một nghìn sáu trăm" (an toàn cho cả hai nguồn), hoặc mở lại bản c36 để xem nguồn nào là bản gốc rồi ghi vào research `Bổ sung`. Sau khi sửa lời, chạy lại `render_voice` cho câu này (lệch audio). | Chủ kênh; lời là việc của `channel-script-apply-review` |
| A2 | **e42 là ảnh minh hoạ nhưng lời không nói.** Vi phạm R12.7 nếu giữ nhãn. Ngoài ra còn lệch ý nghĩa: ảnh một chiếc *quartz* hạ xuống đúng câu nói về "quá nhiều mẫu, hãng nào cũng muốn có mặt ở mọi phân khúc", trong khi cả đoạn trước đang lập luận quartz *không* phải gốc. Người xem dễ đọc thành "quartz là thủ phạm". | 01-24 | Chọn một: (a) bỏ e42, chương không có ảnh đồng hồ (R12.7 không bắt buộc); (b) dời cặp e43 (quartz) + e44 (cơ) xuống đoạn quartz 01-16…01-19, kèm nửa câu "đây là ảnh minh hoạ" trong lời. Mình khuyên (b): vừa lấp chuỗi 36 s không ảnh, vừa đúng ngữ nghĩa. Trace dòng 2.2/10.3 phải sửa theo. | Chủ kênh |
| A3 | **Hai câu then chốt "theo SRF" không có ảnh nguồn.** Việc ngân hàng giao Hayek (01-31) và cuộc họp Interlaken (01-39) chỉ dựa SRF [13] (c07, c31). `evidence.md` không có ảnh nào của SRF; e15 chỉ là mặt tiền khách sạn 2011. Hook cuối chương (câu quan trọng nhất) đứng trên một tấm ảnh không chứng minh gì. | 01-31, 01-39 | Thu thêm crop văn bản SRF (đoạn "Geheimsitzung im noblen Hotel Viktoria-Jungfrau" và đoạn giao việc cho Hayek) bằng `channel-slate-evidence`; sau đó plan thêm nét mực cho 01-31 và 01-39. Nếu không thu được: giữ như hiện tại nhưng nhãn e15 phải có (xem B2). | Chủ kênh duyệt thu thêm |
| A4 | **Hook 01-1…01-5 (~19,5 s) không có ảnh, số liệu c06 không có trang nguồn.** Số 12,4 triệu → 1,9 triệu và câu "huyền thoại Swatch" là hai điều đầu tiên người xem nghe. e35 (Donzé, "légende de la Swatch") đang nằm trong evidence và đúng câu 01-4/01-5 nhưng trace không gán. | 01-1…01-5, 01-7 | (1) Thu trang Donzé 2017 chứa 12,4 → 1,9 triệu (đã nêu trong cờ 01-1). (2) Cập nhật trace để gán e35 cho 01-4/01-5 (vòng đen quanh "légende de la Swatch"), và trang Donzé cho 01-7. (3) Cân nhắc e09/e10 cho 01-1 (Omega + Tissot), nhưng chỉ làm nếu nhãn nói rõ là ảnh nhà máy, không chứng minh số bán. | Chủ kênh |
| A5 | **Trace lệch kịch bản, mà plan đang "đoán".** Trace 40 dòng vs 41 câu; 01-3, 01-4, 01-5, 01-13, 01-18, 01-34 không có dòng; 01-6 ↔ 2.2 là đoán; dòng 3.1, 3.2, 11.1 không có câu. Hậu quả: 6 câu có `claims: []` và `kind` suy ra, nên không kiểm được nhãn claim. Đặc biệt 01-3 "Cả ngành suýt biến mất" là câu mạnh, không claim, không nguồn. | toàn chương | Cập nhật `script-trace.md` (việc của người viết kịch bản, không phải planner) trước khi render; sau đó chạy lại plan (chỉ phần map). 01-3 cần claim hoặc đổi chữ (đưa `channel-script-honesty-check` chạy). | Người viết trace |

## 3. Sót cờ / tự mâu thuẫn trong plan (sửa không cần chủ kênh)

| # | Vấn đề | Chỗ | Cách sửa |
|---|---|---|---|
| B1 | **e20 chưa kiểm 9:16 nhưng không có cờ `ảnh chưa kiểm 9:16`.** `evidence.md` ghi cột đọc 9:16 của e20 là "chưa kiểm"; plan dùng e20 ở 01-9 mà không cờ. SKILL yêu cầu cờ `rủi ro`. | 01-9 | Thêm cờ; hoặc kiểm tay e20 (bìa không khoanh chữ, nên rủi ro thấp). |
| B2 | **Cờ nói "đóng bằng nhãn tay" nhưng JSON vẫn `label: null`.** e15: plan ghi "Đóng: nhãn tay 'ảnh 2011, không phải cuộc họp'", nhưng JSON `label: null`. e09 (ảnh 2022, "cánh kính là công trình sau") cũng chưa có nhãn năm trong `label`. | 01-39, 01-6 | Điền `label` cho e15 (và quyết xem e09 có cần). Ngoài ra vòng "VICTORIA" xác nhận tên khách sạn mà lời không nói ("một khách sạn"): ghi rõ trong flag rằng tên lấy từ SRF/c31, không từ lời. |
| B3 | **01-32 đánh dấu e25 nhưng `evidence: []` và `refs: {}`.** Trace 14.2 gán e25 cho 01-32; dòng JSON để trống, nét mực lại chỉ vào e25 (ảnh đã nằm trên bàn từ 01-30). Dựng sẽ không biết ảnh nào, ref ở đâu. | 01-32 | Điền `evidence: ["e25"]` và `refs`, hoặc thêm khái niệm "ảnh còn trên bàn" (xem C1). |
| B4 | **Điều kiện "ảnh chỉ lên sớm tối đa 1 câu" chưa được kiểm.** e20 + e24 cùng rơi ở 01-9, nhưng e20 là bìa, e24 mới là ảnh có chữ; còn 01-7/01-8 nhắc "Donzé" và "90.000" mà không ảnh nào. Cần nói rõ thứ tự rơi (e20 trước e24). | 01-9 | Thêm `lands_at` (xem C2). |
| B5 | **Nét mực chỉ lùi 0,15 s so với thời điểm *ước* của từ khoá** (đã kiểm lại bằng số: 98,9 = ước 99,05 − 0,15; nhận xét ban đầu "không lùi" của review là sai). Nhưng ước lượng theo tỉ lệ chữ có thể lệch ±0,5 s nên 0,15 s là chưa đủ. | cả 7 nét | Trước khi có ASR: lùi `start` thêm ~0,5 s và giữ `timing: estimated`; sau ASR: tính lại. |
| B6 | **Cờ 01-10 nói hai điều mâu thuẫn ("quá thưa / quá dày")** và chỉ gắn 01-10; thực ra 01-10…01-14 (≈ 10 s) mật độ "đầy" chỉ có 1 ảnh mới (e18) + 3 ảnh cũ trên bàn. | 01-10…01-14 | Sửa cờ thành một ý rõ: "mật độ đầy nhưng chỉ có 3–4 ảnh trên bàn; xác nhận 'đầy' hợp lý hay hạ về 'vừa' đến 01-14". |
| B7 | **Cờ `ý kiến thiếu "theo mình"` cho 01-35 và 01-38 không đúng bản chất.** Đây là câu hỏi gửi người xem (loại 5), không phải khẳng định. Chèn "theo mình" vào "Bạn sẽ cứu, hay để chìm?" sẽ gượng. | 01-35, 01-38 | Đề nghị bỏ cờ bằng cách đổi `kind` trong trace thành `question`/`transition` (kèm ghi chú vì sao), hoặc chủ kênh xác nhận ngoại lệ. Nếu giữ `opinion` thì nhớ rằng nét đỏ không có ảnh để đặt: cũng ổn. |
| B8 | **Mô tả "Phủ ảnh" thiếu các chuỗi trống khác.** Plan chỉ nêu 01-15→01-23. Còn 01-26→01-29 (~14 s, e38 còn trên bàn) và 01-31→01-38 (~25 s, chỉ còn e25). Con số "33 câu không ảnh mới" đúng nhưng người duyệt cần biết ảnh nào *đang trên bàn* ở mỗi câu. | Phủ ảnh | Thêm cột/dòng "đang trên bàn" (xem C1). |
| B9 | **Ranh giới đoạn 2/3.** Đoạn 3 mở bằng 01-21 "Theo ông, quartz làm khủng hoảng nặng thêm…": "ông" mất chủ ngữ nếu đoạn được xem riêng. Đoạn 2 kết ở 01-20 (câu dữ kiện dài 6,5 s). Độ dài đoạn đều 34–42 s: ổn. | segments | Chuyển ranh giới sang trước 01-17 hoặc sau 01-22 (cắt đoạn 2 ở 01-17 "…huyền thoại" sẽ tạo nhịp mở/đóng tốt hơn) hoặc ghi chú rằng đoạn render liền mạch. |

## 4. Thiếu thông tin để render (schema)

| # | Thiếu | Hậu quả | Đề xuất |
|---|---|---|---|
| C1 | **Không có trạng thái bàn.** JSON chỉ ghi ảnh *mới*; không có danh sách ảnh đang trên bàn, ảnh nào mờ/chìm, ảnh nào rời bàn. Plan nói "bàn cố ý dọn trống" ở 01-36/37 và `density: thưa` ở 01-35 nhưng không có bước dọn. R6: chỉ tấm đang pick sắc nét. | Builder phải tự đoán; mật độ thành nhãn suông | Thêm mỗi câu: `desk: ["e09","e20",…]` (ảnh còn trên bàn), `focus: "e24"` và sự kiện `clear` (ảnh rời) với thời điểm. |
| C2 | **Không có thời điểm ảnh rơi (`lands_at`).** Chỉ có `start` của nét mực. | SFX `paper` không có điểm neo; không kiểm được quy tắc "không muộn hơn câu của nó" | Thêm `lands_at` (mặc định = đầu câu, hoặc 1 câu sớm hơn). |
| C3 | **SFX là danh sách trống thời gian.** `["paper","paper","pen"]` không nói tiếng nào ở đâu; `tick` ở 01-26 và 01-41 chưa nêu lý do (2 lần/chương có thể nhiều so với "chỉ khoảnh khắc then chốt"). | Mix âm thanh sau này phải hỏi lại | Gắn `at` cho mỗi sfx; giữ một `tick` (01-26, đúng chỗ "Nhớ giúp mình con số") hay ghi vì sao 01-41 cũng cần. |
| C4 | **Chưa có căn từ (ASR/TTS alignment).** Cả 7 nét là `estimated`. Plan đã nói điều này, ghi lại cho đủ danh sách việc. | Không thể duyệt thời điểm | Chạy bước căn từ trước khi render; kiểm lại B5. |
| C5 | **`en` trống** (bước 7 chưa có). Phụ đề EN bắt buộc theo R8 trước khi render. | Chặn render, không chặn duyệt plan | Giữ trong "Còn mở". |
| C6 | **Chưa có kế hoạch cho ảnh chữ Pháp trên 9:16.** Ảnh e24/e26/e25/e38 đều là văn bản tiếng Pháp; chỉ e24/e25/e26/e38 ghi "có" đọc được. Tiếng Pháp không có phụ đề; người xem VN chỉ hiểu nhờ lời. | Nét mực chỉ chứng minh, không giúp hiểu | Cân nhắc thêm nhãn nhỏ (hand label) dịch cụm được khoanh, hoặc xác nhận R8 đã đủ. |

## 5. Những chỗ đã đúng (không cần động)

- Không sửa chữ nào; tổng thời lượng và số câu khớp.
- Cân nhắc đúng khi **không** dùng e32b (76.388 → 38.151) cho 01-9: số không khớp "90.000 / một thập niên", và không có hàng 1970. Quyết định này đúng R2. (Lưu ý cho honesty-check: "việc làm ấy" ở 01-9 nối mốc 90.000 năm 1970 với "một thập niên" của thông điệp 1983; SRF c32 độc lập khớp 90.000 → mất 60.000 nên không sai, nhưng nên có người xác nhận.)
- Không đặt e10 (TISSOT) ở 01-6 vì câu không nói Tissot: đúng.
- Không cắt ảnh e26 dù hiện "22,5 millions" (c27 tranh cãi): đúng R4.5.
- Bàn cố ý trống ở 01-36/37 cho câu hỏi người xem: hợp ý đồ, chỉ cần chủ kênh duyệt.
- Nét đỏ: 0, hợp lý vì 2 câu `opinion` không có ảnh.

## 6. Quyết định cần chủ kênh

1. **1.600:** sửa lời thành "khoảng" (khuyến nghị) hay mở lại nguồn để giữ "hơn"? (A1)
2. **e42/e43/e44:** bỏ, hay dời xuống đoạn quartz kèm nửa câu "ảnh minh hoạ"? (A2, khuyến nghị dời)
3. **SRF:** có thu thêm crop văn bản SRF để làm bằng chứng cho 01-31 và 01-39 không? (A3, khuyến nghị có)
4. **Hook:** gán e35 cho 01-4/01-5 và thu trang Donzé cho số 12,4 → 1,9 triệu? (A4)
5. **01-35 / 01-38:** đổi `kind` thành câu hỏi (bỏ cờ "theo mình") hay thêm "theo mình"? (B7, khuyến nghị bỏ cờ)
6. **Dọn bàn ở 01-36/37:** duyệt ý đồ.

## 7. Thứ tự đề xuất

1. Chủ kênh trả lời mục 6.
2. Sửa script nếu cần (A1, A2b) qua `channel-script-apply-review`, rồi render lại các `s_*.mp3` bị đổi.
3. Cập nhật `script-trace.md` (A5) và thu thêm evidence (A3, A4).
4. Chạy lại `channel-video-plan` cho chương 01: sửa nhóm B, thêm schema nhóm C.
5. Căn từ (ASR), rồi review lần hai.

## 8. Chưa kiểm được trong lượt review này

- Chưa nghe lại audio; chỉ dùng thời lượng trong JSON.
- Chưa mở lại nguồn gốc Donzé 2017 cho c06/c04 (research ghi đã kiểm).
- Chưa mở ảnh e09, e15, e20, e25, e26; vị trí chữ trên các ảnh đó lấy từ `evidence.md` và `plan.md`.
- Chưa chạy checker tự động của skill (không tìm thấy script trong thư mục skill); các kiểm tra trên làm bằng tay/đoạn mã ngắn.


## 9. Tình trạng sau khi sửa (2026-12-15)

| Mục | Kết quả |
|---|---|
| A1 | Đã đổi lời 01-25 "hơn" → "khoảng" (script, trace, JSON). **Chưa render lại `s_025`.** Chương 5 chỉ nhắc "một nghìn sáu trăm", không cần đổi |
| A2 | Đã bỏ e42; e43 + e44 rơi ở 01-16; thêm vào lời 01-16 nhãn "hai chiếc Omega trên bàn, một quartz một cơ, chỉ để minh hoạ". **Chưa render lại `s_016`** |
| A3 | Thu e45 (đoạn SRF về Interlaken / Viktoria-Jungfrau) cho 01-39 và e46 (SRF: Hayek là cố vấn cho ngân hàng) cho 01-31; `check_evidence.py` exit 0. e46 chỉ chứng minh "cố vấn cho ngân hàng", chưa chứng minh "giao việc" |
| A4 | Gán e35 cho 01-4/01-5 (vòng đen "légende de la Swatch"). Đã thu e47 (Donzé 2011 bản Pháp: 12,4 → 1,9 triệu) cho 01-1, 01-2, 01-7 và e48 (Donzé 2017 tr. 199: "some 90,000 workers") cho 01-8; `check_evidence.py` exit 0 |
| A5 | `script-trace.md` căn lại thành 41 dòng; cờ "lệch số câu" đã hết. 01-3 "suýt biến mất" gắn c03, c05 kèm ghi chú cho honesty-check |
| B1 | Thêm cờ `ảnh chưa kiểm 9:16` cho e20 (01-9) |
| B2 | `label` cho e15 ("ảnh 2011, không phải cuộc họp"); ghi chú tên VICTORIA lấy từ SRF |
| B3 | 01-32 có `evidence: [e25]` và `refs` |
| B4 | Thứ tự rơi e20 → e24 ghi trong cờ 01-9; `lands_at` thuộc nhóm C, chưa làm |
| B5 | Nét mực lùi 0,5 s so với thời điểm ước (thêm trường `keyword_est`), vẫn `estimated` |
| B6 | Cờ 01-10 viết lại thành một ý |
| B7 | Chưa quyết: giữ cờ, đổi lời cờ cho đúng bản chất; chờ chủ kênh |
| B8 | Phần Phủ ảnh liệt kê mọi chuỗi ≥ 4 câu không ảnh mới |
| B9 | Dời ranh giới đoạn: 01-10…01-21 (46,3 s), 01-22…01-29 (30,5 s). Đoạn 3 chỉ vừa đủ 30 s; sau khi render lại audio phải kiểm lại |

### Nhóm C (đã áp 2026-12-15)

| Mục | Kết quả |
|---|---|
| C1 | Mỗi câu có `desk`, `focus`, `clear` (ảnh rời bàn, `fade`). Kế hoạch dọn: e35 ở 01-6; e47, e09, e20, e18, e48 ở 01-15; e43, e44 ở 01-23; e38 ở 01-30; tất cả ở 01-35. `density` giờ suy ra từ số ảnh trên bàn (≤2 thưa, 3–4 vừa, 5–6 đầy, ≥7 chồng), đỉnh ở 01-14 (7 ảnh, chồng) |
| C2 | Mỗi ảnh có `lands` với `at` (ảnh thứ hai cùng câu rơi sau 0,7 s, e15 sau 1,2 s); script kiểm không nét mực nào bắt đầu trước lúc ảnh của nó rơi |
| C3 | `sfx` là danh sách `{sound, at}`; vẫn 2 tick (01-26, 01-41), đã hỏi chủ kênh có bỏ tick 01-41 không |
| C4 | Chưa làm: cần ASR sau khi render lại audio |
| C5 | Chưa làm: chờ `script.en.txt` (bước 7) |
| C6 | Mỗi nét mực có `gloss` tiếng Việt cho cụm được khoanh (trừ vòng VICTORIA); chủ kênh quyết có hiện trên hình không |
