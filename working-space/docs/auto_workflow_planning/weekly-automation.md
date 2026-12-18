# Tự động hoá: mỗi tuần ra 1 tập

Ghi lại ý tưởng thảo luận ngày 2026-12-18. Đây là ý tưởng, chưa triển khai. Giá và giới hạn bên dưới là ước tính từ kiến thức sẵn có, chưa tra lại, cần kiểm tra trước khi quyết.

## Mục tiêu

Một server hoặc dịch vụ tự chạy mỗi tuần, đi từ bước thu thập và viết kịch bản đến khi có video hoàn chỉnh.

## Nguyên tắc: dừng ở các cổng duyệt của người

Pipeline nên tự chạy đến "bản nháp chờ duyệt", không tự chạy 100% đến lúc đăng.
- Review kịch bản, honesty check và kiểm ảnh evidence là phần giữ chất lượng và độ trung thực của kênh. Bỏ hết thì một tập sai sự thật có thể lên kênh mà không ai thấy.
- Đề xuất: chạy đến kịch bản đã qua review và honesty check, gửi thông báo (Telegram hoặc email), người duyệt vài phút, rồi chạy tiếp TTS, render, ghép video dài và short.
- Đăng YouTube làm được qua YouTube Data API, nhưng nên để người bấm đăng.

## Các phương án

| Phương án | Ưu | Nhược |
|---|---|---|
| VPS (5–20 USD/tháng) + cron + `claude -p` | Linh hoạt nhất, máy chạy 24/7, có ffmpeg, không giới hạn thời gian | Phải tự quản server, tốn tiền cố định |
| GitHub Actions (`schedule: cron`) | Rẻ hoặc miễn phí, dễ cấu hình, tự cài được ffmpeg | Mỗi job tối đa 6 giờ, runner yếu, render nặng có thể chậm |
| Claude Code scheduled tasks (cloud, skill `schedule`) | Thiết lập nhanh, dùng quota gói đăng ký | Sandbox có thể chặn mạng (Vbee, nguồn ảnh), chưa biết có ffmpeg không |
| Mac hiện tại + launchd | Miễn phí | Máy phải bật và không ngủ |

## Chi phí

### GitHub Actions
- Runner: repo public miễn phí. Repo private có quota miễn phí khoảng 2.000 phút/tháng (Free) hoặc 3.000 phút/tháng (Pro). Mỗi tuần chạy 1–2 giờ thì khoảng 250–500 phút/tháng, nằm trong quota. Vượt quota khoảng 0,008 USD/phút (Linux 2 core).
- Claude, hai cách xác thực:
  - **Token gói đăng ký** (tạo bằng `claude setup-token`, lưu vào GitHub Secrets tên `CLAUDE_CODE_OAUTH_TOKEN`, dùng với action `claude-code-action`): không tốn thêm tiền, dùng chung quota gói đang trả.
  - **API key**: tính tiền theo token, không ăn quota gói. Một tập đủ các bước có thể tốn vài đến vài chục USD, cần đo thực tế.

### Claude Code sandbox (routines)
- Chạy trên hạ tầng Anthropic, tính vào quota gói đăng ký, không tốn thêm tiền.
- Có giới hạn số lần chạy mỗi ngày, nhưng 1 lần mỗi tuần thì không đáng ngại.
- Rủi ro: mạng ra ngoài (Vbee, nguồn ảnh) và môi trường (ffmpeg). Chưa kiểm chứng.

### So sánh

| | GH Actions + token gói | GH Actions + API key | Claude sandbox |
|---|---|---|---|
| Tiền thêm | Gần như 0 | Tiền token | 0 |
| Dùng quota gói | Có | Không | Có |
| Khả năng chạy được | Cao | Cao | Chưa chắc |

## Điểm cần lưu ý

- **Quota là vấn đề chính, không phải tiền.** Đo thực tế: một tập đủ các bước tốn khoảng 80% cửa sổ 5 giờ của gói Pro (xem phần thiết kế bên dưới).
- Chạy vào giờ không làm việc (ví dụ đêm) để không tranh quota với phiên làm việc.
- Vbee TTS chỉ có async: script phải poll chờ kết quả, xử lý lỗi và timeout.
- Thu ảnh evidence dễ lỗi nhất vì phụ thuộc nguồn web. Cần bước kiểm "đủ ảnh chưa" và báo lại nếu thiếu.
- Điều khoản dùng token gói đăng ký trong môi trường tự động: nên đọc lại điều khoản hiện hành.

