# Rule của kênh: câu chuyện kinh doanh đồng hồ, dựng từ bằng chứng thật

> **Phiên bản:** 1.0.0 (2026-12-14)
> **Dành cho:** chủ kênh và mọi agent (Claude hoặc model khác) làm bất kỳ bước nào của dây chuyền.
> **Vai trò:** đây là luật *làm thế nào*. Định nghĩa *làm gì, file nào, cổng nào* nằm ở [channel-spec.md](../docs/channel-spec.md). Hai file đi cùng nhau; mâu thuẫn thì sửa cả hai, không để lệch.
> **Nguồn gốc:** tổng hợp từ [brainstorm ngách đồng hồ](../../_bmad-output/brainstorm-dong-ho-niche/ideas.md), [brainstorm video từ bằng chứng](../../_bmad-output/brainstorm-video-tu-bang-chung/brainstorm-video-tu-bang-chung.md) và [pipeline-spec.md](../docs/pipeline-spec.md). Mỗi rule ghi `(nguồn: …)` để truy ngược.

Mức độ: **PHẢI** / **KHÔNG ĐƯỢC** là cứng, vi phạm thì chương không qua. **NÊN** là mặc định, lệch thì ghi lý do trong `LOG.md`.

---

## R1. Định vị

1. Kênh kể **câu chuyện kinh doanh của các hãng đồng hồ**: drama (suýt phá sản, cú cược liều, phản bội, một người chống cả ngành), đứng dậy, và bài học kinh doanh. Mỗi tập vừa có cảm xúc vừa có một bài học dễ nhớ. (nguồn: ngách đồng hồ)
2. Series mở đầu: **"Lịch sử hình thành thương hiệu"**. Các series khác (đồng hồ sinh ra để làm gì, đồng hồ đi ngày thường, hãng nhỏ Thụy Sĩ/Đức/Nga, Basel, da và dây) **để dành**, chưa làm.
3. **Chỉ đồng hồ**, chưa đa ngành.
4. Giai đoạn đầu **KHÔNG ĐƯỢC** chèn gợi ý mua, link affiliate, hay "nên mua mẫu nào". Giá trị kênh là kiến thức và câu chuyện. Mục tiêu duy nhất: nội dung hay, video đẹp, kéo lượt xem.

## R2. Trung thực (rule cứng nhất)

1. **KHÔNG ĐƯỢC bịa chuyện.** Không lời thoại, cảm xúc, suy nghĩ nhân vật, con số hay chi tiết "cho sinh động" nếu không có nguồn. (nguồn: quy tắc cứng của chủ kênh)
2. **Tách sự kiện khỏi ý kiến.** Kênh được đưa nhận định riêng, nhưng đọc lên phải nói rõ "theo mình", và trên hình dùng nét đỏ + nhãn ý kiến (R6).
3. Tái hiện (hội thoại, cảnh) chỉ khi có nguồn, hoặc gắn nhãn "minh hoạ giả định" trên hình và trong lời.
4. **Không tạo tranh cãi giả.** Điểm tranh luận phải có thật (R5).
5. Chủ đề còn bàn cãi: kể là còn bàn cãi, nêu các phía. Truyền thuyết: nói rõ là truyền thuyết.

## R3. Nguồn và nhãn claim

**Nhãn claim** (dùng trong `research.md`): `chắc chắn` / `tranh cãi` / `truyền thuyết` / `theo hãng` / `chưa kiểm chứng` / `ý kiến`.

| Nhãn | Được vào kịch bản? | Cách nói |
|---|---|---|
| chắc chắn | Có | Nói thẳng |
| theo hãng | Có | Phải nói "theo hãng" |
| tranh cãi | Có | Kể là tranh cãi, nêu các phía |
| truyền thuyết | Có, ít | Nói rõ là truyền thuyết |
| chưa kiểm chứng | Có, tiết kiệm | Phải nói "chưa kiểm chứng" **trước khi** dẫn |
| ý kiến | Có | Phải nói "theo mình" |

