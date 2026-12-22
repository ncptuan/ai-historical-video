# Rule của kênh: câu chuyện kinh doanh đồng hồ, dựng từ bằng chứng thật

> **Phiên bản:** 1.4.0 (2026-12-21)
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
- **Khi nguồn mâu thuẫn: kể thẳng mâu thuẫn cho khán giả** sau khi đã tìm nguồn thứ hai để kiểm (R12.8). (nguồn: quyết định chủ kênh)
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

## R5. Điểm tranh luận (mỗi chương ít nhất một, mỗi tập có một điểm chính)

Năm loại, theo thứ tự ưu tiên của chủ kênh:

| Loại | Là gì | Bản chất | Ưu tiên |
|---|---|---|---|
| 3 | Đánh giá quyết định ("đúng hay sai?") | ý kiến | **Chính** |
| 4 | Giả định "nếu thì" | ý kiến, gắn nhãn | **Chính** |
| 5 | Lựa chọn của người xem (hãng nào, hướng nào) | ý kiến | **Chính** |
| 1 | Nguồn mâu thuẫn ("Hãng nói / Sách ghi / Toà xác nhận") | sự kiện | Bonus (hiếm) |
| 2 | Chỗ trống tư liệu ("điều chưa ai kiểm chứng được") | sự kiện | Bonus (hiếm) |

Loại 3–5 là ý kiến nên không vi phạm R2, miễn là nói rõ "theo mình". Loại 1–2 chỉ dùng khi có thật.

**Mật độ (R12):** mỗi chương có ít nhất một câu hỏi hoặc điểm tranh luận, gắn với quyết định hoặc sự kiện **có thật trong chính chương đó**. Không ép câu hỏi vào chương không có quyết định nào để đánh giá (R2.4). Khi gộp thành tập, chọn một điểm tranh luận chính làm sợi dây xuyên qua các chương.

## R6. Ngôn ngữ trình bày (ba lớp, hai kênh)

**Ba lớp, ba việc:**

| Lớp | Vai trò | Quy tắc |
|---|---|---|
| Ảnh chụp | Sự thật | Không chỉnh sửa |
| Nét mực | Dẫn mắt và minh hoạ | **Đen = sự kiện, đỏ = ý kiến.** Trên ảnh: chỉ đánh dấu, gạch, nối (dữ liệu dày thì chỉ đánh dấu nhẹ, R6.2). Trên giấy trống: vẽ tay nhiều để diễn giải (R6.1) |
| Giọng kể | Cảm xúc, ý kiến, phân tích, hài | Ý kiến phải nói "theo mình" |

**Hai kênh độc lập:**
- **Tai nhận đủ 100% nội dung.** Kịch bản **PHẢI** tự đứng được khi chỉ nghe: không viết "như bạn thấy ở đây", "nhìn vào hình này".
- **Mắt chỉ nhận ý chính và liên kết giữa các bằng chứng**, là phần bổ trợ, không cố theo kịp từng chữ.
- Nghe-không-nhìn và nhìn-không-nghe đều phải chấp nhận được. Video không có phụ đề (chủ kênh chốt 2026-12-15: quá nhiều chữ trên một màn hình làm rối mắt); chữ trên hình chỉ là ảnh bằng chứng, nét mực và dòng nguồn.
- Mục tiêu cảm nhận của khán giả: *"kênh này làm tốt quá"*: đủ thông tin, hình dẫn mắt gọn tới điều quan trọng.

