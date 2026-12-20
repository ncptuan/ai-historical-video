AUTO_WORKFLOW=1: chạy không giám sát. Bước `pronounce` của tập {ID}: chuẩn bị bảng phiên âm cho giọng đọc (Vbee) để tên riêng và từ nước ngoài không bị đọc sai. KHÔNG sửa kịch bản, KHÔNG sửa working-space/tools/voice/pronounce.json (bảng chung). Chỉ tạo hoặc sửa MỘT file: working-space/episodes/scenario/{ID}/pronounce.json (bảng riêng của tập; render_voice.py và align_longtake.py tự gộp nó với bảng chung, mục của tập thắng khi trùng khoá).

Làm theo thứ tự:
1. Chạy `python3 working-space/tools/auto/check_voice_ready.py {ID}`. Mục "Cảnh báo" liệt kê từ chưa có trong bảng phiên âm. Đọc thêm các file working-space/episodes/scenario/{ID}/script/section_*/script.vi.txt để biết từ đó nằm trong câu nào.
2. Đọc bảng chung working-space/tools/voice/pronounce.json để theo đúng kiểu viết (âm tiết nối bằng dấu gạch, đọc như người Việt đọc, ví dụ "Swatch": "Xoách", "Pierre-Yves Donzé": "Pie-eơ I-vơs Đôn-zê"). Nếu đã có file bảng riêng của tập thì giữ nguyên các mục cũ, chỉ thêm mục thiếu.
3. Với mỗi từ được báo:
   - tên riêng, tên hãng, viết tắt, từ tiếng nước ngoài: thêm mục "<đúng chữ trong kịch bản>": "<cách đọc>". Chọn cách đọc người Việt nghe hiểu và đúng tên nhất có thể (người, hãng, nơi chốn: theo cách đọc gốc, gần với tiếng Việt). Tên gồm nhiều từ thì thêm cả tên đầy đủ và từng phần nếu kịch bản dùng riêng từng phần.
   - từ tiếng Việt bị báo nhầm (ví dụ "Ban" trong "Ban thư ký"): thêm mục đồng nhất "<từ>": "<từ>" để lần sau không bị báo lại.
4. File phải là JSON hợp lệ (dict chuỗi->chuỗi, UTF-8, ensure_ascii=False). Kiểm bằng `python3 -c "import json;json.load(open('working-space/episodes/scenario/{ID}/pronounce.json',encoding='utf-8'))"`.
5. Chạy lại check_voice_ready.py. Còn từ nào bị báo vì tên riêng thì quay lại bước 3. Chỉ dừng khi không còn cảnh báo về bảng phiên âm.
6. Ghi vào working-space/episodes/scenario/{ID}/decision-log.md một mục "Phiên âm": liệt kê các mục thêm mà bạn KHÔNG chắc cách đọc (viết tắt như COMCO, tên người Thụy Sĩ/Đức/Pháp), để chủ kênh nghe thử khi gen audio.

Không chạy script kiểm tra khác. Không sửa file nào ngoài pronounce.json của tập và decision-log.md.