**Thứ hạng nguồn** (giảm dần độ tin cậy, theo chủ kênh): 1) trang lịch sử chính thức của hãng; 2) sách lịch sử đồng hồ; 3) hồ sơ toà án.

- Nguồn không chắc nhưng gây bàn tán (phỏng vấn người trong cuộc, diễn đàn người chơi): được dùng, phải gắn `chưa kiểm chứng`.
- **Claim có lợi cho hãng** (từ trang hãng) **PHẢI** có ≥ 1 nguồn độc lập, hoặc gắn `theo hãng`. Lý do: trang hãng là nội dung tự quảng bá, hay lược bỏ khủng hoảng và tranh chấp. Với sự kiện tranh chấp, hồ sơ toà thường chắc hơn; người làm research phải biết điều này khi xếp ưu tiên.
- **Khi nguồn mâu thuẫn: kể thẳng mâu thuẫn cho khán giả.** (nguồn: quyết định chủ kênh)
- Mỗi claim có URL (hoặc tên sách + trang) và trích dẫn gốc. Mỗi câu kịch bản truy được về một `claim id`.

## R4. Evidence: thu, lọc, gắn nhãn

Evidence là ảnh chụp tư liệu thật (tài liệu, quảng cáo, ảnh đồng hồ, ảnh người) thu **cùng lúc** với research, vì video dựng từ chính chúng. (nguồn: video từ bằng chứng)

1. **Chỉ đưa vào evidence thứ đọc được.** Chữ mờ thì loại ngay lúc thu thập, không đợi đến lúc dựng.
2. Mỗi tấm gắn **một** nhãn mục đích: `dùng làm ảnh` hoặc `dùng làm chữ`. Một tấm phục vụ một mục đích mỗi lúc.
   - `dùng làm ảnh`: chữ mờ cũng được, vì không ai cần đọc.
   - `dùng làm chữ`: kèm **câu cần pick**; chữ phải rõ, không rõ thì loại.
3. Mỗi tấm ghi `ref` (nơi lấy) và **mức rủi ro bản quyền** (R9).
4. Chữ đọc được trên laptop chưa chắc đọc được trên điện thoại. Evidence `dùng làm chữ` **PHẢI** được kiểm ở kích thước điện thoại 9:16, và zoom đúng câu cần pick.
5. Không chỉnh sửa nội dung ảnh (không xoá, thêm, sửa chữ). Lớp ảnh là sự thật.

## R5. Điểm tranh luận (mỗi tập ít nhất một)

Năm loại, theo thứ tự ưu tiên của chủ kênh:

| Loại | Là gì | Bản chất | Ưu tiên |
|---|---|---|---|
| 3 | Đánh giá quyết định ("đúng hay sai?") | ý kiến | **Chính** |
| 4 | Giả định "nếu thì" | ý kiến, gắn nhãn | **Chính** |
| 5 | Lựa chọn của người xem (hãng nào, hướng nào) | ý kiến | **Chính** |
| 1 | Nguồn mâu thuẫn ("Hãng nói / Sách ghi / Toà xác nhận") | sự kiện | Bonus (hiếm) |
| 2 | Chỗ trống tư liệu ("điều chưa ai kiểm chứng được") | sự kiện | Bonus (hiếm) |

Loại 3–5 là ý kiến nên không vi phạm R2, miễn là nói rõ "theo mình". Loại 1–2 chỉ dùng khi có thật.

## R6. Ngôn ngữ trình bày (ba lớp, hai kênh)

**Ba lớp, ba việc:**

| Lớp | Vai trò | Quy tắc |
|---|---|---|
| Ảnh chụp | Sự thật | Không chỉnh sửa |
| Nét mực | Dẫn mắt | **Đen = sự kiện, đỏ = ý kiến.** Chỉ khoanh, gạch, nối |
| Giọng kể | Cảm xúc, ý kiến, phân tích, hài | Ý kiến phải nói "theo mình" |