## Kế hoạch đề xuất

1. Bắt đầu bằng GitHub Actions + token gói đăng ký (0 đồng thêm, ít rủi ro môi trường nhất).
2. Chạy thử một tập, xem mức quota đã dùng.
3. Dựa trên đó chọn: giữ gói hiện tại, nâng lên Max, hoặc chuyển sang API key. Nếu GitHub runner không đủ, chuyển sang VPS.
4. Thêm thông báo ở các cổng duyệt (Telegram hoặc email).
5. Cân nhắc thử Claude sandbox sau, khi biết rõ mạng và môi trường.

## Thiết kế theo module, 3 giai đoạn (chốt 2026-12-18)

Thông tin: gói Pro (sẵn sàng lên Max), repo private. Chạy tay đến hết giai đoạn 1 mất khoảng 30–45 phút.

### Các giai đoạn

| Giai đoạn | Kích hoạt | Làm gì | Kết quả | Người duyệt |
|---|---|---|---|---|
| 1. Kịch bản | Cron tối thứ 2 | Chọn 1 tập từ slate, research, review research, evidence, outline, viết, viewer review, honesty check, apply review, script-check | Kịch bản hoàn chỉnh cùng báo cáo review | Duyệt kịch bản |
| 2. Video | Người duyệt giai đoạn 1 | TTS (Vbee, async), video plan, plan review, render | Video các chương | Duyệt video |
| 3. Xuất bản | Người duyệt giai đoạn 2 | Ghép video dài và short, publish pack, thumbnail | Bộ đăng hoàn chỉnh | Bấm đăng |

Chỉ giai đoạn 1 chạy theo cron. Giai đoạn 2 và 3 chạy theo sự kiện duyệt, không gắn cứng vào thứ 3 và thứ 4. Người duyệt lúc nào thì chạy tiếp lúc đó.

### Trạng thái và duyệt

- Mỗi tập có một file trạng thái (ví dụ `status.json`) trong thư mục tập: giai đoạn hiện tại, bước nào đã xong. Chạy lại thì bỏ qua bước đã xong (resume được khi lỗi giữa chừng).
- Mỗi giai đoạn kết thúc bằng việc đẩy kết quả lên một nhánh và mở Pull Request. Merge PR là duyệt. Merge xong thì giai đoạn kế tiếp tự chạy.
- Thông báo (Telegram hoặc email) khi một giai đoạn xong, kèm link PR.

### Khi không vừa ý: không cần workflow mới cho từng bước

Dùng một workflow "sửa theo ý chủ" chung cho mọi giai đoạn:
1. Người duyệt ghi góp ý vào `owner-review.md` trong thư mục tập, đặt `verdict: changes` (hoặc `approved`), rồi push hoặc comment trên PR.
2. Workflow sửa chạy với đầu vào là giai đoạn hiện tại và `owner-review.md`.
   - Giai đoạn 1: áp góp ý vào kịch bản (như skill apply-review), chạy lại honesty check và viewer review.
   - Giai đoạn 2: sửa plan hoặc chương bị nêu, render lại chỉ phần đó.
3. Kết quả cập nhật vào cùng PR, thông báo lại. Lặp cho đến khi `approved` hoặc merge.

Với cách này chỉ cần thêm đúng một workflow (sửa), cộng ba workflow giai đoạn. Ý dùng `owner-review.md` của bạn khớp với thiết kế này. Nên cho file có cấu trúc cố định (verdict, góp ý theo chương hoặc theo cảnh) để máy đọc ổn định.

### Nhánh (branch) và sửa tay (chốt 2026-12-18)

- Mỗi giai đoạn tạo một nhánh riêng từ `main` (ví dụ `ps-03/stage-1-script`, `ps-03/stage-2-video`), đẩy kết quả lên và mở PR vào `main`.
- Bạn merge PR (duyệt) thì giai đoạn kế tiếp bắt đầu: tạo nhánh mới từ `main` đã có kết quả giai đoạn trước, rồi mở PR mới. Trigger bằng sự kiện PR đã merge.
- Bạn có thể `git fetch`, checkout nhánh PR, sửa tay (kịch bản, plan...), rồi push lên cùng nhánh. Có hai cách góp ý: sửa trực tiếp, hoặc ghi `owner-review.md` để máy sửa. Dùng cách nào cũng được, hoặc kết hợp.
- Quy tắc để máy và bạn không đè lên nhau:
  - Workflow không bao giờ `force-push` lên nhánh PR. Nó luôn pull trước khi đẩy.
  - Workflow sửa chỉ chạy khi `owner-review.md` có `verdict: changes`, không chạy mỗi khi bạn push.
  - Sau khi bạn sửa tay, nên chạy lại các kiểm tra (honesty check, viewer review) trên bản đã sửa, vì sửa tay có thể làm lệch với research. Có thể là một workflow kiểm tra chạy khi push, hoặc bạn chạy skill ở máy.
