AUTO_WORKFLOW=1: chạy không giám sát. Bước `pronounce` của tập {ID}: chuẩn bị bảng phiên âm cho giọng đọc (Vbee) để tên riêng và từ nước ngoài không bị đọc sai. KHÔNG sửa kịch bản, Chỉ sửa MỘT file: working-space/tools/voice/pronounce.json (BẢNG CHUNG mà chủ kênh dùng khi gen audio; thay đổi này được commit trong PR của tập).

Làm theo thứ tự:
1. Chạy `python3 working-space/tools/auto/check_voice_ready.py {ID}`. Mục "Cảnh báo" liệt kê từ chưa có trong bảng phiên âm. Đọc thêm các file working-space/episodes/scenario/{ID}/script/section_*/script.vi.txt để biết từ đó nằm trong câu nào.
2. Đọc bảng chung working-space/tools/voice/pronounce.json để theo đúng kiểu viết (âm tiết nối bằng dấu gạch, đọc như người Việt đọc, ví dụ "Swatch": "Xoách", "Pierre-Yves Donzé": "Pie-eơ I-vơs Đôn-zê"). Giữ nguyên mọi mục cũ và thứ tự của chúng, chỉ THÊM mục thiếu (cuối file). Nếu có file cũ working-space/episodes/scenario/{ID}/pronounce.json (bảng riêng đã thử trước đây), chuyển các mục chưa có trong bảng chung sang bảng chung rồi xoá file riêng đó.
3. Với mỗi từ được báo:
   - tên riêng, tên hãng, viết tắt, từ tiếng nước ngoài: thêm mục "<đúng chữ trong kịch bản>": "<cách đọc>" vào bảng chung. Chọn cách đọc người Việt nghe hiểu và đúng tên nhất có thể (người, hãng, nơi chốn: theo cách đọc gốc, gần với tiếng Việt). Tên gồm nhiều từ thì thêm cả tên đầy đủ và từng phần nếu kịch bản dùng riêng từng phần.
   - từ tiếng Việt bị báo nhầm (ví dụ "Ban" trong "Ban thư ký"): thêm mục đồng nhất "<từ>": "<từ>" để lần sau không bị báo lại.
4. File phải là JSON hợp lệ (dict chuỗi->chuỗi, UTF-8, ensure_ascii=False, thụt lề 2 như hiện tại). Sửa bằng một đoạn python3 đọc, thêm khoá còn thiếu, ghi lại; kiểm bằng `python3 -c "import json;json.load(open('working-space/tools/voice/pronounce.json',encoding='utf-8'))"`.
5. Chạy lại check_voice_ready.py. Còn từ nào bị báo vì tên riêng thì quay lại bước 3. Chỉ dừng khi không còn cảnh báo về bảng phiên âm.
6. Ghi vào working-space/episodes/scenario/{ID}/decision-log.md một mục "Phiên âm": liệt kê các mục thêm mà bạn KHÔNG chắc cách đọc (viết tắt như COMCO, tên người Thụy Sĩ/Đức/Pháp), để chủ kênh nghe thử khi gen audio.

Không chạy script kiểm tra khác. Không sửa file nào ngoài bảng chung pronounce.json, decision-log.md (và việc xoá file bảng riêng cũ nếu có).
