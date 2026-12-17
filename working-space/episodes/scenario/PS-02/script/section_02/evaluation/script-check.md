# Kiểm trung thực chương 02 — PS-02 — "Từ chối 2.000 người, bắt đầu từ số không"

## Lịch sử các vòng

| Vòng | Ngày | Script | Research | Số câu | Truy được | Chưa truy | Gán nhãn sai | Bịa | Verdict | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-17 | e87bddfa · 37 câu | 40a161bf (factcheck.md: không có) | 37 | 32 | 2 | 3 | 0 | chưa | Vòng đầu; không có `script-check.md` cũ. `script-trace.md` trong thư mục là của bản script khác (15 dòng, 557 chữ), không khớp bản này (13 dòng) nên không dùng. |

## Tổng

- **37 câu**: 32 không lỗi (truy được về claim, hoặc là chuyển ý/ý kiến đã nói đúng), **2 chưa truy** (4.3, 9.1), **3 gán nhãn sai** (1.1, 11.2, 11.4), **0 bịa**.
- **Verdict: chưa đủ điều kiện G1.** Năm lỗi, đều sửa được bằng cắt hoặc đổi vài chữ, không phải viết lại chương.
- Đã mở nguồn gốc vì trích dẫn trong research quá mỏng: [1] phỏng vấn Blümlein (armbanduhren-online.de, đọc nguyên văn) và [9] Hodinkee JP (đọc nguyên văn). Không nguồn nào không mở được.
- Câu 4.2 ("vì ban lãnh đạo còn mơ hồ về kinh tế thị trường") trong research chỉ có dấu "…" ở chỗ lý do. Đã mở [9]: hồi ký Lange viết GUB lúc đó còn mang di sản CHDC Đức và ban lãnh đạo "quá mơ hồ" về việc công ty vận hành thế nào trong kinh tế thị trường. Chữ "vì" có nguồn, **không phải lỗi**.

## Các câu có lỗi

| Câu | Câu trong script | Lỗi | Claim và trích dẫn | Sửa nhỏ nhất |
|---|---|---|---|---|
| 1.1 | "Một nhà quản lý nhóm đồng hồ thuộc tập đoàn Mannesmann kể rằng ông từng được đề nghị nhận cả một bộ máy gần hai nghìn người." | **Gán nhãn**: c14 là `chưa kiểm chứng` (một nguồn, lời người trong cuộc). R3 đòi nói nhãn **trước** khi dẫn. Câu hook nêu claim trước; lời báo "chỉ có từ chính ông" nằm ở 2.2, sau 1.1 và 1.2. "Kể rằng" chỉ nêu người nói, không nói là chưa kiểm chứng được. | c14: "Wir sollten, wenn schon, den gesamten Apparat in Glashütte mit seinen damals knapp 2000 Beschäftigten übernehmen." Research (bổ sung 2026-12-17): chương dùng c14 thì nói "theo lời Blümlein, mình chưa kiểm chứng được". Không tài liệu độc lập nào ngoài [1]. | Thêm vào hook một vế báo nhãn trước claim, ví dụ "…kể rằng, và mình chưa kiểm chứng được ở đâu khác, ông từng được đề nghị…". Cùng cách này che luôn 1.2 "Ông nói không". |
| 4.3 | "Còn theo Blümlein, họ muốn nhóm của ông nhận luôn cả bộ máy, khi ấy gần hai nghìn người." | **Chưa truy / lệch mốc**: "khi ấy" đặt lời đề nghị vào cuộc nói chuyện mùa thu 1989 của 4.1. Phỏng vấn [1] không nói vậy. Blümlein kể: mùa thu 1989 họ gửi ý tưởng liên doanh lên người đứng đầu tổng combine (khoảng 40.000 người, GUB chỉ là một phần); tháng 2.1990 họ mới đến thăm Glashütte; lời đề nghị nhận cả bộ máy được ông đặt vào "một nửa năm tốt trước thống nhất" (tức khoảng xuân 1990), và người đòi là **Kombinatsleiter** (lãnh đạo combine), không riêng ban lãnh đạo GUB. Research c14 không ghi mốc, và c23 ghi "[1] ghi … đề nghị 1989" là đọc lệch. | [1]: "noch im Herbst 1989 dem Leiter des damaligen Großkombinats … unsere Ideen … unterbreitet"; "Bereits im Februar 1990 konnten wir Glashütte, d.h. die GUB besuchen"; "Davon wollten die Kombinatsleiter jedoch nichts wissen: Wir sollten … übernehmen. Bedenken Sie: Das war ein gutes halbes Jahr vor der Wiedervereinigung" | Bỏ "khi ấy" khỏi liên hệ với mùa thu 1989, hoặc nói đúng mốc của ông: "theo Blümlein, vài tháng trước khi nước Đức thống nhất, lãnh đạo combine muốn…" và thêm mốc này vào research (xem phần quyết định của chủ kênh). "Gần hai nghìn người" giữ nguyên, khớp "knapp 2000". |
| 9.1 | "Trụ sở đầu tiên của hãng là nhà riêng của một người bạn học tiểu học của Lange." | **Chưa truy (nhẹ)**: nguồn nói "địa chỉ" công ty, không nói "trụ sở". Lange: "borrowed address" để đăng ký lại nhãn hiệu. Chính 10.2 (c21) nói lúc ấy không có nhà xưởng, nên "trụ sở" khiến người nghe hiểu có chỗ làm việc ở đó. 9.3 "mở lại ở địa chỉ nhà bạn học cũ" đã dùng đúng chữ "địa chỉ". | c08 ([1]): "Die erste Firmenanschrift lautete «Ernst-Thälmann-Straße 7», die Privatanschrift einer Volksschulfreundin von Walter Lange."; c37 ([18]): "I reregistered the brand using the borrowed address of a former classmate" | Đổi "Trụ sở đầu tiên" thành "Địa chỉ đầu tiên" (hoặc "Địa chỉ đăng ký đầu tiên"). |
| 11.2 | "Nghĩa là hãng có thể không có gì trong tay, mà vẫn có người đứng sau." | **Gán nhãn (ý kiến không có "theo mình")**: đây là suy diễn của người viết để nối c21 với c09, chưa có nguồn nào nói thế. Không phải sự kiện, và là sợi dây "gia đình hay tập đoàn" của tập. R2.2/R5 đòi nói "theo mình". | c09 ([1]): "…an der sich unsere Uhrengruppe dann im Zuge einer substanziellen Kapitalerhöhung mehrheitlich beteiligte"; c21: "quasi aus dem Nichts" / "didn't have any watches…". Research ghi hai lời "có thể đúng cùng lúc", không có câu nào nói hộ cho kết luận này. | Thêm "theo mình": "Theo mình, nghĩa là hãng có thể không có gì trong tay, mà vẫn có người đứng sau." |
| 11.4 | "Mình không tìm được con số nào." | **Gán nhãn (nói chỗ trống sai mức)**: research có hai con số về tỉ lệ vốn lúc đầu: Wikipedia DE ghi VDO 90% từ 1990, Grail Watch ghi đa số tới 1994 rồi 90% cuối thập niên 1990 (c10, `chưa kiểm chứng`, hai nguồn lệch thời điểm). Câu "không tìm được con số nào" nói thiếu: thực tế là có con số nhưng không đáng tin cho năm 1990. Người xem về sau nghe chương 3 nêu 90% sẽ thấy chương này nói chưa đủ. | c10: "Không dùng con số 90% khi chưa có nguồn thứ hai"; điểm tranh luận loại 2 (a): "tỉ lệ cổ phần thật năm 1990 … chưa có nguồn nào". [14] chỉ xác nhận 90% tại **năm 2000** (c32, c41). | Đổi thành "Mình chưa tìm được con số nào đáng tin cho thời điểm ấy." Giữ nguyên chỗ trống loại 2, vẫn không dùng con số 90%. |