**Nét mực:**
- **Một lời, một nét:** mỗi ý lớn trong lời kể ứng với đúng một nét pick. Nét xuất hiện **trước hoặc cùng lúc** với từ khoá, **không bao giờ trễ**.
- Nét trên ảnh chỉ **nhặt** phần đang nói ra khỏi bằng chứng. **KHÔNG ĐƯỢC** viết lại cả nội dung bằng nét vẽ. (Nét vẽ trên giấy trống thì khác: đó là hình minh hoạ, xem R6.1.)
- **R6.2. Ảnh hoặc bảng dày thông tin chỉ đánh dấu nhẹ (chủ kênh chốt 2026-12-21).** Khi một ảnh có nhiều thông tin (bảng, trang văn bản dày, ảnh chụp tài liệu, nhiều dòng chữ sát nhau), **KHÔNG khoanh tròn**: vòng khoanh che chữ quanh nó và làm nhoè cả bảng. Chỉ **tô mờ** đúng dòng hoặc ô cần pick: `highlight` (lớp màu nửa trong suốt phủ đúng ô/dòng, cao bằng `box`, chữ bên dưới vẫn đọc được; ưu tiên số một, kể cả khi pick một ô trong bảng, ví dụ ô 2019 của một bảng tỷ lệ; hai ô thì hai `box`), `underline` (gạch chân), hoặc khung mảnh. **Khoanh tròn (`circle`) chỉ cho mục tiêu nhỏ, đứng riêng** (một con số, một cái tên, một chi tiết của ảnh vật), nơi vòng không chạm chữ khác. `box` luôn khít đúng chữ cần pick, không rộng hơn. Ảnh `chữ` có nhiều dòng thì mặc định là `highlight` hoặc `underline`; `check_plan.py` cảnh báo khi một `circle` nằm trên ảnh `chữ` mà `box` rộng hoặc mỏng (dạng một dòng chữ).
- Nét có thể biểu cảm: run và đậm lúc khủng hoảng, mượt lúc đứng dậy.

**Nét vẽ trên giấy (R6.1, thêm 2026-12-15, nâng 2026-12-21 theo chủ kênh):** nét trên ảnh (ở trên) chỉ đánh dấu, gạch, nối. Ngoài ra, chỗ nào không có ảnh để pick thì lời kể được **vẽ thẳng lên giấy** bằng mực: chữ viết tay ngắn, mũi tên, khung, thang thời gian, sơ đồ, và **hình vẽ minh hoạ** (người, nhà máy, tờ văn bản, đồng xu, bánh răng, kính lúp, cái cân, đồng hồ, dấu hỏi, tia chớp...).

**Vì sao nâng (chủ kênh, 2026-12-21):** video chỉ lấy evidence rồi khoanh điểm quan trọng thì hay nhưng nhàm, kênh khó cạnh tranh. Vẽ tay là thế mạnh của kênh: phải vẽ **thật nhiều** để khán giả bất ngờ vì khả năng vẽ, mà vẫn giữ mọi luật trung thực ở dưới.

0. **Nét vẽ nhiều là mặc định, không phải ngoại lệ (2026-12-21).**
   - **Hook, 3-4 giây đầu chương không bao giờ là giấy trắng:** phải có thứ để nhìn hoặc thứ đang vẽ ra (hình, chữ viết tay, ảnh rơi xuống). Nếu chưa có ảnh nào ở đầu chương thì vẽ ngay một hình gợi cảnh hoặc câu hỏi của chương.
   - **Mật độ tối thiểu mỗi chương:** (a) ít nhất một nhóm nét vẽ cho mỗi khoảng 3-4 câu kể; (b) mọi câu trên 5 giây mà bàn không có ảnh để pick phải có nét; (c) mỗi chương có vài hình vẽ hẳn (người, vật, nơi chốn, sơ đồ khối có mũi tên), không chỉ chữ và gạch chân; (d) quan hệ "ai làm gì với ai", "A rồi B", "A hơn B" vẽ thành ô + mũi tên, cái cân, trục thời gian, thay vì chỉ nói.
   - **Đa dạng:** không lặp một kiểu hình trong cả chương; đổi giữa hình, sơ đồ khối, trục thời gian, chữ lớn một con số đã có nguồn.
   - **Vẽ để diễn giải, không trang trí:** mỗi hình phải gắn với một ý trong câu đang nói (R6.1.3); hình không có ý để gắn thì bỏ.
   - Thư viện hình: `working-space/tools/render/ink.py` (docstring đầu file liệt kê hình và hàm tiện); thiếu hình cần dùng thì chủ kênh/biên tập viên bổ sung vào thư viện, không vẽ bằng `path` ước chừng cho từng chương.
