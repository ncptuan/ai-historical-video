# PS-02, chương 01: kiểm trung thực kịch bản

## Lịch sử các vòng

| Vòng | Ngày | Script | Research | Số câu | Truy được | Chưa truy | Gán nhãn sai | Bịa | Verdict | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-17 | c6b49fee, 30 câu | 40a161bf (không có factcheck.md trong thư mục tập; có `deep-research/PS-02/factcheck-review.md`, không dùng như factcheck) | 30 | 25 | 2 | 3 | 0 | chưa | Vòng đầu, chưa có file cũ |

## Kết quả

- 30 câu; 25 sạch (truy được hoặc là chuyển ý/ý kiến nói đúng cách); 5 câu có lỗi. Chưa truy: 2 (7.3, 8.1). Gán nhãn sai: 3 (4.1, 5.1, 11.2). Bịa: 0.
- **Verdict: chưa đủ điều kiện G1.** Cả 5 lỗi sửa bằng vài chữ, không phải viết lại.
- Cách đếm: câu 1.1 và 2.1 (lập hãng 1845, Glashütte, Sachsen) dựa vào dòng "7.12.1845" trong bảng mốc thời gian của research (`chắc chắn`, [3] [4] [8]). Dòng ấy chưa có claim id và chưa có trích dẫn gốc. Mình tính là truy được, nhưng đề nghị research thêm id (xem mục cuối).

## Các câu có lỗi

| Câu | Câu trong script | Lỗi | Claim và trích dẫn | Sửa nhỏ nhất |
|---|---|---|---|---|
| 4.1 | "Walter Lange, người nhà Lange, khi ấy là một người lính bị thương, về nghỉ phép ở Glashütte." | Gán nhãn sai: chuyện lính bị thương, nghỉ phép là lời Lange kể (c35 `theo hãng`), nhưng câu nói như sự kiện. "Theo lời ông" chỉ xuất hiện ở câu 4.2, tức sau. Câu 7.1 hứa "nói rõ chỗ nào chỉ mình ông kể" nhưng đứng sau câu này. | c35 [18]: "on 8 May, in the morning, the bomb alarm went off and our main production building was destroyed in a bombing raid"; trace ghi Lange nghỉ phép 7–15.5.1945. | Đổi thành "Theo lời Walter Lange, khi ấy ông là một người lính bị thương, về nghỉ phép ở Glashütte." Giữ 4.2 như cũ. |
| 5.1 | "Còn một chuyện mình phải nói cho công bằng: có tài liệu ghi rằng thời chiến hãng cũng dùng lao động cưỡng bức cho sản xuất quân sự." | Gán nhãn sai: c29 là `chưa kiểm chứng`. R3 bắt nói nhãn **trước** khi dẫn. Ở đây claim đứng trước, còn "chưa tự kiểm được" ở câu sau (5.2) và không dùng đúng chữ "chưa kiểm chứng". | c29 [13]: "Der größte Teil der Zwangsarbeiter dürfte in den Firmen A. Lange & Söhne bei der Fertigung von Einheitschronometern ... eingesetzt worden sein." ([13] là trang tư liệu của người sưu tầm; [3] EN: "used slave labour to build chronometers, timers, and fuses"). Research: chưa mở được bản kê khai gốc. | Đảo thứ tự: "Còn một chuyện mình chưa kiểm chứng được, nhưng phải nói cho công bằng: có tài liệu ghi rằng ..." Câu 5.2 giữ làm câu chốt. |
| 7.3 | "Người ta mời ông vào công đoàn của chế độ mới." | Chưa truy: "của chế độ mới" là thêm vào, nguồn chỉ nói "the union". | c34 [18]: "I was asked to join the union, but refused." | Bỏ "của chế độ mới": "Người ta mời ông vào công đoàn." |
| 8.1 | "Mà từ chối rồi ở lại nghĩa là có thể bị bắt đi lao động cưỡng bức ở mỏ uranium." | Chưa truy (từ nối nhân quả nguồn không có) và nhãn nói sau. Nguồn nói ông chạy để tránh lao động cưỡng bức ở mỏ uranium. Nguồn không nói "từ chối công đoàn rồi ở lại thì sẽ bị bắt". Câu còn kể rủi ro như sự thật, mà chỉ Lange nói (c04 `theo hãng`, "chưa thấy nguồn thứ ba độc lập"). Phần nhãn chỉ được nói ở 9.3. | c34 [18]: "Subsequently, I avoided forced labour in a uranium mine by fleeing from my hometown one night in November 1948." c04 [5]: "floh Lange in den Westen, um der Zwangsverpflichtung im Uranbergbau zu entgehen." | Bỏ nhân quả, gắn nguồn: "Theo lời ông, ở lại thì ông có thể bị bắt đi lao động cưỡng bức ở mỏ uranium." Câu 8.3 để nguyên được: nó nằm trong tình huống giả định đã báo trước bằng 8.2 và 8.4. |
| 11.2 | "Cha không chịu nổi việc mất hãng và mất nhà, và qua đời chưa đầy một năm sau." | Gán nhãn sai: "không chịu nổi" là cách Lange giải thích nguyên nhân (c34 `theo hãng`). Câu nói như sự thật. Cái chết chưa đầy một năm sau cũng chỉ có từ Lange. | c34 [18]: "He came to live with us in Pforzheim, but he could not cope with the loss of the manufactory and his home. He passed away less than a year later." | Thêm nguồn: "Theo lời ông, cha không chịu nổi việc mất hãng và mất nhà, và qua đời chưa đầy một năm sau." |