## Kiểm các mục khác

- **Số và mốc:** 7.12.1990 (c07, [1] khớp), "gần hai nghìn" (knapp 2000, c14), "một chục" ("ein gutes Dutzend", c15), "cả trăm năm" (1845→1990, c01-bảng mốc), 1951 (c03). Không con số nào lạ.
- **Nhãn nói thành tiếng:** `theo hãng` có ở 10.1, 10.2 ("Hãng nói", "Theo lời Lange"), 4.2 ("Theo hồi ký của Walter Lange"), 9.2 ("Cả Lange lẫn Blümlein đều kể"). `chưa kiểm chứng` được nói bằng lời tự nhiên qua 2.2, "theo ông", "Blümlein nói", "Lại là lời ông", "Cũng theo Blümlein" (R12.5); trừ 1.1 như nêu trên. Không có claim `tranh cãi` hay `truyền thuyết` nào bị kể như đã chắc.
- **Mâu thuẫn nguồn kể thẳng:** 4.2 và 4.3 đặt hồi ký Lange cạnh lời Blümlein ("Theo… Còn theo…"): tốt, đúng R3, giữ khi sửa 4.3.
- **Bịa:** không có lời thoại, cảm xúc, thời tiết, suy nghĩ nhân vật. "Ngồi nói chuyện" (4.1) là cách diễn đạt "có cuộc nói chuyện" của [9], không thêm chi tiết.
- **Ý kiến và hài:** 1.3/6.1–6.3 là điểm tranh luận loại 3, có "theo mình", nêu rõ giới hạn một phía (6.3), và báo chỗ trống (6.4). 9.3 đùa vào tình huống (hãng trăm tuổi ở nhà bạn học), không vào người chịu thiệt (R7). Không có chỗ đùa vào nhân viên GUB.
- **Điểm tranh luận (R5):** có loại 3 (1.3, 6.1–6.4; quyết định có thật, c14) và loại 2 (11.3–11.4; chỗ trống tỉ lệ vốn có trong research). Không ép loại 1.
- **Chỉ nghe (R6):** không có "như hình", "ở đây", "nhìn vào".
- **Gợi ý mua (R1.4):** không có.
- **Evidence `dùng làm chữ` (R4.4):** e19–e25 đều ghi "đọc được ở 9:16 = có" trong evidence.md. Câu pick của e19–e25 khớp với các câu 8.1, 8.2, 9.1, 10.2, 11.1, 12.2, 5.2 của script; không thiếu dấu kiểm nào.
- **Bản quyền cao (R9), chỉ liệt kê, không phán:** e06–e14 (ảnh hãng và ảnh sản phẩm). Script không nhắc ảnh nào; chương này không cần ảnh đồng hồ Lange theo outline, nhưng nếu khâu dựng thả e07–e11 vào chương thì chủ kênh cần biết trước.