- Cấu hình cần có:
  - Bật quyền cho Actions tạo PR trong cài đặt repo.
  - Push hoặc PR do `GITHUB_TOKEN` tạo ra mặc định không kích hoạt workflow khác. Với việc bạn merge bằng tay thì vẫn kích hoạt bình thường. Với việc workflow này gọi workflow kia thì dùng `workflow_dispatch` (`gh workflow run`) hoặc một PAT / GitHub App.
  - Nên bật branch protection cho `main` (bắt buộc merge qua PR) để không ai đẩy thẳng.

### Kho lưu file lớn và cách workflow nói chuyện với nó (chốt 2026-12-18)

Hiểu đúng: runner GitHub bị xoá sạch sau mỗi lần chạy, nên mỗi giai đoạn tải file cần dùng từ kho về, làm việc, rồi đẩy kết quả lên kho. Ví dụ: giai đoạn 1 lấy evidence rồi đẩy lên kho; giai đoạn 2 tải voice và evidence về, render video, đẩy video lên kho.

**Chọn kho (đề xuất, giá và giới hạn chưa tra lại):**

| Kho | Ưu | Nhược |
|---|---|---|
| Cloudflare R2 | Tương thích S3, miễn phí khoảng 10 GB, không tính phí tải ra, xác thực bằng khoá cố định đơn giản | Muốn xem video phải qua link hoặc công cụ |
| Google Drive | Bạn xem video ngay trên điện thoại và trình duyệt, đã quen | Xác thực rắc rối hơn (xem bên dưới) |
| Backblaze B2 / AWS S3 | Ổn định, rẻ | Tương tự R2, phải xem qua link |
| Git LFS | Gần với git nhất | Quota miễn phí nhỏ (khoảng 1 GB lưu trữ, 1 GB băng thông/tháng), không hợp video |

Gợi ý: dùng R2 cho pipeline vì ổn định, hoặc Drive nếu muốn xem tiện. Công cụ `rclone` hỗ trợ cả hai, nên đổi kho sau này chỉ cần đổi cấu hình, không phải viết lại workflow. Ảnh evidence nhỏ có thể để thẳng trong git nếu không nặng.

**Cách GitHub và kho hiểu nhau:**
1. **Chìa khoá:** thông tin đăng nhập kho lưu trong GitHub Secrets (ví dụ cấu hình `rclone`). Workflow đọc secret này khi chạy, không để lộ trong code.
2. **Công cụ:** workflow cài `rclone` rồi dùng `rclone copy` để tải lên và tải xuống.
3. **Quy ước đường dẫn cố định**, ví dụ `kho:ps-03/evidence/`, `kho:ps-03/voice/`, `kho:ps-03/video/`. Biết id tập là biết file ở đâu.
4. **Manifest trong git** (ví dụ `assets.json` trong thư mục tập): liệt kê file nào đã có trên kho, đường dẫn và checksum. Git giữ "con trỏ", kho giữ file thật. Nhờ đó giai đoạn sau kiểm được file đã đủ chưa, và PR cho thấy rõ thay đổi.
5. Mỗi bước đẩy file lên kho ngay khi xong, để chạy lại thì biết bước nào đã có kết quả.

**Riêng Google Drive, các điểm dễ vướng:**
- Dùng tài khoản cá nhân: cần OAuth. Nếu ứng dụng OAuth ở chế độ "testing" thì refresh token có thể hết hạn sau 7 ngày, và cron sẽ bất ngờ hỏng. Phải chuyển sang chế độ production.
- Dùng service account: phải chia sẻ thư mục cho nó. File service account tạo ra có thể gặp lỗi hết quota lưu trữ trên Drive cá nhân. Dùng Shared Drive (cần Google Workspace) thì ổn hơn.
- Vì vậy Drive làm được nhưng cấu hình rắc rối hơn R2.

### Chốt kho: Cloudflare R2 (2026-12-18)