1. **Phủ nét:** câu nào đang đọc mà màn hình không có nét nào chạy theo thì phải có nét vẽ trên giấy; không để giấy trắng quá khoảng 5 giây khi lời đang kể. Câu chuyển ý ngắn thì được bỏ.
2. **Màu:** đen = lời dẫn, sự kiện; đỏ = ý của mình, câu hỏi gửi người xem, lời nhắc ("nhớ con số này", "sẽ quay lại"), lời rào đón ("đây là lập luận của một sử gia").
3. **Chỉ nhặt ý, không chép lại lời:** chữ trên giấy là từ khoá và quan hệ (A → B, A ≠ B, mốc năm), không viết lại cả câu.
4. **Không bịa số:** sơ đồ không dựa trên số liệu có nguồn (đường cong, mũi tên giảm) phải ghi tay "hình phác" hoặc "không theo số liệu". Số và năm vẽ lên giấy phải có trong claim của câu đó.
5. **Hình phác không thay ảnh thật:** vẽ đồng hồ/vật bằng mực chỉ là chỗ giữ; có ảnh thật đủ nguồn và giấy phép thì thả ảnh thay vào. Hình minh hoạ chung (người, nhà máy, đồng xu...) không phải là bằng chứng và không được dùng để ngụ ý một chi tiết có thật (số lượng, hình dạng, địa điểm cụ thể) mà claim không có.
6. **Ảnh minh hoạ không che nhau:** ảnh dọc/ảnh đồng hồ minh hoạ thu nhỏ (cao tối đa khoảng 480 px trên bàn), đứng cạnh nhau, ảnh này không được che ảnh kia.
7. **Bàn:** nhóm nét vẽ đặt dưới mọi thứ đang nằm trên bàn; dọn ảnh cũ trước khi vẽ sơ đồ cần chỗ rộng.
8. **Nguồn kẹp dưới ảnh (chủ kênh chốt 2026-12-17):** mọi ảnh evidence và ảnh minh hoạ hiện trên bàn đều có dòng nguồn viết tay ngay bên dưới (`refs` trong `chapters.json`, lấy từ cột `ref` của `evidence.md`: tác giả, năm, giấy phép). Ảnh nào không có dòng này là lỗi. Ảnh minh hoạ nhỏ dùng bản rút gọn ("Tác giả, CC BY-SA 4.0") để hai dòng nguồn cạnh nhau không chạm nhau.
9. **Chữ cho khán giả không đè lên ảnh (chủ kênh chốt 2026-12-17):** chữ viết tay, nhãn "ý kiến của mình", nhãn `minh hoạ` và mọi chữ khác dành cho người xem không được nằm chồng lên ảnh evidence, nhất là ảnh chữ (trích văn bản): khán giả sẽ không đọc được cả hai. Chữ nằm ở chỗ giấy trống (dưới hoặc cạnh ảnh); nhãn "ý kiến của mình" do `page.html` tự dời tới chỗ ít chồng ảnh nhất. Ảnh minh hoạ đặt cạnh nhau phải có `dx` riêng, không để cùng giữa bàn.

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

## R8. Giọng kể

1. Một giọng tiếng Việt cố định cho cả kênh (ElevenLabs). Chưa chọn giọng cụ thể.
2. Không có phụ đề, ở mọi ngôn ngữ.
3. Tên riêng trên hình ghi tiếng Việt. *(Chính sách tên riêng chi tiết: còn mở. Với đồng hồ, tên hãng và dòng giữ nguyên gốc, ví dụ Rolex Daytona.)*
4. Tiếng Việt không có kiểm tra giọng tự động: **nghe bằng tai**, đối chiếu với script Việt.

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
2. Dọc 9:16, 1080×1920, h264 + aac, −14 LUFS, true peak ≤ −1 dB. Độ dài **chương khoảng 3–5 phút** (đăng TikTok): là mức tham chiếu, không phải ngưỡng cắt (R12). Trong chương, dựng và sửa theo **đoạn 30–60 giây** (đơn vị render, không phải đơn vị đăng). Khi gộp chương thành video YouTube thì **giữ nguyên layout dọc 9:16**, không đổi tỉ lệ.
3. Font viết tay phải hiển thị đủ dấu tiếng Việt (demo: Patrick Hand, OFL).
4. Render xác định (không `Math.random()` không seed). `build.sh` chạy lại được bằng một lệnh.
5. `CREDITS` liệt kê font, giọng, nhạc, dữ liệu bên thứ ba kèm giấy phép.
6. Đồng hồ chỉ xuất hiện dưới dạng **ảnh thật** làm evidence (xem R12.7 về việc bổ sung ảnh đồng hồ lúc viết kịch bản). Hướng vẽ đồng hồ (`watch-kit`) **đã dừng** (xem spec mục 9).
7. Khung bản đồ: kênh hiện không cần bản đồ. Nếu sau này có bản đồ chứa Việt Nam hoặc Biển Đông, áp dụng nguyên mục 7 của [pipeline-spec.md](../docs/pipeline-spec.md) (Hoàng Sa, Trường Sa; không dùng §13 của lemo).