## Ghi chú nhẹ (không tính lỗi)

- **2.2** "Toàn bộ chuyện này mình chỉ có từ chính ông": đúng với chuyện từ chối (c14), nhưng "toàn bộ chuyện này" nghe rộng hơn, trong khi chương còn dùng hồi ký Lange (4.2, 9.2, 10.2). Nên thu hẹp, ví dụ "Chuyện từ chối này mình chỉ có từ chính ông".
- **4.1** "mùa thu năm 1989": Hodinkee chỉ ghi "1989" cho cuộc nói chuyện với GUB; "mùa thu" lấy từ [1] cho bước gửi ý tưởng lên người đứng đầu tổng combine. Hai chỗ có thể là cùng một chuỗi việc nhưng không nguồn nào nối chúng. Nếu muốn an toàn, nói "năm 1989".
- **8.1** "động lực ban đầu của ông": [1] viết "Walter Lange và chúng tôi", vừa là Lange vừa là nhóm Blümlein, và nói về việc đề xuất giúp vùng Glashütte năm 1989, không riêng về lúc lập hãng. Hợp lý nhưng hẹp hơn nguồn.
- **3.1** "đã thay tên Lange trên mặt số": c03 ghi tên Lange "biến khỏi mặt số", không ghi bị thay bằng tên GUB. Nhẹ.
- **7.2** "đăng ký lại hãng": [1] ghi "gründete" (lập) Lange Uhren GmbH; "đăng ký lại" là của nhãn hiệu (c37). Nhẹ. "Chạy sang miền Tây" là chuyện c04 nhiều nguồn khớp (Wikipedia DE, cáo phó), không dùng ngày hay nguyên nhân.
- **6.4** "chưa nghe được lời nào" từ nhà máy: đúng (không có lời trực tiếp), nhưng [1] có một câu Blümlein thuật lại rằng đa số nhân viên GUB lúc đó hy vọng một "giải pháp trọn gói" (có người nhận cả xí nghiệp); gián tiếp, từ một phía. Không phải lỗi.
- **12.2** "chỉ khoảng một chục": đúng lời Blümlein ("ein gutes Dutzend"); Wikipedia DE ghi 15 (c15). Có nói "Cũng theo Blümlein", nên đủ.

## Claim trong research mà chương không dùng (thông tin, không phải lỗi)

c01, c02, c05, c06, c12, c16–c20, c22, c24–c33, c35, c36, c38–c41. (c25, c29–c31 vốn đã bỏ theo outline; c10 chỉ dùng làm chỗ trống ở 11.4; c32, c41 để dành cho chương 3.)

## Quyết định của chủ kênh

1. **Mốc của lời đề nghị nhận GUB (4.3).** Hai hướng đều hợp lệ: (a) bỏ hẳn mốc, giữ "theo Blümlein, lãnh đạo combine muốn…"; (b) nói "vài tháng trước khi nước Đức thống nhất" theo [1]. Hướng (b) cần agent research thêm một dòng vào c14 (mốc "ein gutes halbes Jahr vor der Wiedervereinigung", Kombinatsleiter của tổng combine, chuyến thăm tháng 2.1990). Kiểm ra thì c23 ghi "[1] ghi … đề nghị 1989" là đọc lệch, nên claim đó cũng cần sửa.
2. **Cách báo `chưa kiểm chứng` ở hook.** Hoặc chèn vế báo vào ngay 1.1 (như sửa gợi ý), hoặc đảo thứ tự dòng 1–2 để lời báo nguồn đứng trước claim. Chủ kênh chọn cái nào hợp giọng hook hơn.
3. **Lời hứa "mình sẽ quay lại" (11.5) và câu treo 13.2.** Chương 3 phải trả lời cả hai (outline đã dự định: 90% năm 2000, bộ bốn mẫu 24.10.1994). Không phải lỗi của chương này, nhưng nếu chương 3 đổi thì phải sửa 11.5 và 13.2.
4. **Ảnh rủi ro cao e06–e14**: chủ kênh đã chấp nhận e07–e11 theo outline; nhắc lại để biết khi dựng.