Quyết định: dùng Cloudflare R2, tập trung mọi file lớn ra ngoài git, thư mục có cấu trúc rõ ràng. Giá đã xem trên trang kích hoạt R2 (2026-12-18, chỉ áp dụng cho lớp lưu trữ Standard): lưu trữ miễn phí 10 GB mỗi tháng, phần vượt tính $0,015 mỗi GB mỗi tháng; thao tác Class A (ghi, liệt kê) miễn phí 1 triệu mỗi tháng, vượt tính $4,50 mỗi triệu; thao tác Class B (đọc) miễn phí 10 triệu mỗi tháng, vượt tính $0,36 mỗi triệu; không tính phí tải ra (egress). Ví dụ: lưu 20 GB thì tính 10 GB vượt, khoảng $0,15 mỗi tháng.

**Dung lượng thực tế đã đo trên máy:**
- PS-01: khoảng 1,1 GB (kịch bản và media) + 46 MB evidence.
- PS-02: khoảng 628 MB (trong đó voice và video các chương khoảng 558 MB) + 13 MB evidence.
- Chưa tính video dài ghép hoàn chỉnh, short và thumbnail ở thư mục `publish`.
- Ước tính: mỗi tập khoảng 0,7–1,5 GB nếu giữ hết. 10 GB đủ khoảng 7–10 tập. Muốn chạy lâu hơn thì xoá file trung gian sau khi đăng (xem quy tắc dọn dẹp). Vượt 10 GB thì tính tiền theo GB-tháng, khá rẻ nhưng cần kiểm tra giá hiện hành.

**Cấu trúc thư mục trên R2 (đề xuất):**

```
ai-historical-video/               (bucket)
  PS-03/                           (mỗi tập một thư mục, id tập làm tên)
    manifest.json                  (bản sao manifest, bản chính ở git)
    evidence/                      (ảnh và ảnh cắt tài liệu)
    voice/
      ch01/voice.mp3 ...           (mỗi chương một thư mục)
    video/
      ch01/video.mp4 ...           (video từng chương)
      long/                        (bản ghép dài 16:9)
    publish/
      short/                       (các short đã ghép intro, outtro)
      thumbnails/
    logs/
      2026-12-21-stage1/           (log mỗi lần chạy, theo ngày và giai đoạn)
  _shared/
    intro-outtro/                  (dùng chung nhiều tập)
    music/ , fonts/ , ...
```

Quy tắc:
- Tên thư mục cố định theo id tập và loại file, để biết id tập là biết file ở đâu.
- Mỗi lần chạy lại một file thì ghi đè cùng đường dẫn, và manifest ghi checksum cùng thời điểm. Nếu cần giữ bản cũ thì thêm hậu tố `-r2`, `-r3`.
- Văn bản, plan, `status.json`, `manifest.json` bản chính nằm trong git (có lịch sử, xem diff được).
- Dọn dẹp: sau khi đăng tập, có thể xoá voice và video từng chương (file trung gian), chỉ giữ bản `long`, `short`, `thumbnails`. Dùng quy tắc vòng đời (lifecycle rule) của R2 hoặc một bước dọn trong workflow. Chỉ làm sau khi bạn xác nhận đăng xong.

### Cơ chế test trước để không tốn token vô ích (2026-12-18)

Mục tiêu: lỗi hạ tầng (không đăng nhập được kho, thiếu secret, Vbee từ chối, hết dung lượng...) phải lộ ra trước khi gọi Claude.

1. **Preflight (không tốn token, chạy đầu mỗi giai đoạn, chạy tay được):**
   - Các secret cần thiết đều có (khoá R2, khoá Vbee, token Claude).
   - Ghi thử, đọc lại, xoá một file nhỏ trên R2: chứng minh sẽ lưu được kết quả.
   - Gọi thử Vbee ở mức nhẹ nhất để kiểm tra khoá hợp lệ (nếu Vbee có API kiểm tra tài khoản hoặc số dư).
   - Có `ffmpeg`, font, đủ dung lượng đĩa trên runner.
   - Quyền tạo nhánh và PR hoạt động.
   - Với giai đoạn 2 và 3: các file giai đoạn trước cần dùng có thật trên R2 (đối chiếu manifest).
   - Một lệnh Claude tối thiểu (câu hỏi ngắn) để chắc đăng nhập Claude còn hiệu lực, vì token đăng nhập có thể hết hạn. Tốn rất ít token.
   - Preflight fail thì dừng, không chạy bước tốn token, và gửi thông báo.