## R11. Cách agent làm việc

1. **Một agent không vừa dựng vừa review chính chương đó.**
2. Cổng duyệt của chủ kênh là bắt buộc: **G1** chốt research + kịch bản (trước khi tốn tiền giọng và token), **G2** xem từng chương.
3. Bước 6 (dịch) và bước chia chương chỉ chạy **sau G1**.
4. Mỗi lần chạy ghi `LOG.md` (ngày, bước, agent, token, số vòng sửa). Đo token trước khi nhân rộng.
5. Khi thấy rule này mâu thuẫn với thực tế hoặc với brainstorm mới: **dừng, hỏi chủ kênh**, không tự diễn giải. Khi chủ kênh quyết, cập nhật rule và ghi vào phần Nhật ký thay đổi bên dưới.
6. Không biết thì nói không biết. Không đoán số, ngày, tên.

## R12. Kịch bản

Kênh kể chuyện, không đọc báo cáo. Kịch bản chính xác nhưng khô là kịch bản chưa xong.

**Ưu tiên: TikTok.** TikTok là nguồn kéo khán giả chính, nên **chương là sản phẩm chính**. Kịch bản viết, duyệt và dựng từng chương một.

**Đơn vị.**
- *Chương* = một video TikTok, khoảng 3–5 phút (tham chiếu ~420–800 chữ đọc chậm kiểu người kể chuyện). **Độ dài do câu chuyện quyết, không cắt cho đủ 5 phút.** Chương ngắn hơn hay dài hơn một chút đều được nếu nó trọn một nhịp truyện.
- *Đoạn* = 30–60 giây, đơn vị dựng và sửa trong chương.
- *Tập* = các chương của một câu chuyện `PS-xx` gộp lại (YouTube, vẫn 9:16). **Không quy định số chương hay tổng độ dài.** Làm từng chương; khi nội dung cần truyền đạt đã hết thì gộp thành tập.

**Chia chương theo câu chuyện.** Ranh giới chương đặt ở chỗ **một nhịp truyện khép lại và một câu hỏi mới mở ra**, không ở mốc thời gian. Mỗi chương phải trả lời được ba câu trước khi viết: (1) chương này kể điều gì mà một video đứng riêng cũng trọn? (2) khán giả tò mò điều gì khi mở đầu, và đoạn nào trả lời? (3) cuối chương, câu hỏi nào còn treo khiến người ta muốn xem chương sau? Không trả lời được thì gộp chương hoặc chia lại. Cấm chia ở giữa một khủng hoảng hay một cú ngoặt mà chương đầu không có lời giải nào.

**1. Các nhịp truyện (hồ sơ vụ án).** Gợi ý để kiểm kịch bản đã đủ chưa, không phải khuôn bắt buộc hay số chương cố định. Mỗi chương gánh một hoặc vài nhịp:

| Nhịp | Việc | Lưu ý |
|---|---|---|
| Hook | Một tình huống hoặc mâu thuẫn, không giới thiệu | ≤15 giây đầu mỗi chương; phải đúng sự thật, không giật tít |
| Cái đang bị đe doạ | Một con số cho thấy quy mô, kèm một con người | Không kể lịch sử dài |
| Đáy | Khủng hoảng | Không đùa người chịu thiệt (R7) |
| Cú ngoặt | Một quyết định hoặc một người | Chỗ cảm xúc đổi chiều |
| Cái giá | Điều bị cắt bỏ, ai chịu thiệt | Tránh thần tượng hoá |
| Kết cục + tranh luận chính | "Đúng hay sai?" theo mình | Mở câu hỏi, không áp đáp án |
| Bài học | Một câu người xem nhắc lại được | Kết đắng cũng được (R6) |

