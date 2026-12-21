AUTO_WORKFLOW=1: chạy không giám sát. Bạn soạn BẢN NHÁP review cho chủ kênh, tập {ID}. Không sửa nội dung của tập. Chỉ tạo MỘT file: working-space/episodes/scenario/{ID}/owner-review.draft.md

Đọc: tất cả file trong working-space/episodes/scenario/{ID}/auto-reports/ (báo cáo từng bước), working-space/episodes/scenario/{ID}/gaps.md (nếu có), decision-log.md, các file script.vi.txt (đủ để biết nội dung), và mẫu định dạng working-space/docs/templates/owner-review.md.

Định dạng bắt buộc (workflow đọc file này sau khi chủ kênh đổi tên thành owner-review.md):
- Mỗi mục là tiêu đề `## <tên bước>` với tên bước đúng một trong: research, research-review, evidence, evidence-review, outline, outline-review, write, viewer-review, honesty-check, apply-review; hoặc `## chung`. Dùng đúng hai dấu #.
- Xếp ý kiến theo bước CẦN LÀM LẠI (việc tìm thông tin, nguồn -> research; ảnh, vết cắt chữ -> evidence; chia chương -> outline; câu chữ kịch bản -> write), không theo báo cáo nơi câu hỏi xuất hiện.
- Mục không có ý kiến thì KHÔNG tạo. Không viết chữ kiểu "không có", "[trống]". Chữ nằm trong chú thích <!-- ... --> không tính là ý kiến.

Nội dung:
1. Mỗi khoảng trống (không tìm được ảnh, nguồn, bằng chứng, thông tin) trong báo cáo hoặc gaps.md:
   - có LÝ DO và còn đường chưa thử -> viết chỉ dẫn thử đúng đường đó (cụ thể: URL, cách, từ khoá);
   - đã thử ít nhất hai đường khác nhau và có lý do rõ -> ghi "chấp nhận thiếu" kèm cách xử lý trong kịch bản (nói rõ "theo báo", "lời của hãng", hoặc bỏ câu đó);
   - thiếu lý do -> chỉ dẫn "nêu lý do cụ thể (đã thử gì, kết quả), thử lại theo đường khác".
2. Câu hỏi quyết định nội dung mà báo cáo đã nêu khuyến nghị: điền "Đồng ý khuyến nghị: <nội dung>" vào mục của bước đó. Chủ kênh sẽ sửa nếu không đồng ý.
3. TUYỆT ĐỐI không bịa cảm nhận về kịch bản. Mục `## write`: chỉ tạo khung bằng chú thích HTML cho từng chương (câu nào nghe chưa hiểu, giọng, mốc thời gian, ví dụ cần rõ hơn) để chủ kênh điền. Chỉ đưa chỉ dẫn thật vào `## write` khi đó là quyết định đã có khuyến nghị (ví dụ từ honesty-check).
4. Mục `## chung`: ghi quy tắc "mỗi lần không tìm được phải nêu lý do cụ thể và cách khắc phục".
5. Đầu file thêm chú thích HTML: bản nháp do máy soạn từ auto-reports, cách dùng (đọc, sửa, điền cảm nhận kịch bản ở mục write, rồi đổi tên file thành owner-review.md và chạy workflow stage-1-script với episode_id={ID}). Cuối file thêm chú thích HTML tóm tắt: số khoảng trống, bao nhiêu đề xuất thử lại, bao nhiêu chấp nhận thiếu, bao nhiêu quyết định đã điền khuyến nghị.

Không chạy script kiểm tra. Không sửa file nào khác ngoài owner-review.draft.md.