## Các mục kiểm khác

- **Nhãn nói đúng:** 4.2 và 9.3 (`theo hãng`), 12.2 ("trang của hãng Lange sau này kể", c39 `theo hãng`), 5.2 (nói chưa tự kiểm được). Các câu 7.2, 7.3, 9.1, 9.2 nằm sau lời báo 7.1 ("phần lớn là lời kể của chính Walter Lange, mình sẽ nói rõ chỗ nào chỉ mình ông kể"), nên mình tính là đã có nhãn. Riêng 11.2 và 4.1 thì không được tính, vì 11.2 đã là câu cuối của đoạn kể cá nhân dài, còn 4.1 đứng trước lời báo.
- **Bịa (R2.1, R2.3):** không có lời thoại, cảm xúc hay thời tiết bịa. Đoạn 8.2–8.4 ("Bây giờ bạn là Walter Lange ...") nói rõ đây là tình huống giả định cho người xem, không phải tái hiện. Các tag giọng ([sad], [tense]...) là hướng đọc, không phải claim.
- **Ý kiến (R2.2, R5, R7):** 10.1 có "theo mình". Không có câu đùa vào người chịu thiệt.
- **Chỉ nghe được (R6):** không có "như hình", "ở đây", "nhìn vào".
- **Điểm tranh luận (R5):** có điểm loại 5 / 3 ("Bạn ở lại, hay bạn chạy?" kèm "theo mình, ... ít ai dám chắc mình sẽ làm khác"). Không dùng loại 1–2 nên không cần có trong research.
- **R1.4:** không có gợi ý mua hay affiliate.
- **Câu 9.2 "sang Tây Đức":** nước CHLB Đức lập tháng 5.1949, sau thời điểm tháng 11.1948. Nguồn [17] của hãng viết "West Germany", c04 chỉ viết "vào phương Tây". Không tính là lỗi, nhưng xem mục quyết định bên dưới.
- **12.2 "GUB trở thành nơi làm việc lớn nhất vùng":** c39 viết về cả "combine" thời Bức màn sắt, không ghi năm, mà script dùng "trở thành" ngay sau năm 1951. Nhãn `theo hãng` đã nói, số người không nêu (đúng với lưu ý của c39). Giữ là sạch.
- **Evidence chữ (R4.4):** script-trace chỉ dựa vào e28 làm `chữ` (c01); e28 có dấu "có" đọc được ở 9:16. Các ảnh còn lại trong trace (e01, e02, e03, e04, e16, e30, e31) là `ảnh`, rủi ro bản quyền thấp.
- **Rủi ro bản quyền cao (R9), để chủ kênh xem, mình không đánh giá:** e06–e14 (ảnh hãng và ảnh sản phẩm). Chương này không dùng tấm nào trong số đó theo trace. Trong e16 (áp phích tuyển thợ Wismut), trang file ghi "freiwillig" (tự nguyện), không chứng minh việc bắt buộc; trace dùng nó ở câu 8.1, nên cần để nó là ảnh nền.

## Claim trong research mà chương này không dùng (thông tin)

c05, c06, c08–c21, c23–c28, c30–c33, c36–c38, c40, c41. Đa số thuộc chương sau (1990–2003). c30 và c31 (quy mô và tên người lao động cưỡng bức) đã bị trace bỏ đúng, vì chỉ có một trang tư liệu.

## Quyết định của chủ kênh

1. **Đoạn lao động cưỡng bức (câu 5.1–5.2):** giữ (với nhãn "chưa kiểm chứng" đứng trước) hay cắt. Giữ thì kể không một chiều; cắt thì chương gọn hơn và không phụ thuộc một trang tư liệu của người sưu tầm. Cả hai đều hợp lệ.
2. **"Tây Đức" ở câu 9.2:** giữ theo lời của hãng hay đổi thành "phía Tây". Đây là lựa chọn về văn phong; không lỗi sự kiện.
3. **Nhãn "theo lời ông":** nói ở từng câu của đoạn 7–11 hay chỉ dựa vào lời báo ở 7.1. Mình đề xuất thêm ở hai câu 4.1 và 11.2 như trên; phần còn lại là chuyện nghe có tự nhiên không.
4. **Research:** thêm một claim id cho mốc "lập hãng 7.12.1845" (kèm trích dẫn) để câu 1.1 và 2.1 truy được bằng id thay vì bằng dòng bảng mốc.