**2. Bố cục chương.** Mỗi chương tự đứng được như một video TikTok: (a) mở bằng câu hỏi hoặc tình huống gây tò mò, không bằng "ở chương trước"; (b) một nhịp chính, trọn vẹn; (c) ít nhất một câu hỏi hoặc điểm tranh luận (R5); (d) kết bằng một câu treo sang chương sau. Người xem từ TikTok có thể chỉ xem đúng chương này, nên vẫn phải hiểu: nhắc lại vai trò người, hãng, vật trong lần xuất hiện đầu mỗi chương.

**3. Viết để nghe.** Câu ngắn, mỗi câu một ý, xưng "mình" – "bạn". Cấm giọng báo cáo ("cụ thể là", "đáng chú ý", "có thể thấy rằng"). Cấm đoạn liệt kê năm tháng liền nhau: mỗi mốc phải kèm một việc cụ thể.

**4. Tên và số.** Mỗi câu chỉ một tên riêng hoặc một con số mới. Mỗi đoạn 30–60 giây tối đa 3 con số mới. Số làm tròn và so sánh ("gần một nửa", "chỉ còn 1 phần 500"); số chính xác nằm trên hình và phụ đề. Người lạ vào truyện kèm vai trò ngay lần đầu ("Hayek, nhà tư vấn ngân hàng thuê").

**5. Nguồn thành một phần câu chuyện.** Nhãn R3 phải nói tự nhiên, không như chú thích: "Hãng kể là…, nhưng tài liệu độc lập ghi…", "Chỗ này mình chưa kiểm chứng được, nên cứ coi là tin đồn." Mâu thuẫn nguồn là một nhịp truyện, không phải ghi chú cuối bài.

**6. Ý kiến và hài.** Mọi ý kiến có "theo mình" (R2, R5). Hài theo R7.

**7. Gắn sự kiện với đồng hồ.** Mục tiêu: mỗi chương nối sự kiện với ít nhất một ảnh đồng hồ thật, vì chỉ ảnh tài liệu thì khô.
- **Ảnh đồng hồ đẹp ngay từ bước evidence (chủ kênh chốt 2026-12-21).** Ảnh đồng hồ đẹp (cận cảnh mặt số, bộ máy, ảnh sản phẩm, ảnh hiện vật bảo tàng, ảnh lịch sử đúng thời) là thứ kéo người xem; không đợi tới bước kịch bản. Bước `channel-slate-evidence` **chủ động tìm** loại ảnh này theo skill của nó. Mục tiêu tối thiểu **8-10 ảnh đồng hồ đẹp, dùng được** cho mỗi tập (đủ làm hình mở đầu chương và hình nền giữa các tài liệu), đa dạng: chính hãng/mẫu trong câu chuyện, đối thủ, đồng hồ cùng thời, bộ máy, xưởng/ảnh lịch sử. Không đủ số thì ghi lý do và các hướng đã thử vào `gaps.md`. Mọi ảnh vẫn qua đủ nhãn, `ref` (tác giả, năm, giấy phép), `đúng vật?` như dưới đây; **không bịa nguồn hay giấy phép**, không dùng ảnh quảng cáo/ảnh chính thức của hãng nếu không có giấy phép rõ (R9.2).
- Ở bước lập kế hoạch và viết kịch bản (bước 5), biên tập **ĐƯỢC** tìm thêm ảnh đồng hồ (mẫu liên quan tới sự kiện) và lưu vào `evidence/`. Mỗi tấm thêm vào phải được ghi vào `evidence.md` với đủ nhãn, `ref`, mức rủi ro như R4 và R9.
- Thêm cột **đúng vật?** với ba giá trị: `đúng vật` (chính chiếc đồng hồ trong sự kiện), `cùng mẫu` (cùng mẫu hoặc đời, khác chiếc), `minh hoạ` (chỉ gợi hình). **Nhãn tay trên hình** là chỗ nói rõ khi là `cùng mẫu` hoặc `minh hoạ` ("cùng mẫu, không phải chiếc trong vụ này" / "minh hoạ"), hiện cùng lúc ảnh rơi. **Lời kể KHÔNG thêm** vế kiểu "chiếc trên hình chỉ là ảnh minh hoạ" hay "đây là chiếc cùng mẫu": nghe như đọc chú thích, như trích dẫn (chủ kênh quyết 2026-12-16). Lời chỉ cần không khẳng định ảnh là vật thật ("đây chính là chiếc…"); nếu câu nói về một chiếc cụ thể mà ảnh chỉ là cùng mẫu/minh hoạ, đổi ảnh hoặc bỏ ảnh, đừng vá bằng vế lời. **KHÔNG ĐƯỢC** để người xem tưởng ảnh minh hoạ là vật thật của sự kiện (R2).
- Ảnh đồng hồ không tạo claim. Mọi điều nói về nó (năm, số lượng, giá, tính năng) vẫn truy về `claim id` trong `research.md`.
- Ưu tiên nguồn rủi ro thấp (Wikimedia Commons, Creative Commons, bảo tàng), rồi ảnh báo chí. Ảnh quảng cáo hay ảnh chính thức của hãng là rủi ro cao (R9.2).
- Ảnh thêm ở bước kịch bản đi qua kiểm evidence như ảnh thu lúc research, trước G1.

