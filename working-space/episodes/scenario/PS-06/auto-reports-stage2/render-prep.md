# Báo cáo giai đoạn 2: bước render-prep (RESULT kind=ok turns=53 cost_usd=0.5686889 secs=5469)

Đã dựng xong cả 3 chương PS-06 và ghép thành `video.mp4`, đạt kiểm tra. Chỉ có độ dài là chưa thật khớp: mỗi video dài hơn giọng 0,79–0,80 s, đúng phần giữ khung cuối `TAIL`.

**File và độ dài** (trong `working-space/episodes/scenario/PS-06/script/`)

| Chương | Video | Độ dài | Giọng + 0,8 s | Đoạn |
|---|---|---|---|---|
| 1 | `section_01/video.mp4` | 245,03 s | 245,04 s | 6 |
| 2 | `section_02/video.mp4` | 172,33 s | 172,33 s | 4 |
| 3 | `section_03/video.mp4` | 210,20 s | 210,20 s | 5 |

- Các đoạn lẻ nằm ở `video-parts/seg_NN.mp4` trong từng chương.
- Cả ba video đo được −14,0 LUFS và có luồng âm thanh AAC.
- Tôi chưa nghe thử tiếng sột soạt của bút và giấy, vì môi trường này không phát được âm thanh. Mức đó vẫn theo hằng `SFX_LEVEL` đã chốt.
- Tôi xem khung cuối của cả ba chương và khung ở giây 2 của chương 1: mọi nét mực đã vẽ xong. Khung cuối chương 2 và 3 còn đủ chữ và hình.

**Các chỉ dẫn của chủ kênh**
- **Thêm nét vẽ tay (cả 3 chương):** `doodles.py` có thêm nhà máy, bánh răng, người, tài liệu, trục thời gian, cái cân, kính lúp, đồng hồ, dấu hỏi. Chương 1 có 10 nhóm, chương 2 có 8, chương 3 có 9. Lần chạy này tôi chỉ chạy lại và dựng, không sửa thêm nét nào.
- **Chương 1, 0:00–0:04:** giấy không còn trắng. Nhà máy vẽ từ giây 0,2, rồi bánh răng ở 1,4 s và dấu hỏi đỏ ở 2,5 s. Tôi đã xem khung giây 1 và giây 2 để chắc có hình.
- **Chương 2, 1:06–1:12:** không còn khoanh tròn trên bảng. Khung giây 66 có gạch chân đúng dòng "30–90 % … Drittkunden" ở trên, khung giây 70 chỉ tô nhẹ ô 2019 và các số vẫn đọc được. Trong 3 chương chỉ còn một `circle` ở câu 01-3 (chữ ETA cam trên mặt tiền, ít chữ). Đoạn nhật ký trước đó của lần này đã ghi nó.
- Tôi đã ghi vào `decision-log.md` việc làm theo chỉ dẫn và kết quả kiểm.

**Còn ước lượng bằng mắt (`box`)**
- Chương 1 có 30 box, chương 2 có 21, chương 3 có 32. Lần này tôi chưa kiểm lại từng box.
- Riêng 01-29 (e46) vòng đỏ còn lấn sang chữ "Form".
- Nếu chủ kênh thấy box nào lệch thì báo chương và câu để tôi chỉnh.

**Chữ nhỏ trên điện thoại:** e09, e19, e68, e69 ở chương 1 (giới hạn của ảnh gốc). Chữ trích văn bản tiếng Đức ở chương 2 và 3 cũng nhỏ.

**Còn thiếu**
- `gloss` (nghĩa tiếng Việt của chữ nước ngoài) không được vẽ, chờ chủ kênh quyết định.
- Chưa có ảnh thật cho 03-1, 03-27, 03-30 (chỉ có nét mực). Muốn thêm ảnh thì cần tác vụ evidence riêng, có nguồn và giấy phép.
- Thiếu hình ngoặc ngang để gộp ba chữ ở 03-30. Cái cân ở 01-40 bỏ vì nhóm chữ đó đã chật.
- Mũi tên nối ở 02-15 chưa vẽ được vì `page.html` không hỗ trợ `link`. Câu này chỉ còn vòng đỏ trên e10.

**Chữ đổi so với kế hoạch:** không có câu nào đổi lời. Giờ từng câu đã khớp giọng mới từ bước kế hoạch trước.

**Trạng thái tập:** PS-06 đã là `🎬 đang dựng` nên tôi giữ nguyên. Tôi không commit; thư mục `video-parts/` và các `video.mp4` đều lớn, cần chủ kênh đồng ý trước khi commit.