2. **Chế độ dry-run (chạy thử toàn bộ đường ống, không gọi Claude):** biến `DRY_RUN=1` làm các bước AI ghi file giả (placeholder) thay vì gọi model. Vẫn chạy thật phần còn lại: chọn tập, nhánh, đẩy lên R2, cập nhật manifest, mở PR, gửi thông báo. Dùng để kiểm tra đường ống sau mỗi lần sửa workflow. Có thể dùng thêm một tập mẫu nhỏ để chạy giai đoạn 2 và 3 thử.
3. **Lưu ngay, xác minh ngay:** sau mỗi bước tốn token, đẩy kết quả lên R2 và kiểm tra (`rclone check` hoặc so checksum) trước khi sang bước tiếp theo. Nếu đẩy lỗi thì dừng ngay. Kết quả không bao giờ chỉ nằm trên runner.
4. **Chạy tiếp được:** `status.json` ghi bước đã xong, nên chạy lại không làm lại bước đã có kết quả.
5. **Giới hạn chi phí:** đặt timeout cho job và cho từng bước, giới hạn số lượt (turn) của mỗi lần gọi Claude nếu công cụ hỗ trợ (cần kiểm tra cờ cụ thể của phiên bản đang dùng), và ghi lại lượng token hoặc quota dùng của từng bước vào log để so sánh giữa các lần.
6. **Log luôn được lưu:** bước đẩy log lên R2 chạy kể cả khi job lỗi (`if: always()`), để biết đã tốn gì và dừng ở đâu.

Thứ tự triển khai đề xuất: (a) preflight + dry-run trước, kiểm chứng đường ống với tập giả; (b) bật Claude cho giai đoạn 1 với một tập thật; (c) đo quota; (d) thêm giai đoạn 2 và 3.

### Lưu ý riêng của thiết kế này

- **Quota: đã có số đo thực tế (2026-12-18).** Trên máy cá nhân, một tập hoàn chỉnh đến bước ra video, chạy bằng Sonnet 5.5, tốn khoảng 80% quota một cửa sổ 5 giờ của gói Pro. Mức này chấp nhận được, nên chưa cần lên Max. Ghi chú: nhận định trước đó "Pro khó đủ" chỉ là phỏng đoán, số đo này thay thế nó.
  - Rủi ro còn lại: (1) các vòng sửa theo `owner-review.md` tốn thêm; (2) giới hạn theo tuần của gói chưa kiểm; (3) chạy lỗi giữa chừng rồi chạy lại sẽ tốn thêm; (4) chỉ còn khoảng 20% quota trong cửa sổ đó nên phải chạy lúc bạn không dùng Claude.
  - Chia 3 giai đoạn vào các ngày khác nhau giúp mỗi giai đoạn rơi vào một cửa sổ 5 giờ riêng, nên tổng 80% không dồn vào một lần.
  - Cách xác nhận: chạy thử và đo quota tiêu hao trên GitHub Actions, đồng thời theo dõi mức dùng theo tuần.
- **Thời gian trên server** có thể khác máy cá nhân (runner GitHub yếu hơn), nhưng mỗi job tối đa 6 giờ nên không lo vượt. Giai đoạn render là phần nhạy nhất.
- **Chỗ lưu file lớn:** đã chốt R2, xem các mục phía trên. Lý do: repo private chỉ có kho lưu trữ nhỏ cho artifact (khoảng 500 MB gói Free, 1 GB gói Pro). Video không nên đi qua đó. Văn bản, plan, ảnh nhỏ để trong git. Video đưa lên kho ngoài (ví dụ Cloudflare R2, S3, Google Drive) và gửi link trong thông báo.
- **Chạy không tương tác.** Mỗi skill phải chạy được mà không hỏi lại người dùng. Cần kiểm lần lượt, và quy định rõ khi gặp chỗ mơ hồ thì ghi vào báo cáo thay vì hỏi.
- **Chọn tập tự động.** Cần quy tắc rõ để chọn tập kế tiếp từ slate (ví dụ tập chưa làm có thứ hạng cao nhất), để cron không chọn sai.
- Giờ cron của GitHub tính theo UTC và có thể trễ vài phút. Tối thứ 2 giờ Việt Nam tương ứng khoảng chiều thứ 2 theo UTC.

## Câu hỏi còn mở

- Đã biết: gói Pro (có thể lên Max), repo private.
- Render video của repo này nặng đến mức nào, runner GitHub có đủ không?
- Các skill hiện tại có cổng duyệt tương tác nào không thể chạy headless?