**Hai kênh độc lập:**
- **Tai nhận đủ 100% nội dung.** Kịch bản **PHẢI** tự đứng được khi chỉ nghe: không viết "như bạn thấy ở đây", "nhìn vào hình này".
- **Mắt chỉ nhận ý chính và liên kết giữa các bằng chứng**, là phần bổ trợ, không cố theo kịp từng chữ.
- Nghe-không-nhìn và nhìn-không-nghe đều phải chấp nhận được. Phụ đề là cầu cho người tắt tiếng.
- Mục tiêu cảm nhận của khán giả: *"kênh này làm tốt quá"*: đủ thông tin, hình dẫn mắt gọn tới điều quan trọng.

**Nét mực:**
- **Một lời, một nét:** mỗi ý lớn trong lời kể ứng với đúng một nét pick. Nét xuất hiện **trước hoặc cùng lúc** với từ khoá, **không bao giờ trễ**.
- Nét chỉ **nhặt** phần đang nói ra khỏi bằng chứng. **KHÔNG ĐƯỢC** viết lại cả nội dung bằng nét vẽ.
- Nét có thể biểu cảm: run và đậm lúc khủng hoảng, mượt lúc đứng dậy.

**Camera và bàn:**
- Zoom in = chi tiết, sự thật. Zoom out = quy mô, hệ quả.
- Mật độ bằng chứng trên bàn đo cảm xúc: thưa lúc khởi đầu, đầy dần, chồng chất lúc khủng hoảng, gọn lại lúc hồi sinh. Cảnh "rơi tứ tung" dùng cho quy mô; các tấm chìm phải mờ, **chỉ tấm đang pick mới sắc nét**.
- Vật đạo cụ gợi ý (hộp công cụ, không bắt buộc): đồng hồ tháo rời, bản vẽ rách hoặc bụi, tờ séc.
- **Không quy định khuôn kết cục.** Hãng có thể tắt hẳn, được cứu, hoặc được cứu nhưng khác xưa; kết cục và hình cuối do câu chuyện thật quyết. Không ép mọi tập thành bài học động lực: kết đắng cũng là bài học kinh doanh.

**Không khí:** ấm, thủ công như sổ tay điều tra (giấy trắng ấm kẻ ô li, ảnh dán, nét mực, chữ viết tay). Không phải bàn sáng lạnh.

**Âm thanh:** tiếng giấy rơi khi bằng chứng xuất hiện, tiếng bút khi khoanh; độ nặng theo quy mô (một tờ nhẹ, cả chồng rơi ầm lúc khủng hoảng); tiếng tích tắc đồng hồ rất nhỏ làm nền, chỉ nổi lên ở khoảnh khắc then chốt. **SFX PHẢI nhỏ hơn giọng đọc.**

## R7. Hài

- Được phép. Hài là lớp bình luận bên lề sổ tay, đến từ **tương phản giữa lời hãng và thực tế**.
- **Chỉ đùa vào:** lời quảng cáo, quyết định, tình huống.
- **KHÔNG ĐƯỢC đùa vào:** người chịu thiệt (nhân viên mất việc, nạn nhân tai nạn, người phá sản).
- Hài là ý kiến: nét đỏ, giọng kể, không nhân danh sự kiện.
- *(Còn mở: viết quy tắc chi tiết hơn sau khi chạy một tập thật.)*

## R8. Giọng kể và phụ đề

1. Một giọng tiếng Việt cố định cho cả kênh (ElevenLabs). Chưa chọn giọng cụ thể.
2. Phụ đề **tiếng Anh**, là **bản dịch**, không phải chép lại. Mỗi câu Việt có đúng một câu Anh, không thêm bớt ý. Cần bước dịch và duyệt riêng.
3. Tên riêng trên hình ghi tiếng Việt; lần đầu xuất hiện kèm tên Anh trong phụ đề. *(Chính sách tên riêng chi tiết: còn mở. Với đồng hồ, tên hãng và dòng giữ nguyên gốc, ví dụ Rolex Daytona.)*
4. Phụ đề viết tay trên dải giấy dán, đặt ngoài vùng UI TikTok che; không lẫn với chữ trong ảnh.
5. Tiếng Việt không có kiểm tra giọng tự động: **nghe bằng tai**, đối chiếu phụ đề Anh với script Việt.

