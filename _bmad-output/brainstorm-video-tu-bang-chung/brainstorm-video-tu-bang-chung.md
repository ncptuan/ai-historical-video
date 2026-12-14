# Hướng video "sổ tay bằng chứng": ảnh thật + nét mực + giọng kể

Kết quả phiên brainstorming 2026-12-14 (Creative Partner). Nhật ký đầy đủ: [ideas.md](ideas.md). Demo đã dựng: [working-space/demo-so-tay-bang-chung](../../working-space/demo-so-tay-bang-chung/README.md).

## Câu hỏi gốc
Vì sao phải vẽ hoạt hình? Thay vào đó, lúc thu evidence để viết kịch bản thì chụp lại tư liệu thật, rồi dựng video từ chính những ảnh đó: tô phần đang nói, thêm phụ đề, ghi nguồn trong video.

## Kết luận: hướng này hợp lý, và đã chốt như sau

**Ý tưởng chính.** Mọi bằng chứng (tài liệu, ảnh đồng hồ, ảnh người) là ảnh chụp đặt trên một mặt giấy trắng ấm có kẻ ô li, như sổ tay điều tra. Nét mực nhặt đúng ý đang nói ra khỏi bằng chứng. Không vẽ hoạt hình, không viết lại cả nội dung bằng nét vẽ.

**Ba lớp, ba việc**
| Lớp | Vai trò |
|---|---|
| Ảnh chụp | Sự thật, không chỉnh sửa |
| Nét mực | Dẫn mắt tới điều quan trọng. Đen cho sự kiện, đỏ cho ý kiến |
| Giọng kể | Cảm xúc, ý kiến, phân tích, hài. Phải nói rõ "theo mình" |

**Hai kênh độc lập.** Tai nhận đủ 100% nội dung, nên kịch bản tự đứng được khi chỉ nghe. Mắt chỉ nhận ý chính và liên kết giữa các bằng chứng, như phần bổ trợ. Mục tiêu cảm nhận của khán giả: "kênh này làm tốt quá".

**Ngôn ngữ trình bày**
- Nét mực chỉ khoanh, gạch, nối. Quy tắc "một lời, một nét": nét xuất hiện trước hoặc cùng lúc với từ khoá, không bao giờ trễ.
- Zoom in là chi tiết, sự thật. Zoom out là quy mô, hệ quả.
- Mật độ bằng chứng trên bàn có thể đo cảm xúc của câu chuyện. Bằng chứng bất lợi rơi tứ tung rồi zoom out để thể hiện độ lớn.
- Nét mực có thể biểu cảm (run và đậm lúc khủng hoảng, mượt lúc đứng dậy).
- Vật đạo cụ gợi ý: đồng hồ tháo rời, bản vẽ rách hoặc bụi, tờ séc.
- Âm thanh: tiếng giấy rơi khi bằng chứng xuất hiện, tiếng bút khi khoanh. Nhỏ hơn giọng đọc.
- **Không quy định khuôn kết cục.** Hãng có thể tắt hẳn, được cứu, hoặc được cứu nhưng khác xưa. Kết cục và hình ảnh cuối tuỳ câu chuyện thật; các mô-típ trên bàn chỉ là hộp công cụ gợi ý.
- Không khí: ấm, thủ công như sổ tay (giấy trắng và nét mực), không phải bàn sáng lạnh.

**Quy trình thu evidence**
- Chỉ đưa vào evidence thứ đọc được. Chữ mờ thì loại ngay từ lúc thu thập và viết kịch bản.
- Mỗi tấm gắn nhãn "dùng làm ảnh" hoặc "dùng làm chữ", kèm câu cần pick. Một tấm phục vụ một mục đích mỗi lúc.
- Chữ đọc được trên laptop chưa chắc đọc được trên điện thoại 9:16. Cần zoom đúng câu và kiểm tra ở kích thước điện thoại.

**Nguồn và bản quyền**
- Ghi nguồn viết tay trên mặt giấy, ngay dưới bức ảnh: `ref: <nơi lấy ảnh>`. Nếu không rõ thì ghi "google", không để nguồn chưa xác định.
- Phân nguồn theo rủi ro: thấp (public domain, Creative Commons, hồ sơ toà công khai), trung bình (ảnh báo chí, trích dẫn tài liệu), cao (ảnh quảng cáo chính thức của hãng).
- Ưu tiên nhóm thấp và trung bình, ít dùng nhóm cao. Nếu có vấn đề bản quyền thì gỡ video hoặc thoả thuận với bên cung cấp. Đây là rủi ro đã chấp nhận, không phải xác nhận hợp pháp.

**Hài.** Được phép, nhưng chỉ đùa vào lời quảng cáo, quyết định, tình huống. Không đùa vào người chịu thiệt.

## Kỹ thuật (lemo-opuscar)
- Style `one-line` gốc là một nét mực liền, không fill, không ảnh nền, nên không tự đặt được ảnh thật rồi vẽ đè. Demo dùng trang tự viết, mượn công cụ render, âm thanh và ghép của lemo.
- Hai style gần nhất để tham khảo cơ chế: `archive-lighttable` (marks bám ảnh, loupe zoom, nhưng bàn sáng lạnh) và `vintage-collage` (ảnh cắt dán trên giấy).
- Demo đã chứng minh hướng này dựng được trong 26 giây, dọc 9:16.

## Việc còn mở
1. Kiểm tra quảng cáo Patek 1949 và các ảnh định dùng có thuộc public domain hay không (chưa kiểm chứng).
2. Kiểm tra độ rõ chữ trên điện thoại 9:16 với evidence thật có độ phân giải đủ.
3. Cập nhật [pipeline-spec.md](../../working-space/docs/pipeline-spec.md): thêm bước thu và lọc evidence (nhãn dùng làm ảnh hoặc chữ, ref nguồn), bỏ khâu hoạt hình và bộ watch-kit nếu chốt hướng này.
4. Tách trang dựng demo thành bộ khung tái sử dụng: nhận danh sách ảnh, nét, lời kể, rồi ra video. Bản đầu có thể là một file cấu hình.
5. Chọn giọng đọc thật (ElevenLabs theo spec) và viết quy tắc hài.
6. Thử với một tập thật, có nhiều bằng chứng, để kiểm tra các mô-típ mật độ bàn và nét mực biểu cảm (chưa thử trong demo).

## Ghi chú nối với phiên trước
Phiên "ngách đồng hồ" (`../brainstorm-dong-ho-niche/`) chốt kênh kể câu chuyện kinh doanh của các hãng đồng hồ, không bịa chuyện, tách sự kiện và ý kiến, và mỗi tập có điểm tranh luận. Hướng video này phục vụ đúng các nguyên tắc đó: bằng chứng thật cho sự kiện, nét đỏ và giọng kể cho ý kiến.
