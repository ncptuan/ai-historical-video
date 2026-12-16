# PS-01 chương 03: kiểm trung thực script.vi.txt (vòng 2)

## Lịch sử các vòng

| Vòng | Ngày | Script | Research | Số câu | Truy được | Chưa truy | Gán nhãn sai | Bịa | Verdict | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-16 | không rõ (trước khi có bảng) | không rõ | 25 | 15 | 0 | 0 | 0 | đủ điều kiện G1 | Lấy từ file cũ ("kiểm lại sau khi sửa", 6 lỗi vòng đầu đã sửa). Lần kiểm đầu 23 câu có 6 lỗi. |
| 2 | 2026-12-16 | be241316 · 29 câu | ad5699f8 · không có factcheck.md | 29 | 16 | 1 | 1 | 0 | chưa | Script đã đổi (11 dòng, 29 câu). 7.2 có phần không truy được tới claim nào; 3.3 thiếu nhãn "theo SRF". Cả hai nhỏ, sửa bằng một vế. |

Kiểm ngày 2026-12-16 trên `script/section_03/script.vi.txt` (11 dòng, 29 câu). Đối chiếu với `deep-research/PS-01.md` (c01–c47), `evidence.md`, `channel-rules.md`. Không có `factcheck.md`. `script-trace.md` chỉ đọc để hiểu ý tác giả; nó đã cũ (khớp bản 10 dòng, 25 câu).

## Kết quả

| Mục | Số |
|---|---|
| Câu | 29 |
| Câu sự kiện | 17 |
| Truy được | 16 |
| Chưa truy | 1 (7.2) |
| Gán nhãn sai | 1 (3.3) |
| Bịa | 0 |
| Câu sạch | 27 |

**Verdict: chưa.** Còn hai lỗi nhỏ, sửa xong là đủ điều kiện G1 về phần script. Việc ngoài script vẫn mở: R4.4 ở mục "Toàn script".

## Câu có lỗi

| Câu | Nội dung | Loại | Claim và trích | Sửa nhỏ nhất |
|---|---|---|---|---|
| 3.3 | "...Hayek khi đó mới chỉ là cố vấn của các ngân hàng." | Nhãn: nguồn lệch kể như chắc | c32 (SRF: "nur als Berater für die Banken"); c18 (Donzé: cố vấn của hội đồng quản trị); c07 dặn nói lên lời thì dẫn "theo SRF". Dòng 2 dẫn SRF nhưng đã sang đoạn khác. | Thêm "theo SRF": "...và Hayek khi đó, theo SRF, mới chỉ là cố vấn của các ngân hàng." Vòng 1 để ở mục ghi chú; nâng lên lỗi vì hai nguồn nói khác nhau. |
| 7.2 | "...một chiếc đồng hồ rẻ, thứ các chủ hãng cũ không tin, rồi nhờ đó cứu ngành." | Chưa truy: chi tiết không có claim id | c23 chỉ nói Hayek tung đồng hồ rẻ và cứu ngành ("La légende de la Swatch veut ainsi que ce soit le lancement par Hayek…"). Vế "các chủ hãng cũ không tin" chỉ có ở lời tóm tắt Donzé trong thân research (dòng 104, nguồn [2]), không nằm trong dòng claim nào. | Thêm claim cho vế đó vào research (khoảng trống của research, không phải bịa), hoặc bỏ vế "thứ các chủ hãng cũ không tin". |

## Điểm đã kiểm và đạt

- **Nhãn R3:** 1.1–1.2 "Hãng Swatch gọi…" (c21, theo hãng); 4.1–4.2 kể mâu thuẫn 1983/1982 (c22, tranh cãi); 6.2–6.3 kể mâu thuẫn 1986/1985 và nói "riêng trang lịch sử của hãng" (c19); 5.1 "theo một cuốn sách" trước khi dẫn (c23); 7.1 "gọi là huyền thoại" đúng chữ Donzé (c23).
- **Khớp nguồn:** 5.2 Thomke "nhận ý tưởng" (c23); 5.3 phụ trách sản xuất từ 1983 (c18); 6.1 "hai năm sau, 1985" mua đa số (c17, c32); 4.3 quartz vỏ nhựa, 51 linh kiện, ETA, Grenchen (c20, c44); 2.1–2.2 SRF ghi Mock, Müller là người phát minh và Hayek cùng Thomke tung ra 1983 (c44, c23); "sếp của hai kỹ sư" từ c23.
- **Không bịa:** không có lời thoại, cảm xúc nhân vật, thời tiết hay cảnh dựng.
- **Ý kiến:** 9.1 "theo mình" ✓; 10.1 là câu giả định ✓; 8.3 "như hãng kể" ✓; 11.2 "làm mình bất ngờ" là cảm nhận người kể, không đùa vào ai (R7) ✓.
- **Điểm tranh luận (R5):** loại 3 (8.2–9.1), loại 4 (10.1), loại 5 (10.2), cộng loại 1 thật có trong research (1983/1982, 1985/1986) ✓.
- **Chỉ nghe:** không có "như hình", "nhìn vào", "ở đây" ✓.
- **R1.4:** không có gợi ý mua hay affiliate ✓.
- **Ghi chú, không tính lỗi:** 2.1 mô tả ETA là "xưởng làm bộ máy đồng hồ của tập đoàn", chỉ truy gián tiếp tới c13, c41; không có claim riêng cho mô tả này ở thời 1983.

## Toàn script

- **Evidence `dùng làm chữ` mà chương dựa vào:** e05, e07, e34, e35, e39 (và e46 nếu gắn cho 3.3). Cột "đọc được ở 9:16" ghi `có`, nhưng chú thích bảng nói `có` nghĩa là đã mở file đọc được, **chưa chiếu lên điện thoại 9:16**. R4.4 đòi kiểm ở kích thước điện thoại, nên chưa đạt. Đây là việc của bước evidence, không phải lỗi script.
- **Bản quyền (R9), để chủ kênh xem:** e34, e35, e39 là trang tài liệu học thuật, mức trung bình; e05, e07 mức thấp. Không tấm nào mức cao.
- **`script-trace.md`** khớp bản cũ (10 dòng, 25 câu), cần viết lại cho khớp 11 dòng, 29 câu.

## Claim trong research mà chương không dùng (thông tin)

- **c24** (16% doanh thu, giới hạn mục hải quan): câu 11.1–11.2 hứa "có con số" cho chương sau.
- c26, c27, c28, c33, c34, c35–c43, c45–c47: thuộc các chương khác.
- c31 (họp Interlaken): vòng 1 có dùng, bản hiện tại đã bỏ.

## Việc của chủ kênh

1. **Hướng (a):** nêu Mock, Müller là người phát minh và nói SRF ghi Hayek cùng Thomke tung ra. Nếu muốn khung gắt hơn thì tự quyết; không dùng "Không phải Hayek" như lời SRF.
2. **7.2:** thêm claim "chủ hãng cũ không tin" vào research hay bỏ vế đó khỏi script.
3. **Giả định ở 10.1:** ETA thuộc ASUAG, và c28 (theo hãng) nói ASUAG đứng trước thanh lý. Giữ nguyên hay thêm một vế cho khán giả biết.
4. **Câu treo 11.1–11.2:** 16% của Donzé là mục "đồng hồ phi kim loại" trong xuất khẩu, không phải doanh thu Swatch (c24). Chương sau phải nói giới hạn này khi đọc con số; chủ kênh cân nhắc chỉnh câu treo cho đúng.