**8. Nguồn lệch thì phải kiểm lại trước khi viết.** Claim nào chương sắp dùng mà mang nhãn `tranh cãi` hoặc `chưa kiểm chứng`, hoặc hai nguồn nói khác nhau về cùng một điều: biên tập **PHẢI** đi tìm và mở nguồn độc lập thứ hai (hồ sơ nhà nước, toà án, bài nghiên cứu, báo đương thời) để xác minh **trước khi** viết câu đó. Kiểm xong thì ghi kết quả vào research (xem skill `channel-script-planning`, Bước 2). Chỉ khi đã thử thật mà không mở được hoặc không có nguồn thứ hai mới được kể là "còn lệch", và phải nói rõ với khán giả (R3). Không được chọn một phía cho câu chuyện gọn hơn.

**9. Cổng.** Kịch bản qua `channel-script-viewer-review` và `channel-script-honesty-check` trước G1 (R11).

---

## Nhật ký thay đổi

| Ngày | Thay đổi |
|---|---|
| 2026-12-22 | R6.2 làm rõ theo chủ kênh: nội dung evidence dày thì **tô mờ** (`highlight`, phủ đúng ô/dòng) thay vì khoanh tròn, vì vòng khoanh che nội dung; renderer `page.html` tô theo chiều cao `box` thay vì dải mảnh cố định |
| 2026-12-21 | v1.4.0, theo review video PS-06 của chủ kênh: (1) R6.1 nâng: vẽ tay nhiều là mặc định, hook đầu chương không giấy trắng, mật độ tối thiểu, bộ hình vẽ mở rộng trong `ink.py`; (2) R12.7: bước evidence chủ động tìm ảnh đồng hồ đẹp, tối thiểu 8-10 ảnh/tập; (3) R6.2 mới: ảnh/bảng dày thông tin không khoanh tròn, chỉ đánh dấu nhẹ (`highlight`, gạch chân), `check_plan.py` cảnh báo |
| 2026-12-17 | R6.1 thêm mục 8 (mọi ảnh có dòng nguồn viết tay bên dưới) và 9 (chữ cho khán giả không đè lên ảnh evidence), theo review video PS-02 chương 1 |
| 2026-12-15 | v1.3.0: R6.1 mới: nét vẽ độc lập trên giấy (phủ nét, màu, không bịa số, hình phác, ảnh minh hoạ không che nhau). Nới câu "chỉ khoanh, gạch, nối" cho nét trên ảnh |
| 2026-12-14 | v1.0.0: tổng hợp lần đầu từ hai brainstorm và pipeline-spec 0.1.0 |
| 2026-12-14 | v1.2.0: R12.8 mới: nguồn lệch / `tranh cãi` / `chưa kiểm chứng` mà chương sắp dùng thì phải mở nguồn thứ hai kiểm lại trước khi viết (ghi vào bản research). R12.8 cũ thành R12.9 |
| 2026-12-14 | v1.1.0: thêm R12 (kịch bản). Sửa R10.2: chương 3–5 phút (TikTok), đoạn dựng 30–60 giây, YouTube ghép chương giữ 9:16. R5: mỗi chương có câu hỏi/điểm tranh luận. Cho phép bổ sung ảnh đồng hồ ở bước kịch bản (R12.7). Chương là sản phẩm chính (TikTok), chia theo nhịp truyện, không cắt theo giờ; tập không quy định độ dài hay số chương |