## R9. Bản quyền và nguồn ảnh

1. **Ghi nguồn viết tay trên mặt giấy, ngay dưới ảnh:** `ref: <nơi lấy>`. Không rõ thì ghi `ref: google`; **không để nguồn chưa xác định**. (nguồn nằm trên mặt giấy, không nằm trong phụ đề)
2. **Ba mức rủi ro:**

| Mức | Ví dụ | Dùng |
|---|---|---|
| Thấp | Public domain, Creative Commons, hồ sơ toà công khai | Ưu tiên |
| Trung bình | Ảnh báo chí, trích dẫn tài liệu | Ưu tiên |
| Cao | Ảnh quảng cáo chính thức của hãng | Ít dùng |

3. Chủ kênh **đã chấp nhận rủi ro**: có vấn đề bản quyền thì gỡ video hoặc thoả thuận với bên cung cấp. Đây **không** phải xác nhận hợp pháp, và việc "kênh khác cũng làm vậy" không phải bằng chứng hợp pháp. Agent **không ĐƯỢC** viết hay nói điều gì ngụ ý ảnh đã được cấp phép khi chưa kiểm tra.
4. Ghi mức rủi ro của từng tấm trong bảng evidence. Tập có nhiều tấm mức cao: báo chủ kênh trước khi dựng.
5. Chưa kiểm chứng: ảnh quảng cáo Patek Philippe 1949 (dùng trong demo) có phải public domain không.

## R10. Hình và kỹ thuật

1. Một style duy nhất cho cả kênh (sổ tay điều tra, R6). Lemo-opuscar chỉ là **công cụ render, âm thanh, ghép**; style `one-line` gốc không đặt được ảnh thật rồi vẽ đè, nên trang dựng là **trang tự viết** (xem spec).
2. Dọc 9:16, 1080×1920, h264 + aac, −14 LUFS, true peak ≤ −1 dB. Độ dài chương 30–60 giây.
3. Font viết tay phải hiển thị đủ dấu tiếng Việt (demo: Patrick Hand, OFL).
4. Render xác định (không `Math.random()` không seed). `build.sh` chạy lại được bằng một lệnh.
5. `CREDITS` liệt kê font, giọng, nhạc, dữ liệu bên thứ ba kèm giấy phép.
6. Đồng hồ chỉ xuất hiện dưới dạng **ảnh thật** làm evidence. Hướng vẽ đồng hồ (`watch-kit`) **đã dừng** (xem spec mục 9).
7. Khung bản đồ: kênh hiện không cần bản đồ. Nếu sau này có bản đồ chứa Việt Nam hoặc Biển Đông, áp dụng nguyên mục 7 của [pipeline-spec.md](../docs/pipeline-spec.md) (Hoàng Sa, Trường Sa; không dùng §13 của lemo).

## R11. Cách agent làm việc

1. **Một agent không vừa dựng vừa review chính chương đó.**
2. Cổng duyệt của chủ kênh là bắt buộc: **G1** chốt research + kịch bản (trước khi tốn tiền giọng và token), **G2** xem từng chương.
3. Bước 6 (dịch) và bước chia chương chỉ chạy **sau G1**.
4. Mỗi lần chạy ghi `LOG.md` (ngày, bước, agent, token, số vòng sửa). Đo token trước khi nhân rộng.
5. Khi thấy rule này mâu thuẫn với thực tế hoặc với brainstorm mới: **dừng, hỏi chủ kênh**, không tự diễn giải. Khi chủ kênh quyết, cập nhật rule và ghi vào phần Nhật ký thay đổi bên dưới.
6. Không biết thì nói không biết. Không đoán số, ngày, tên.

---

## Nhật ký thay đổi

| Ngày | Thay đổi |
|---|---|
| 2026-12-14 | v1.0.0: tổng hợp lần đầu từ hai brainstorm và pipeline-spec 0.1.0 |
