# PS-10 chương 1 — Kiểm trung thực

## Lịch sử các vòng

| Vòng | Ngày | Script | Research | Số câu | Truy được | Chưa truy | Gán nhãn sai | Bịa | Verdict | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-28 | fa29dd98 (37 câu) | 713619ad (không có factcheck.md) | 37 | 31 | 1 | 0 | 0 | **chưa** | Thêm 4 lỗi lệch nguồn (không nằm trong các cột đếm), trong đó 22.1 sai sự kiện |
| 2 | 2026-12-28 | 74b0d9ff (37 câu) | 713619ad (không có factcheck.md) | 37 | 32 | 0 | 0 | 0 | **đủ điều kiện G1** | Sau apply-review. 4 lỗi lệch nguồn đã đóng. Câu 21.3 nay truy về c53 qua trang nguồn (xem dưới) |

## Số đếm

37 câu: **32** truy được, **0** chưa truy, **5** không cần claim (6.1, 12.1, 20.1, 20.3, 23.1). Gán nhãn sai: **0**. Bịa: **0**. Lệch nguồn: **0**.

**Verdict: đủ điều kiện G1** (không còn lỗi mở).

## Câu có lỗi

Không có.

## Lỗi vòng 1, đã đóng

| Vòng 1 | Bản hiện tại | Kết quả |
|---|---|---|
| 22.1 "Lady Date bằng thép" | 22.1 "hai màu, thép pha vàng" | Khớp c43 ("Rolesor") và đơn kiện đoạn 35–36 |
| 9.1 bỏ chữ "đôi khi" | 9.1 "có khi họ in…" | Khớp Doc 94 tr.4 ("sometimes prints") |
| 18.1 "mình đang cầm" | 18.1 "Rolex cũng có một mẫu chính hiệu giống như vậy" | Khớp c55 ("a comparable genuine Rolex") |
| 19.1 nối khách bối rối với khiếu nại | 19.1, 19.2 tách hai việc | Khớp c10 |
| 21.3 ngày nộp đơn chưa truy | 21.3 (lời không đổi) | Truy về c53: trang nguồn của claim ([2] tr.23) ghi "September 24, 2020"; thêm Doc 94 tr.1 "In September 2020, Rolex sued BeckerTime" |

**Cần biết về 21.3:** câu trích ghi trong c53 chỉ có "September 24, 2016". Ngày nộp đơn nằm ở câu ngay sau đó trên cùng trang nguồn, và ở cụm "trước ngày kiện" của claim. Vòng 1 chưa tính nguồn này nên ghi "chưa truy". Muốn đọc chặt (chỉ tính câu trích đã chép), câu này vẫn chưa truy cho tới khi research có claim riêng: "24.9.2020 Rolex nộp đơn kiện" — Doc 94 tr.1, "In September 2020, Rolex sued BeckerTime".

## Ghi chú (không tính lỗi)

- 15.1 "vì ba lẽ": con số ba là cách kịch bản gom ba điểm toà ghi ở Doc 94 tr.6; toà không tự đánh số. Muốn chặt: "Nhưng toà vẫn thấy chưa đủ."
- 18.1 "vì thế": Doc 94 nối ý này với 17.1 bằng "Further", không phải "because". Chữ "vì thế" là suy ra trong cùng đoạn, không thêm sự kiện. Muốn chặt thì bỏ hai chữ đó.
- 22.1 "chiếc ấy": phán quyết gọi chiếc niêm yết 4.299,98 là "Watch One"; đơn kiện gọi chiếc Two-Tone trả 4.114,98 là "Counterfeit Watch One". Không văn bản nào đã mở viết thẳng hai tên là một chiếc. Cùng cách đánh số, và chiếc đắt hơn ở cả hai văn bản là chiếc One; mình chấp nhận, đã ghi vào `gaps.md`.
- Research c43 vẫn viết "Lady Date thép": lỗi của research, kịch bản hiện đã đúng theo đơn kiện.
- `script-trace.md` lệch số dòng so với kịch bản (23 dòng, trace ghi tới dòng 24). Cần cập nhật trước khi lập kế hoạch dựng.

## Cả kịch bản

- R5: chương này có câu hỏi loại 5 (20.3). Cả tập có loại 3 (chương 2, 3, 4) và loại 1 (chương 2, c22).
- R1.4: không có gợi ý mua hay affiliate. "Bạn có mua không?" là câu hỏi cho người xem.
- R6: không có câu phụ thuộc hình.
- R4.4: theo vòng 1, các hàng `chữ` mà trace dùng đều ghi "đọc được ở 9:16: có".
- R9: không có tấm rủi ro **cao**. Rủi ro trung bình để chủ kênh biết: e03, e122, e123–e126, e133.

## Claim trong research mà cả tập không dùng

c33, c34, c36, c37, c44, c46, c47, c50, c51, c54. (c53 nay đỡ cho ngày nộp đơn.)

## Việc chủ kênh quyết

- 21.3: chấp nhận truy qua c53, hay thêm claim ngày nộp đơn vào research cho rõ (không đổi lời).

## Đã mở lại trong vòng này

Doc 94, Doc 68 (tr.23 và đoạn lời BeckerTime), đơn kiện (Doc 1), 22-10866. Không mở lại blog BeckerTime (c57); dựa vào vòng 1.
