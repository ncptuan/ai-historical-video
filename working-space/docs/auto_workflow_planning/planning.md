# Kế hoạch triển khai luồng tự động hoá hàng tuần

Ngày lập: 2026-12-18. Trạng thái: **kế hoạch, chưa triển khai gì**.
Thiết kế và lý do nằm ở [../weekly-automation.md](../weekly-automation.md). File này chỉ liệt kê việc cần làm, theo thứ tự.

## Tóm tắt thiết kế đã chốt

- 3 giai đoạn: (1) kịch bản, cron tối thứ 2; (2) video, chạy khi bạn duyệt; (3) xuất bản (video dài, short, thumbnail), chạy khi bạn duyệt.
- Mỗi giai đoạn tạo nhánh riêng và mở PR. Merge PR là duyệt. Chưa vừa ý thì sửa tay trên nhánh, hoặc ghi `owner-review.md` để workflow sửa chung chạy.
- Chạy trên GitHub Actions, Claude dùng token gói đăng ký (gói Pro). Đo thực tế: 1 tập tốn khoảng 80% một cửa sổ 5 giờ, chạy Sonnet 5.5.
- File lớn lưu ở Cloudflare R2, văn bản và trạng thái ở git.
- Có preflight (không tốn token) và dry-run (không gọi Claude) trước khi chạy thật.

## Phát hiện khi kiểm tra repo (2026-12-18)

Ba điểm dưới đây ảnh hưởng đến kế hoạch và cần bạn quyết định ở phần "Việc cần chốt".

1. **Căn từ dùng `mlx-whisper`** ([transcribe_words.py](../../tools/align/transcribe_words.py)). Thư viện này chỉ chạy trên chip Apple Silicon. Runner Linux của GitHub không chạy được. Cần thay bằng thư viện chạy trên Linux (ví dụ `faster-whisper` trên CPU, chậm hơn), dùng runner macOS, hoặc dùng runner tự dựng trên Mac của bạn (self-hosted runner).
2. **Git đang chứa media.** Thư mục `.git` nặng khoảng 2,3 GB và có khoảng 339 file mp4/mp3 đang được theo dõi (ví dụ các file trong `video-parts/` của PS-01). Mỗi lần runner clone sẽ tải hết, chậm và tốn băng thông. Cần bỏ theo dõi các file này và quyết định có dọn lịch sử git không.
3. **Chưa kiểm kê phần mềm cần cài trên runner.** Công cụ render dùng ffmpeg, Python (numpy, scipy, soundfile) và các trang HTML (`page.html`, `module.html`...) có thể cần trình duyệt không đầu (headless). Cần liệt kê đầy đủ để viết bước cài đặt, và kiểm tra thời gian render trên runner yếu hơn Mac.

Điểm cộng: các skill `channel-*` đã nằm trong `.claude/skills` và được theo dõi bởi git, nên runner có sẵn khi clone.

## Việc cần chốt trước khi viết workflow

Cập nhật 2026-12-18 sau khi bạn trả lời và mình tra tài liệu. Chỉ xét runner GitHub (Linux hoặc macOS), không dùng self-hosted.

| # | Câu hỏi | Kết luận hiện tại | Trạng thái |
|---|---|---|---|
| 1 | Runner Linux hay macOS của GitHub? | Nghiêng về Linux vì rẻ hơn khoảng 10 lần ($0,006/phút so với $0,062/phút). Phải thay `mlx-whisper` bằng công cụ chạy trên Linux. Cần thử trước: tốc độ căn từ và kết quả render (font) có giống máy bạn không. Nếu không đạt thì chuyển macOS | Thử nghiệm để chốt |
| 2 | Media đã nằm trong git | Phải chạy `git rm --cached` rồi commit, thêm `.gitignore` chưa đủ vì file đã được theo dõi vẫn bị theo dõi. Lịch sử git nặng (2,3 GB) ít ảnh hưởng nếu workflow clone nông (`fetch-depth: 1`). Dọn lịch sử để sau | Đã chốt hướng |
| 3 | Chậm cũng chạy buổi tối | Đúng về việc không ảnh hưởng ai, nhưng có giới hạn: mỗi job có thời gian tối đa (mình nhớ là 6 giờ, trang giá không nêu) và phút chạy tính vào quota tiền. Chia render thành nhiều job nhỏ (theo chương) nếu cần | Đã chốt, cần đo |
| 4 | Token gói đăng ký trong GitHub Actions | Tài liệu chính thức xác nhận dùng được với gói Pro, tính vào gói chứ không tính API. Token tạo bằng `claude setup-token`, gắn với tài khoản người tạo. Có một báo cáo lỗi đăng nhập sau khi nâng Pro lên Max (chỉ một người báo cáo): nếu đổi gói thì tạo lại token | Đã kiểm, còn kiểm thời hạn token |
| 5 | Chọn tập kế tiếp thế nào? | Đọc bảng trong file planning, lấy dòng trên cùng có Status `⬜ chưa làm`. Xem mục "Chọn tập và kích hoạt" bên dưới | Đã chốt hướng |
| 6 | Kênh thông báo | Telegram (bot gửi tin từ workflow, đơn giản). Nhận lệnh từ Telegram là việc riêng, làm sau | Đã chốt hướng |
| 7 | Preflight Vbee | Gọi tạo thử đoạn text 10 ký tự (bất đồng bộ nên phải poll có timeout) | Đã chốt |
| 8 | Giới hạn lượt của `claude -p` | Có cờ `--max-turns` (tài liệu chính thức). Cờ giới hạn chi phí chưa kiểm | Đã kiểm một phần |
| 9 | Cơ chế dừng khi lỗi và khi hết quota, không thử lại vô hạn | Xem mục "Chặn thử lại" bên dưới | Đã chốt hướng |

### Chọn tập và kích hoạt (2026-12-18)

**Chọn tập tự động từ bảng planning**
- Bảng trong [phrase_01_planning.md](../../channel_planning/phrase_01_planning.md) có cột `ID` (PS-NN) và cột `Status` (`⬜ chưa làm` → `🔎 đang research` → `✍️ có kịch bản` → `🎬 đang dựng` → `✅ xong`).
- Quy tắc: đọc bảng từ trên xuống, lấy dòng đầu tiên có Status bắt đầu bằng `⬜`. Bảng đã xếp theo thứ hạng nên đó là tập có thứ hạng cao nhất chưa làm.
- Chỉ định file planning: workflow nhận tham số `planning_file`. Mặc định đọc từ một file cấu hình trong repo (ví dụ `working-space/channel_planning/auto-workflow.config.yml`) liệt kê các file planning theo thứ tự ưu tiên. Hết tập `⬜` ở `phrase_01` thì chuyển sang `phrase_02`. Thêm file mới chỉ cần sửa file cấu hình, không sửa workflow.
- Bỏ qua một tập: cần một Status riêng (ví dụ `⏸ tạm hoãn`) để workflow không chọn. Lưu ý quy tắc "dòng đầu tiên còn `⬜`" sẽ chọn PS-03 trước (nhóm B, cần mở thêm 1 nguồn độc lập), không phải nhóm A. Nếu muốn ưu tiên nhóm A thì đánh dấu hoãn PS-03 đến PS-05, hoặc chỉ định tập bằng tham số `episode_id`.
- Tránh chọn trùng: trước khi chọn, workflow kiểm tra có nhánh hoặc PR đang mở của tập nào (`ps-NN/stage-*`) không. Có thì không bắt đầu tập mới, chỉ nhắc bạn. Nhờ đó không cần ghi trạng thái thẳng vào `main` lúc bắt đầu.
- Cập nhật cột Status đi cùng PR của mỗi giai đoạn (đổi sang `🔎`/`✍️`/`🎬`/`✅` trong nhánh), merge PR thì bảng cập nhật.
- Trạng thái thất bại (số lần thử, `blocked`) không nằm trên `main`, nên lưu trong `status.json` ở R2 (hoặc đọc từ PR đang mở).

**Nhóm A và nhóm B trong bảng planning nghĩa là gì (giải thích 2026-12-18)**
- "Nguồn độc lập" là nguồn không phải trang của hãng và không chép lại từ nhau: tài liệu chính phủ, hồ sơ toà, phỏng vấn người trong cuộc, báo đương thời, nghiên cứu học thuật. Luật kênh (`rules/channel-rules.md`): claim có lợi cho hãng lấy từ trang hãng phải có ít nhất 1 nguồn độc lập hoặc gắn `theo hãng`; claim mà hai nguồn nói khác nhau thì phải mở thêm nguồn độc lập kiểm lại trước khi viết.
- Nhóm A (PS-01, 02, 06, 10): đã có nguồn mạnh dạng tài liệu nhà nước, toà án, phỏng vấn.
- Nhóm B (PS-03, 04, 05, 08): câu chuyện hay nhưng một số chi tiết quan trọng mới có một nguồn hoặc nguồn lệch nhau. Ví dụ PS-03: hợp đồng Rolex ~7tr CHF chỉ 1 nguồn; PS-04: giá mua 18.000 vs 22.000 CHF lệch; PS-05: chưa mở được memo NASA; PS-08: đội 3 hay 8 người.
- Hệ quả cho tự động hoá: nhóm B không bị cấm, nhưng bước research và review dễ mất nhiều công tìm nguồn hơn, có thể phải để ghi "còn lệch" trong kịch bản, và cần bạn phán đoán nhiều hơn. Vì vậy nên cho các tập nhóm A chạy trước khi chạy thử luồng tự động.

**Quyết định thứ tự chạy (2026-12-18)**
- Bắt đầu với nhóm A. PS-01 và PS-02 đã xong, nên lượt tự động còn lại là PS-06 và PS-10.
- Các tập còn lại (nhóm B, nhóm C, và các tập chưa xếp nhóm) đặt Status `⏸ tạm hoãn` để cron bỏ qua. Chỉ chạy khi bạn kích hoạt thủ công.
- Chạy thủ công với `episode_id` phải chạy được cả tập đang `⏸ tạm hoãn` (tham số ghi đè quy tắc chọn tự động).
- Việc cần làm: (a) thêm `⏸ tạm hoãn` vào dòng chú thích Status trong file planning; (b) đổi Status các dòng tương ứng; (c) script chọn tập bỏ qua `⏸`, nhưng `episode_id` thì không bị chặn.
- Hết tập ở `phrase_01` (sau PS-06 và PS-10, khoảng 2 tuần): chủ kênh dự định tạo `phrase_02_planning` mới. Cron chuyển sang file đó theo thứ tự trong file cấu hình, nên không bị hết tập. Điều kiện: file mới giữ cùng định dạng bảng (cột `ID` và `Status`, cùng bộ giá trị Status) để script đọc được. Nếu hết `⬜` ở mọi file trong danh sách thì workflow gửi thông báo "hết tập khả dụng" thay vì chạy sai.
- Cần chốt khi tạo phase 2: tiền tố ID (vẫn `PS-NN` hay đổi) để quy ước thư mục tập và nhánh không trùng giữa các phase.

**Kích hoạt thủ công (`workflow_dispatch`)**
- Chạy từ tab Actions trên web, từ ứng dụng GitHub trên điện thoại, hoặc bằng lệnh `gh workflow run`.
- Tham số (đều tuỳ chọn): `planning_file`, `episode_id` (ép chạy tập cụ thể, ví dụ PS-06), `stage` (1, 2, 3 hoặc sửa), `dry_run` (true/false).
- Điều kiện kỹ thuật: file workflow phải nằm trên nhánh mặc định (`main`) thì nút "Run workflow" mới hiện.
- Cron và chạy tay dùng cùng một workflow, khác nhau ở chỗ có hay không có tham số.

**Kích hoạt từ Telegram (làm sau, tuỳ chọn)**
- Workflow không nhận tin Telegram trực tiếp. Cần một cầu nối: bot Telegram gọi webhook tới một dịch vụ nhỏ (ví dụ Cloudflare Worker, cùng nhà với R2), dịch vụ này gọi API GitHub (`workflow_dispatch` hoặc `repository_dispatch`) bằng một token riêng.
- Phải chỉ cho phép đúng tài khoản Telegram của bạn (kiểm `chat id`), nếu không ai nhắn bot cũng chạy được và tốn quota của bạn.
- Gửi tin từ workflow tới Telegram (thông báo) thì đơn giản hơn nhiều, làm ngay từ đầu.
- Khuyến nghị: làm chạy tay qua GitHub trước, thêm Telegram sau khi đường ống ổn.

### Quyết định về chế độ chạy không giám sát (2026-12-18)

1. **An toàn:** chỉ cho Claude dùng các công cụ cần thiết (danh sách cho phép), chặn các thao tác nguy hiểm. Khoá R2 và Vbee không đưa vào bước gọi Claude: phần đẩy file lên kho do script thường làm. Lý do: bước research đọc nội dung web, có thể bị cài lệnh giả.
2. **Quy tắc trong repo:** server có clone repo, nên các file hướng dẫn nằm trong repo đều được dùng (`CLAUDE.md`, thư mục `.claude/`, và các skill đã nằm trong `.claude/skills`). Hiện repo chưa có `CLAUDE.md` hay `AGENTS.md`; quy tắc kênh nằm ở `working-space/rules/channel-rules.md` và được các skill tham chiếu. Ghi nhớ cục bộ trên máy (thư mục memory của Claude) thì server không có. Rà thấy phần lớn đã nằm trong repo (ví dụ Vbee chỉ async nằm ở `working-space/tools/voice/readme.md`); các ghi chú riêng PS-02 không ảnh hưởng PS-06 và PS-10.
   - Việc làm: tạo `CLAUDE.md` ngắn ở gốc repo, chứa các quy tắc chung (tiếng Việt, không viết bản tiếng Anh) và quy tắc chạy không giám sát bên dưới. Lưu ý: `AGENTS.md` không chắc được Claude Code đọc trực tiếp (cần kiểm), nên dùng `CLAUDE.md`.
3. **Không có người trả lời:** khi cần chọn về nội dung, Claude tự chọn phương án nó khuyến nghị và cứ tạo, review nội dung thoải mái. Người duyệt kịch bản bằng tay ở cuối giai đoạn 1 vẫn là chốt chặn. Chỉ chặn yêu cầu nguy hiểm (không phải chặn nội dung). Bổ sung: ghi mọi lựa chọn tự quyết vào một **nhật ký quyết định** trong báo cáo của PR, để bạn thấy Claude đã tự chọn gì khi duyệt.
4. **Không cần khoá chạy đồng thời.** Lịch cố định tối thứ 2, bạn duyệt có chủ đích nên không va nhau.
5. **Intro, outtro nhẹ (50–100 MB):** để ở `_shared/` trên R2, sẽ tìm cách đẩy lên sau.
6. **Vbee:** gói 250k mỗi tháng (đơn vị cần xác nhận là ký tự). Đo trên máy: script PS-01 khoảng 14,6k ký tự, PS-02 khoảng 10,1k ký tự. Một tập khoảng 10–15k thì 250k đủ cho khoảng 15–20 lượt đọc mỗi tháng, kể cả đọc lại khi sửa. Preflight 10 ký tự không đáng kể.

### Chặn thử lại (circuit breaker)

Gói Pro: hết quota thì dừng, không cố thử tiếp.
- Phân loại lỗi. Lỗi quota hoặc đăng nhập thì dừng cả lượt chạy ngay, không thử lại. Lỗi mạng tạm thời (tải lên R2, Vbee) thì thử lại tối đa 1–2 lần, cách nhau một khoảng.
- `status.json` ghi số lần thất bại của giai đoạn. Từ 2 lần thất bại trở lên thì ngừng, trạng thái `blocked`, gửi thông báo, chờ bạn quyết định. Cron tuần sau thấy giai đoạn đang `blocked` hoặc chưa duyệt thì không bắt đầu tập mới.
- Không bật tự động chạy lại job lỗi. Không dùng vòng lặp thử lại trong workflow.
- Mỗi lần gọi Claude có `--max-turns`, mỗi bước và mỗi job có timeout.
- Preflight có một lệnh Claude rất ngắn. Nếu quota đã hết thì nó lỗi ngay và dừng trước khi vào các bước nặng.
- Cần thử thực tế để biết thông báo lỗi khi hết quota trông thế nào, để nhận diện chính xác.

## Các giai đoạn thực hiện

### Giai đoạn 0: Chốt quyết định
- [ ] Chốt: có thêm Status `⏸ tạm hoãn` không, và tập nào đi trước (PS-03 theo thứ hạng hay nhóm A).
- [ ] Thử nghiệm để chốt mục 1: căn từ bằng công cụ chạy trên Linux và render một chương trên Linux, so với kết quả trên máy bạn.
- [ ] Kiểm thời hạn token, cờ giới hạn chi phí, thông báo lỗi khi hết quota.

### Giai đoạn 1: Chuẩn bị repo
- [x] Commit và push thay đổi bỏ theo dõi media (chủ repo đã làm, commit `b2c2e60` "clear cache history" và các commit trước). Sao lưu repo vẫn cần làm trước khi dọn lịch sử.
- [x] `git rm --cached` 824 file đang bị theo dõi nhưng trùng `.gitignore` (video-parts, voice.mp3/video.mp4 ghép, tools/voice/test, `__pycache__`), thêm `__pycache__/`, `*.pyc`, `.DS_Store`, `.env` vào `.gitignore`. Đã đưa vào staging (2026-12-18), **chưa commit**. File trên máy vẫn còn.
- [x] Tạo `CLAUDE.md` ở gốc repo (quy tắc chung và chế độ chạy không giám sát, biến `AUTO_WORKFLOW=1`). Chưa commit.
- [x] Chốt (2026-12-18): mọi media đẩy lên R2, khi cần thì tải về làm nguyên liệu. Đã bỏ theo dõi 257 file `voice-parts/*.mp3` (giữ `.txt` và `.json`). Còn theo dõi tạm: `publish/module` (intro, outtro, chờ lên R2 `_shared/`). Thư mục `working-space/films/` (demo cũ) đã xoá khỏi repo và máy (2026-12-18); bản trong lịch sử git sẽ mất khi dọn lịch sử. **Trước khi dọn lịch sử git, phải sao lưu voice của PS-01 và PS-02 (chỉ còn bản trên máy và trong lịch sử git) lên R2 hoặc nơi khác.**
- [x] `working-space/tools/voice/voices.json` chỉ phục vụ chạy ElevenLabs trên máy bạn, không cần cho server (đường ống dùng Vbee). Bỏ qua.
- [ ] Dọn lịch sử git theo hướng dẫn riêng: [git-history-cleanup.md](git-history-cleanup.md) (chủ repo tự chạy, làm trước khi bật branch protection).
- [x] Kiểm kê phần mềm và thư viện (2026-12-18): xem [environment-inventory.md](environment-inventory.md). Phát hiện render phụ thuộc dự án ngoài repo `~/lemo-opuscar` (Node, trình duyệt không đầu, venv riêng) và `mlx-whisper` chỉ chạy trên Mac.
- [x] Tạo file yêu cầu ghim phiên bản và script cài môi trường `working-space/tools/ci/setup-env.sh` (ghim commit `lemo-opuscar`). Đã chạy thử trên Mac (không đổi gì máy), **chưa thử trên Linux**. Chi tiết và việc còn lại: [environment-inventory.md](environment-inventory.md).
- [x] Quyết định phương án dự phòng cho `lemo-opuscar` (2026-12-22): repo riêng tư `ncptuan/lemo-opuscar`, nhánh `pinned`, đã đổi `lemo.pin`. Đã có secret `LEMO_TOKEN` và workflow đã truyền token. **Còn**: chạy lại `env-test`/`render-test`. Chi tiết: [../lemo-opuscar-fork.md](../lemo-opuscar-fork.md).
- [x] Adapter căn từ `whisper_backend.py` (Mac không đổi, Linux dùng `faster-whisper`) và workflow tạm `env-test.yml` (xem [environment-inventory.md](environment-inventory.md)). Đã chạy `env-test` trên Linux thành công (59 giây cài, 1 phút 47 giây cả lượt), xem kết quả trong [environment-inventory.md](environment-inventory.md). Căn từ và render thật trên Linux vẫn chưa thử.
- [ ] Viết script cài môi trường dùng chung (chạy được trên runner và trên máy bạn).
- [ ] Thay hoặc thích nghi bước căn từ nếu chọn runner Linux.
- [ ] Quy ước cấu trúc thư mục tập trong repo, `status.json` và `manifest.json`.

### Giai đoạn 2: Hạ tầng
- Liên kết: bảng điều khiển https://dash.cloudflare.com (mục R2 Object Storage), tài liệu https://developers.cloudflare.com/r2/ , giá https://developers.cloudflare.com/r2/pricing/ . Mình nhớ R2 yêu cầu đăng ký phương thức thanh toán dù chỉ dùng phần miễn phí (chưa kiểm chứng, xem lúc đăng ký).
- [x] Bucket `ai-historical-video` đã tạo (2026-12-18): lớp Standard, truy cập công khai tắt (đúng ý, file chỉ truy cập bằng khoá).
- Cách lấy khoá: vào R2 Object Storage (trang tổng quan, không phải trang của bucket), tìm mục API / Manage API Tokens, tạo token Object Read & Write giới hạn bucket này. Lưu `Access Key ID` và `Secret Access Key` (chỉ hiện một lần), và `Account ID`. Khoá để trong GitHub Secrets và trong một file `.env` cục bộ nằm **ngoài** repo; không dán vào chat hay commit.
- [x] Token R2 đã tạo (Object Read & Write, giới hạn bucket); bốn secret `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET` đã có trong GitHub Secrets (2026-12-18, xác nhận qua ảnh chụp tên secret; không xem giá trị).
- [x] Viết `working-space/tools/ci/r2.sh` (`check`, `ls`, `du`, `push`, `pull`, `backup-episode`; đọc khoá từ biến môi trường hoặc `~/.config/ai-historical-video/r2.env`, không dùng file cấu hình rclone) và mẫu `r2.env.example`. Đã kiểm cú pháp và kiểm ánh xạ đường dẫn bằng rclone giả (chưa chạy với R2 thật). Workflow tạm `.github/workflows/r2-test.yml` thử khoá trên runner (ghi, đọc lại, xoá một file trong `_canary/`).
- [x] `r2.sh check` đạt trên Mac của chủ kênh (2026-12-18, rclone 1.76, provider Cloudflare): ghi, đọc lại, xoá được. Thông báo "Config file ... not found - using defaults" của rclone là bình thường (script dùng biến môi trường, không dùng file cấu hình). Chưa thử trên runner (rclone 1.60.1 từ apt, workflow `r2-test`).
- [x] Sao lưu PS-02 lên R2 xong (2026-12-18): 163 file, 112.529.794 byte, **khớp đúng** với số file và dung lượng trên máy (đã đối chiếu, không gồm `video-parts`). Bảng điều khiển Cloudflare vẫn hiện Bucket Size 0 B vì số liệu cập nhật trễ, còn `r2.sh du` cho số đúng. **PS-01 chưa sao lưu.**
- Quyết định (2026-12-18): chủ kênh **không lưu PS-01 trên cloud**, tự giữ ở chỗ khác. PS-02 đã nằm trên R2 (nhỏ, dùng được làm dữ liệu cho thử nghiệm). Vì vậy việc tự sao lưu media PS-01 và PS-02 trước khi dọn lịch sử git là của chủ kênh.
- [x] `r2-test` chạy xanh trên runner (30 giây, rclone 1.60.1 từ apt dùng được R2). `align-test` lần 1 **lỗi** (2026-12-18): bước tải voice từ R2 chạy được (37 file, 2,5 MiB) nhưng đo thời lượng thất bại vì `ffprobe: command not found` (workflow chỉ chạy `setup-env.sh align rclone`, thiếu bước `system` cài ffmpeg; runner `ubuntu-latest` không có sẵn ffmpeg). Đã sửa thêm `system`. Cần chạy lại.
- `align-test` lần 2 **lỗi** (2026-12-18, sau 38 giây cài và 7 giây tải): `TypeError: open() got an unexpected keyword argument 'metadata_errors'` trong `faster_whisper/audio.py` (gọi PyAV). Trên Mac, `faster-whisper 1.2.1` cùng `av 18.1.1` chạy được (mình đã kiểm lại với model nhỏ), nên trên Linux pip đã chọn một phiên bản `av` khác không tương thích. Đã ghim `av==18.1.1` trong `requirements-align-linux.txt` và thêm in danh sách gói vào log. Chưa biết bản `av` thật trên runner, cần xem lần chạy 3.
- [x] **`align-test` lần 3 đạt** (2026-12-18): 97,2% từ khớp chữ, lệch thời điểm trung bình 0,003 giây (lớn nhất 0,2 giây), 3 giây chạy mỗi giây âm thanh trên 2 lõi. Chi tiết ở [environment-inventory.md](environment-inventory.md).
- [x] **`render-test` đạt** (2026-12-18): render đoạn PS-02 chương 01 trên Linux mất 264 giây (Mac 30 giây), hình khác Mac chỉ ở viền chữ, âm thanh gần như giống hệt, âm lượng -14 LUFS. **Chốt: dùng runner GitHub Linux.** Chi phí và thời gian ở [environment-inventory.md](environment-inventory.md). Chưa thử: video giới thiệu/kết, thumbnail, ghép video dài và short.
- [x] Chuẩn bị thử nghiệm căn từ trên Linux: workflow tạm `.github/workflows/align-test.yml` (tải voice PS-02 chương 02 từ R2, chạy `transcribe_words.py` bằng `faster-whisper`, đo thời gian, so với `words.json` làm trên Mac bằng `working-space/tools/ci/compare_words.py`). Chưa chạy.
- [ ] Chủ kênh: `brew install rclone`, tạo `~/.config/ai-historical-video/r2.env`, chạy `sh working-space/tools/ci/r2.sh check`, rồi `backup-episode PS-01` và `PS-02` (dry-run trước, `--go` để tải lên thật). Đồng thời chạy workflow `r2-test` trên GitHub., tạo khoá truy cập giới hạn quyền cho bucket này.
- [ ] Tạo cấu trúc thư mục theo [../weekly-automation.md](../weekly-automation.md) (mục "Chốt kho").
- [ ] Đưa vào GitHub Secrets: khoá R2, khoá Vbee, token Claude, token bot thông báo. Mình sẽ liệt kê tên chính xác khi viết workflow.
- [ ] Bật quyền cho Actions tạo PR, bật branch protection cho `main`.
- [ ] Tạo bot thông báo.
- [ ] Ghi `rclone` cấu hình dùng trong workflow, thử tay trên máy trước.

### Giai đoạn 3: Đường ống khung, chưa gọi Claude
- Quyết định (2026-12-18): chưa làm Telegram (thông báo và nhận lệnh để sau). Thông báo tạm thời dựa vào email mặc định của GitHub khi PR được mở và khi workflow lỗi.
- [x] Quyền Actions trong repo (Settings > Actions > General > Workflow permissions): đã chọn "Read and write permissions" và bật "Allow GitHub Actions to create and approve pull requests". Gợi ý siết lại: để mặc định là chỉ đọc, và mỗi workflow tự khai quyền cần (`permissions:` trong file, như các workflow thử đang làm). Các workflow giai đoạn sẽ khai `contents: write` và `pull-requests: write`. Không viết workflow nào tự duyệt PR (merge của chủ kênh mới là duyệt).
- [x] Branch protection cho `main` (2026-12-19): ruleset "Protect main" đang Active, target `main`; bật Require a pull request (approvals = 0), Restrict deletions, Block force pushes; bypass: Repository admin (Always allow). Vì chủ repo nằm trong bypass nên vẫn force push được khi dọn lịch sử git (không cần tắt ruleset). Token workflow không có bypass, nên không đẩy thẳng lên `main`. Chưa kiểm chứng ruleset có được thực thi trên repo private gói Free hay không (có thể thử bằng một push thử bằng tài khoản không bypass, hoặc xem trạng thái trong Settings). Ô "Allow GitHub Actions to create and approve pull requests" đã tick (cần Save).
- [x] Script chọn tập `working-space/tools/auto/select_episode.py` + cấu hình `working-space/channel_planning/auto-workflow.config.json` + 9 kiểm thử `tests/auto/test_select_episode.py` (đạt). Chạy thử trên bảng thật: chọn PS-06; `--episode PS-03` ép chọn được tập đang `⏸ tạm hoãn`; mã thoát 3 khi hết tập, 4 khi đang có nhánh dở dang (`--check-open`), 2 khi lỗi.
- [x] Workflow preflight: `.github/workflows/preflight.yml` + `working-space/tools/auto/preflight.sh` (công cụ, đĩa >= 6 GB, có đủ secret R2, R2 ghi/đọc/xoá, quyền ghi lên GitHub (đẩy một nhánh `preflight-canary-<run>` rồi xoá ngay), Vbee async 10 ký tự [bắt buộc ở giai đoạn 2, hoặc bật `check_vbee`], Claude một câu [bật `check_claude`], giai đoạn trước đã `done` theo `<ID>/status.json` trên R2). Đã chạy thử trên Mac: giai đoạn 1 đạt; giai đoạn 2 không đạt đúng như mong đợi khi thiếu khoá Vbee. Lần chạy đầu trên GitHub (2026-12-19) đạt hết mục R2 nhưng báo "không có quyền push": do workflow khai `contents: read` và cách kiểm hỏi API. Đã sửa: workflow khai `contents: write` + `pull-requests: write`, cách kiểm đổi thành đẩy/xoá nhánh tạm. Secret `VBEE_TOKEN`, `VBEE_APP_ID`, `CLAUDE_CODE_OAUTH_TOKEN` đã được thêm; nhánh Vbee/Claude chưa thử.
- [x] Preflight chạy trên GitHub đạt đủ mục, gồm Vbee async và Claude một câu (2026-12-19).
- [x] Chế độ `DRY_RUN`: `working-space/tools/auto/run_step.py` ghi file giả vào `episodes/scenario/<ID>/auto-dryrun/` và một dòng mẫu vào `decision-log.md`; chế độ thật thoát mã 6 (chưa nối Claude). Dữ liệu thử dùng bảng giả `tests/auto/fixtures/dryrun_planning.md` (tập `PS-99`), R2 `_dryrun/PS-99/`, nhánh `dryrun-ps-99/stage-1-script`, PR có tiền tố `[DRY-RUN]`. Móc kiểm thử `DRY_FAIL_STEP=<bước>` giả lập lỗi hết quota.
- [x] Workflow giai đoạn 1 bản chạy giả: `.github/workflows/stage-1-script.yml` + `working-space/tools/auto/stage1.sh` + `stages.json` (danh sách 10 bước) + `set_status.py` (đổi cột Status trong bảng). Đã chạy thử trọn vẹn trên Mac với remote git giả và `gh` giả (R2 thật, tiền tố `_dryrun/`, đã dọn): (1) chạy đủ 10 bước, commit, đẩy nhánh, "mở PR"; (2) lỗi giả lập hết quota ở bước `write` thì dừng ngay, status = blocked, phần dở dang được đẩy lên nhánh; (3) chạy lại khi blocked thì từ chối; (4) gỡ blocked rồi chạy tiếp thì bỏ qua 6 bước đã xong, chạy 4 bước còn lại, đủ 10 file; (5) chạy lại khi PR đang chờ duyệt thì từ chối, không ghi đè. Phát hiện và sửa khi thử: ID tập phải dạng `chữ-số` (nên dùng `PS-99`); `r2.sh exists` mới thêm để phân biệt "chưa có status" với "không hỏi được R2". **Chưa chạy trên GitHub, chưa thử `gh pr create` thật.**
- [ ] (phần còn lại của dòng cũ) tạo nhánh, đẩy lên R2, cập nhật manifest, mở PR, gửi thông báo.
- [x] Logic `status.json`: `working-space/tools/auto/status.py` (init, start, step-done, is-done, fail, review, finish, can-run, unblock) + 10 kiểm thử `tests/auto/test_status.py` (đạt). Bộ ngắt mạch: lỗi `quota`/`auth` thì blocked ngay; lỗi khác thì blocked ở lần lỗi thứ 2; `can-run` trả mã 5 khi blocked. File nằm ở `<ID>/status.json` trên R2. Việc phân loại lỗi (quota/auth/transient) từ đầu ra của `claude` chưa viết, vì chưa biết câu chữ thật của lỗi.
- [ ] Chạy dry-run bằng tập giả, xác nhận cả 3 giai đoạn nối được với nhau qua PR và merge.

### Giai đoạn 4: Giai đoạn 1 chạy thật (kịch bản)
- [ ] Chạy với một tập thật, theo dõi quota tiêu hao, so với 80% đo trên máy.
- [ ] Ghi lại thời gian chạy và các chỗ lỗi.
- [ ] Sửa các bước bị dừng hỏi (nếu có) cho chạy không tương tác.
- [ ] Gắn bước đẩy log lên R2 kể cả khi lỗi.

### Giai đoạn 5: Giai đoạn 2 (voice, plan, render)
- [ ] Gọi Vbee (bất đồng bộ, poll chờ kết quả, xử lý timeout).
- [ ] Căn từ, plan video, review plan, render.
- [ ] Đo thời gian render trên runner. Nếu quá chậm thì cân nhắc runner khác.

### Giai đoạn 6: Giai đoạn 3 và vòng sửa
- [ ] Ghép video dài, ghép short, publish pack, thumbnail.
- [ ] Workflow sửa theo `owner-review.md`: mẫu file cố định (verdict, góp ý theo chương), không `force-push`, chạy lại kiểm tra sau khi sửa.
- [ ] Workflow kiểm tra khi bạn tự sửa tay và push.

### Giai đoạn 7: Vận hành
- [ ] Bật cron hàng tuần.
- [ ] Quy tắc dọn file trung gian sau khi đăng (chỉ giữ video dài, short, thumbnail).
- [ ] Theo dõi quota theo tuần và chi phí R2 trong vài tuần đầu, điều chỉnh.

## Thứ tự và rủi ro

- Đi tuần tự: 0 → 1 → 2 → 3 → 4 → 5 → 6 → 7. Giai đoạn 3 xong thì đường ống đã kiểm chứng mà chưa tốn token.
- Rủi ro lớn nhất: bước căn từ và render trên runner (giai đoạn 5), và kích thước repo (giai đoạn 1). Nên chốt cả hai từ sớm.
- Nếu chọn self-hosted runner trên Mac, nhiều việc ở giai đoạn 1 và 5 sẽ nhẹ đi, nhưng phải giữ Mac bật vào đêm thứ 2 và lúc bạn duyệt.


## Cấu hình agent trên server (model, mức suy nghĩ)

Model và mức suy nghĩ (effort) của agent do **`working-space/channel_planning/auto-workflow.config.json`**, mục `claude.model` và `claude.effort`, quyết định. Tài liệu và workflow không ghi tên model cụ thể; xem file config để biết đang dùng model nào. Khi nâng cấp model, chỉ sửa file config. Server không có "agent cấu hình sẵn" riêng: mỗi bước chạy là một lệnh `claude -p` (Claude Code dạng dòng lệnh), và model/effort đặt bằng cờ của lệnh đó.

- `--model` lấy từ `claude.model` trong config, dùng tên đầy đủ (không dùng bí danh như `sonnet`, vì bí danh trỏ tới "bản mới nhất" và có thể đổi dưới chân mình).
- `--effort medium` (cờ có trong `claude --help` bản 2.1.126; mức: low, medium, high, xhigh, max).
- Giới hạn: `--max-turns N` (preflight đã dùng được), `--max-budget-usd` (có trong help; chưa kiểm chứng có áp dụng khi đăng nhập bằng gói Pro).
- Quyền công cụ: `--allowedTools` / `--disallowedTools` (chỉ cho phép đọc, ghi file, tìm web, git trong nhánh; chặn lệnh phá huỷ).
- Một nơi duy nhất: `working-space/channel_planning/auto-workflow.config.json`, mục `claude.model` và `claude.effort`. Preflight đã đọc từ đó. Đổi model là sửa một dòng, không sửa workflow.
- Luật cho agent: `CLAUDE.md` (mục `AUTO_WORKFLOW=1`) và các skill `channel-*` trong repo, đọc tự động vì workflow checkout repo.
- Chưa kiểm chứng: preflight lần sau (có model/effort) sẽ cho biết tên model và cờ effort có được chấp nhận trên runner không.

### Giai đoạn 4 (đang làm): nối Claude thật cho giai đoạn 1

- [x] Preflight với `check_claude` đạt trên GitHub (2026-12-19), dòng in ra: model `claude-sonnet-5-5`, effort `medium`. Vậy tên model và cờ `--effort` được runner chấp nhận.
- [x] Chạy giả giai đoạn 1 trên GitHub đạt: bot tạo được PR `[DRY-RUN] PS-99` (chủ kênh xác nhận bằng ảnh).
- [x] `run_step.py` chế độ thật (chưa chạy): `claude -p` với `--model`, `--effort`, `--max-turns` (mặc định 60, đặt riêng từng bước bằng `max_turns` trong `stages.json`), `--permission-mode acceptEdits`, `--allowedTools` / `--disallowedTools` (danh sách trong `stages.json`, mục `_claude`), `--output-format json` để lấy số lượt và chi phí. Khoá R2, Vbee, GitHub **bị gỡ khỏi môi trường của Claude** (chỉ còn `CLAUDE_CODE_OAUTH_TOKEN`). Phân loại lỗi (quota / auth / transient / other) bằng mẫu chữ trong đầu ra; mẫu này đoán, **chưa gặp lỗi thật nên chưa kiểm chứng**. In dòng `RESULT kind=... turns=... cost_usd=... secs=...` để workflow ghi vào summary.
- [x] `stage1.sh`: đọc loại lỗi từ dòng `RESULT` của riêng bước đó (trước đây quét cả log, dễ nhầm khi nội dung nghiên cứu có chữ "authentication"). Thêm `STOP_AFTER` / ô `stop_after` ở workflow: dừng sau một bước, mở PR "một phần", trạng thái giữ nguyên để chạy tiếp được. Đã thử ở chạy giả: dừng sau `outline`, rồi chạy tiếp 5 bước còn lại, cột Status chỉ đổi khi đủ bước.

## Cập nhật 2026-12-20: owner-review đầu tiên của PS-06
- Bản gốc của chủ kênh (`auto-reports/owner-review.md`) sai 3 điểm: (1) sai đường dẫn, phải là `scenario/PS-06/owner-review.md`; (2) tiêu đề dùng `#` thay vì `##`, nên bị coi là không có mục nào; (3) mục "research", "write" chứa chữ "[Ko có câu hỏi]" bị tính là có chỉ dẫn, kéo cả chuỗi chạy lại từ research (nên xoá hoặc để trống mục không có ý kiến); tiêu đề "đánh giá kịch bản..." không phải tên bước nên bị từ chối.
- Ý kiến được xếp theo bước CẦN LÀM LẠI chứ không theo báo cáo nơi câu hỏi xuất hiện: việc tìm thông tin -> research; ảnh -> evidence; c23 -> outline; sửa câu chữ + quyết định honesty-check -> write; phần còn lại giữ ở viewer-review, apply-review, chung. Bản sắp xếp lại: `scenario/PS-06/owner-review.md`.
- Vì ý kiến gồm cả việc tìm thêm nguồn nên bắt đầu từ `research`, toàn bộ 10 bước chạy lại (cascade).
- [x] **Chạy thật một bước** `research` trên PS-06 (chủ kênh chạy 2026-12-19). Kết quả: PR #2 `(một phần: tới bước research) PS-06` từ nhánh `ps-06/stage-1-script`, 3 file: `deep-research/PS-06.md` (+121 dòng), `decision-log.md` (4 quyết định, đúng định dạng vấn đề/phương án/đã chọn/lý do), cột Status/Link của PS-06 trong bảng. Claude làm đúng luật kênh khi không giám sát: không mở được toàn văn quyết định COMCO thì dùng nguồn thứ cấp và ghi rõ "chưa mở gốc"; ngày quyết định lệch (16 hay 18.12.2019) thì ghi `tranh cãi`; thông cáo của Swatch tính là nguồn hãng. Còn thiếu số liệu: số lượt, chi phí, thời gian (xem dòng `RESULT` trong Summary của lần chạy). Chủ kênh cần đọc `PS-06.md` để chấm chất lượng. ĐỪNG merge PR một phần; chạy tiếp bằng `stop_after` bước sau trên cùng nhánh.
- [ ] (đã làm một phần) chạy thật một bước `research` trên PS-06 (`dry_run` tắt, `stop_after=research`). Tốn token gói Pro. Cần ghi lại: số lượt, chi phí, thời gian, file sinh ra nằm ở đâu (research skill ghi `working-space/channel_planning/deep-research/<ID>.md`), có hỏi giữa chừng không.
- [x] Bước `evidence`: ảnh bằng chứng (png/jpg) **đang được theo dõi trong git** (PS-02: 108 file, 13 MB, ở `working-space/episodes/evidences/<ID>/`), không bị `.gitignore` chặn. Quyết định: cứ commit ảnh vào PR (chủ kênh còn xem được ảnh ngay trong PR), không cần R2 cho evidence. `stage1.sh` đã thêm đường dẫn này vào `git add`. Xem lại nếu repo phình to.
- [x] Quét 9 skill còn lại: không skill nào có câu bảo hỏi chủ kênh hay chờ trả lời (quét bằng từ khoá, không đọc kỹ từng dòng). Kiểm chứng thật vẫn là chạy từng bước.

### Kết quả `research` thật trên PS-06 và chẩn đoán "không mở được tài liệu" (2026-12-19)

- Số liệu bước `research` (Sonnet 5.5, medium): **36 lượt, 198 giây, `cost_usd` 0,66** (đó là giá quy đổi theo API, không phải tiền bạn trả khi dùng gói Pro). Hứa hẹn: cả giai đoạn 1 nằm trong tầm một cửa sổ 5 giờ, nhưng cần đo thêm các bước sau.
- Chủ kênh để ý: một số tài liệu không mở được, và file chỉ 121 dòng (PS-01/PS-02 khoảng 200–250).
- **Không phải máy chủ bị chặn kết nối.** Trong file, Claude mở được swissinfo, Reuters/Yahoo, `newsd.admin.ch`. Các PDF quyết định COMCO ở `weko.admin.ch` trả 404. Đối chứng từ Mac: cùng URL cũng 404 (14 byte). Nguyên nhân: Claude lấy địa chỉ kiểu cũ (`/dam/weko/fr/dokumente/2021/...`) từ kết quả tìm kiếm, địa chỉ này đã chết.
- **Tài liệu có công khai.** Trang `https://www.weko.admin.ch/en/decisions-2` liệt kê đúng 3 quyết định (21.10.2013, 16.12.2019, 13.7.2020) với địa chỉ mới dạng `/dam/en/sd-web/<mã>/...pdf`; tải từ Mac được 200 (PDF 1–2 MB). Tức là kết luận "chưa mở được toàn văn quyết định COMCO" trong PS-06.md là **do cách tìm, không do tài liệu mật**.
- Hai giới hạn thật khác: `admin.ch/de/nsb?id=...` trả 403 (chặn tự động, cả từ Mac); `swatchgroup.com` không kết nối được bằng curl từ Mac. PDF `newsd.admin.ch/.../62163.pdf` Claude báo "nén, không đọc ra chữ": công cụ đọc web của Claude không đọc được loại PDF này.
- Cách sửa dự kiến (chưa làm, chờ chủ kênh đồng ý vì đụng skill): (1) thêm vào chỉ dẫn: khi một đường dẫn PDF của cơ quan nhà nước trả 404, mở trang chỉ mục của chính cơ quan đó để tìm đường dẫn hiện hành, không dùng đường dẫn từ kết quả tìm kiếm; (2) cài `poppler-utils` và cho phép `pdftotext` để đọc PDF.
- Workflow thử `net-test.yml` (không tốn token): tải cùng danh sách địa chỉ từ runner và đếm chữ `pdftotext` rút ra được, để so runner với máy chủ kênh. Kết quả chờ chạy.

**Đã sửa theo chẩn đoán trên (2026-12-19, chủ kênh yêu cầu thêm hết):**
- Skill `channel-slate-research`: thêm mục "Opening sources" (tải PDF bằng `fetch_source.py`; gặp 404 ở tài liệu nhà nước thì mở trang chỉ mục của chính cơ quan đó lấy đường dẫn hiện hành; 403 là chặn thật thì tìm bản thứ hai). Skill `channel-script-planning`: một dòng trỏ tới mục đó. Đây là thay đổi ảnh hưởng cả khi chạy trên máy chủ kênh.
- Lời nhắc của server (`run_step.py`): cùng hướng dẫn, và bắt chạy script kiểm tra cuối bước, không chạy được thì ghi rõ.
- Công cụ: các skill gọi `uv run` cho mọi script kiểm tra và tải nguồn, nhưng runner chưa có `uv`, và `Bash(uv run *)` chưa được cho phép. Đã thêm `astral-sh/setup-uv@v5` vào workflow, `poppler-utils` (pdftotext) vào `setup-env.sh`, và cho phép `uv run`, `pdftotext`, `pdfinfo`, `file`, `cp`, `find`, `sort`, `grep`; thêm `--add-dir /tmp` để Claude lưu file tải về ngoài dự án.
- Kiểm tra trên Mac: `fetch_source.py` tải quyết định COMCO 16.12.2019 (200, 281 KB) và rút ra 153.878 chữ; `check_research.py` chạy trên PS-06.md do server sinh ra: "ok: 25 claims". Chưa biết server đã chạy script kiểm tra đó hay chưa (log không ghi).
- Chưa kiểm chứng: `uv` + `pdftotext` hoạt động trên runner thật. Việc thử: chạy lại `research` cho PS-06 (nhánh cũ có file research; skill sẽ bổ sung thay vì viết lại) và so với bản 121 dòng.

**Kết quả `net-test` trên runner (2026-12-19):** runner tải được 200 trang danh sách quyết định của COMCO, cả 3 PDF quyết định (2013, 2019, 2020), 2 PDF `newsd.admin.ch`, swissinfo, Yahoo/Reuters. Hai nguồn lỗi, **giống hệt máy chủ kênh**: `admin.ch/de/nsb?id=79857` trả 403 (chặn tự động của trang) và `swatchgroup.com` không kết nối (000). Kết luận: runner GitHub không bị chặn thêm so với máy thường; không có hạn chế riêng của server.

**Chạy thật lần 2 trên PS-06 (2026-12-19) dừng với "không có thay đổi nào để commit":** đúng như dự đoán, bước `research` đã đánh dấu xong nên bị bỏ qua, không còn gì để commit. Đã sửa: (1) thêm ô `redo_step` (biến `REDO_STEPS`, tên bước hoặc nhiều bước cách nhau dấu phẩy; đánh dấu chưa xong rồi chạy lại trên nhánh hiện có, tên sai thì từ chối và liệt kê các bước hợp lệ); (2) khi chạy một phần mà không có gì mới thì kết thúc nhẹ nhàng (mã 0) kèm lời nhắc dùng `redo_step`, không báo lỗi đỏ. Phát hiện khi thử: `git add` bỏ cả lệnh nếu một đường dẫn không tồn tại (do thư mục `evidences/<ID>` chưa có), làm mất commit; đã sửa bằng `add_paths` chỉ thêm đường dẫn có thật. Kiểm thử chạy giả: dừng sau research, chạy lại không redo (nhẹ nhàng), redo research (chạy lại, thêm commit), redo tên sai (từ chối), đủ 10 bước có thư mục evidences (đạt).

**Chạy lại `research` PS-06 với `redo_step` (2026-12-19): chạy được nhưng file gần như không đổi (121 -> 122 dòng).** Log lần 2: 18 lượt, 57 giây, `cost_usd` 0,30. Chẩn đoán:
1. **Skill dặn "file đã có thì giữ claim, chỉ thêm phần mới hỗ trợ"** (đúng ý của skill khi chạy thường). Claude làm đúng như vậy: chỉ mở lại 3 bài báo, đổi 7 trích dẫn tóm tắt sang nguyên văn, KHÔNG mở 3 quyết định COMCO. `redo_step` hiện chỉ "chạy lại" chứ chưa bảo "làm lại vì thiếu gì".
2. **`uv run` bị yêu cầu duyệt tay** (Claude tự báo: "uv run đòi duyệt tay mà chế độ không giám sát không có ai duyệt"), dù `Bash(uv run *)` đã nằm trong danh sách cho phép và đã push. Nên nó chạy `check_research.py` bằng `python3 -I` (đạt, 25 claim) và không dùng `fetch_source.py` (vì script đó được gọi qua `uv run`). Nguyên nhân chính xác chưa rõ (chưa kiểm chứng): có thể mẫu quyền không khớp dạng lệnh Claude gõ, hoặc `uv` cần quyền khác. Đã thêm `Bash(uv *)` và `Bash(python3 -I *)`, đổi lời nhắc sang gọi script bằng `python3` (script là Python thuần, runner có 3.12), và ghi `permission_denials` từ kết quả JSON của claude vào Summary để lần sau thấy đúng lệnh nào bị từ chối.
3. **Nhật ký quyết định chỉ nối thêm, không sửa dòng cũ**: dòng "không mở được toàn văn COMCO" ở lại. Đã thêm vào lời nhắc làm lại: dòng cũ nào không còn đúng thì thêm dòng ghi rõ nó đã được thay thế.
- Lời nhắc làm lại (biến `REDO=1` do `stage1.sh` đặt cho các bước trong `redo_step`): đọc kết quả lần trước, lấy các mục "chưa mở/chưa kiểm/tóm tắt", thử mở TỪNG mục; chỉ đổi trích dẫn mà không mở tài liệu còn thiếu thì chưa đạt.

**Chạy lại `research` lần 3 (2026-12-19): 19 lượt, 40 giây, `cost_usd` 0,15; vẫn không mở 3 quyết định COMCO.** Báo cáo của Claude: mở lại swissinfo 24.12.2011 để thay trích dẫn tóm tắt (c01, c06, c07, c25), sửa c01 ("about 80 per cent of Swiss watch brands"); vẫn viết "PDF weko.admin.ch trả 404, thông cáo 15.7.2020 là PDF nén"; `check_research.py` không chạy được vì "môi trường chặn `uv run`, hai lần thử đều bị từ chối".
- Mọi thay đổi (lời nhắc làm lại, python3, ghi từ chối quyền) đã ở trên `main`; không phải lỗi thiếu push. Lời nhắc bảo dùng `python3`, nhưng Claude vẫn gọi `uv run` theo chỉ dẫn của skill. Dòng "Bị từ chối quyền" không xuất hiện, nên chưa rõ đó là từ chối quyền hay lỗi chạy lệnh.
- **Phép thử trên máy chủ kênh (2026-12-19)** với đúng bộ cờ của server (`--permission-mode acceptEdits`, cùng `--allowedTools`/`--disallowedTools`, `--add-dir /tmp`): `uv --version` và `uv run .../check_research.py --help` chạy được, `permission_denials` rỗng. Vậy ở môi trường của bạn `uv run` KHÔNG bị chặn bởi bộ cờ này; sự khác biệt nằm ở runner. Giả thuyết (chưa kiểm chứng): `uv` ghi cache vào `~/.cache/uv`, ngoài thư mục dự án và ngoài `/tmp`, nên bị hỏi quyền khi không giám sát. Đã đặt `UV_CACHE_DIR=/tmp/uv-cache` cho Claude.
- **Ghi lại toàn bộ quá trình** (để khỏi đoán): `run_step.py` chuyển sang `--output-format stream-json --verbose`, lưu từng lệnh và kết quả vào `PS-06/logs/transcript-<bước>-<run>.jsonl` trên R2, và in "Lệnh của Claude bị lỗi" (tối đa 8 lệnh, kèm đầu ra lỗi) trong Summary. Định dạng sự kiện đã kiểm trên máy bằng một lần gọi nhỏ (khoảng 0,16 đô quy đổi); kiểm thử tích hợp với dữ liệu giả (đạt).
- Nếu transcript cho thấy Claude không hề thử mở các quyết định COMCO, chuyển sang kế hoạch B: script tự tải sẵn các nguồn đã biết rồi đưa đường dẫn file cho Claude.

**Chạy lại `research` lần 4 (2026-12-19): 10 lượt, 20 giây, `cost_usd` 0,12, Claude DỪNG ngay vì `uv run check_research.py` "đòi duyệt tay"** và nói rõ "tôi không tìm đường vòng để chạy script qua lệnh khác": không sửa gì, không mở tài liệu nào. Tức là một lệnh kiểm tra chặn cả bước.
- Phép thử trên Mac với đúng bộ cờ server: `uv run` chạy được ở cả hai đường dẫn `.claude/skills/...` và `.agents/skills/...` (không từ chối). Vậy không phải chuyện đường dẫn; nguyên nhân trên runner vẫn chưa xác định (nghi: bản `claude` trên runner khác bản trên Mac, hoặc môi trường runner). Transcript lần chạy này chưa có trong tay.
- Cách gỡ nút thắt, không phụ thuộc nguyên nhân: **hệ thống chạy script kiểm tra sau bước** (mục `check` trong `stages.json`, hiện có cho `research`; chạy bằng `python3`, không cần `uv`), và lời nhắc bảo Claude KHÔNG chạy nó, đừng dừng việc vì nó. Kiểm tra không đạt thì bước bị tính một lần lỗi (hai lần thì blocked) và phần dở dang được đẩy lên nhánh. Các bước khác (evidence, outline-review...) chưa khai `check`; thêm sau khi tới lượt.

**Nguyên nhân gốc của chuỗi chạy lại `research` không đổi (2026-12-19, tìm ra sau lần chạy thứ 5):** khi chạy tiếp, `stage1.sh` chuyển sang nhánh `ps-06/stage-1-script`, nhánh này tạo từ một bản `main` CŨ (`ae08bf5`, khi `main` đã tới `a513bcb`). Sau khi chuyển nhánh, công cụ (`run_step.py`, `stages.json`) và skill được đọc từ bản cũ trên nhánh. Đối chiếu trên GitHub: nhánh stage không có lời nhắc làm lại, không có `stream-json`/transcript, không có mục "Opening sources" trong skill, không có `check`; `main` có đủ. Vì vậy **mọi sửa đổi từ lần chạy lại thứ nhất đến giờ chưa hề có hiệu lực**: Claude chạy bằng skill cũ (nên cứ gọi `uv run`), và transcript không được ghi. Mọi kết luận trước đó về "Claude không chịu mở quyết định COMCO" và về `uv run` bị chặn **chưa đáng tin**, cần đo lại.
- Cách sửa (`overlay_tools` trong `stage1.sh`): ghi nhớ commit main đang chạy (`MAIN_SHA`); sau khi chuyển sang nhánh stage, phủ lại `.agents`, `.claude`, `CLAUDE.md`, `working-space/tools`, `working-space/rules`, `working-space/docs/channel-spec.md` từ `MAIN_SHA`, rồi bỏ chúng khỏi index để không commit. Nội dung (nghiên cứu, kịch bản) vẫn lấy từ nhánh. Kiểm thử chạy giả: tạo nhánh từ main v1, cho main tiến lên v2 (thêm file, sửa skill), chạy tiếp: công cụ và skill trên đĩa là v2, commit của nhánh chỉ chứa nội dung. Quy tắc này áp dụng cho cả giai đoạn 2, 3 sau này: **công cụ luôn lấy từ main, nội dung từ nhánh**.
- Chủ kênh không đồng ý cách tải sẵn nguồn bằng script (làm mất ý nghĩa tự động hoá): đã bỏ kế hoạch B đó. Hướng còn lại là để Claude tự tìm nguồn nhờ chỉ dẫn trong skill/lời nhắc; nếu sau khi sửa lỗi nhánh cũ mà vẫn không mở được thì xem transcript rồi quyết.

**Chạy lại `research` PS-06 sau khi sửa lỗi nhánh cũ (2026-12-19, run 50468739299): KẾT QUẢ TỐT, nhưng bước báo lỗi do một lỗi của mình.**
- Lần đầu tiên Claude chạy với đủ chỉ dẫn mới (đã đọc được transcript 1,4 MB trên R2). Nó tự lấy đường dẫn hiện hành từ trang chỉ mục "Entscheide" của weko.admin.ch, tải cả 3 quyết định gốc COMCO bằng `fetch_source.py`, giải được 2 tranh cãi cũ (ngày biện pháp tạm thời là 16.12.2019; Sellita/ETA đo hai đại lượng khác nhau, số COMCO đã che thành khoảng). File: 122 -> 146 dòng, 25 -> 34 claim; `check_research.py` đạt ("ok: 34 claims"). Thông cáo Swatch (swatchgroup.com) vẫn timeout nên các claim phụ thuộc bị hạ nhãn: đúng luật kênh.
- Chi phí: 90 lượt, 623 giây, `cost_usd` 1,48 (quy đổi API). So với lần đầu (36 lượt, 0,66) cao hơn gấp đôi vì làm việc thật sự; còn phải nhân với số bước khi tính hạn mức gói Pro.
- 7 lệnh "bị từ chối quyền": là cơ chế an toàn sẵn có của Claude Code đối với lệnh shell có biến/vòng lặp ("không kiểm tra được biến trước khi chạy"), không do danh sách cho phép của mình; Claude tự đổi sang lệnh đơn giản hơn. Không sửa. Đã bổ sung cho phép `cd`, `awk`, `tr`, `echo`, `wc` (lệnh đơn giản bị chặn vì đi kèm `cd`).
- Lỗi của mình: `tool_errors()` giả định mọi sự kiện có `message` là dict, nhưng sự kiện `system` có `message` là chuỗi -> sập sau khi Claude đã xong. Đã sửa, và bọc try/except để phần chẩn đoán không bao giờ làm hỏng một bước đã xong. Thử trên transcript thật: đọc được 13 lệnh lỗi.
- Hệ quả: bước bị tính 1 lần lỗi (retry-allowed), nhưng kết quả đã được đẩy lên nhánh (commit "dở dang" 8cc7519). Thêm ô `mark_done` (biến `MARK_DONE`): đánh dấu bước đã xong mà KHÔNG chạy lại, vẫn chạy lệnh kiểm tra của bước, xoá bộ đếm lỗi. Dùng khi kết quả đã nằm trên nhánh. Thử chạy giả: lỗi giả lập -> mark_done -> chạy tiếp; tên sai -> từ chối.
- Việc còn lại về bảo mật (chưa làm): `actions/checkout` mặc định lưu token GitHub vào `.git/config`, Claude có công cụ đọc file nên về lý thuyết đọc được. Nên đặt `persist-credentials: false` và đưa token vào lệnh `git push` riêng trong `stage1.sh`.



## Cập nhật 2026-12-19: PS-06 research-review chạy thật

- Kết quả: `RESULT kind=ok turns=37 cost_usd=0.72 secs=144`. `check_research.py` ok, 36 claim (thêm c35, c36). Commit `6c4f748` trên nhánh `ps-06/stage-1-script`, tạo `deep-research/PS-06/factcheck-review.md`.
- Không phải lỗi. Mục "Lệnh của Claude bị lỗi" chỉ là các lệnh ghép (`cd; mkdir; python3`, biến `$F`, heredoc) bị bộ kiểm an toàn của Claude Code chặn. Claude tự đổi sang lệnh đơn giản hơn và hoàn thành.
- Chưa mở được: thông cáo Swatch 18.12.2019 (timeout), admin.ch 2013 (403), thông cáo COMCO 15.7.2020, phần lập luận đầy đủ quyết định 2013. Việc chủ kênh quyết: có nói assortiments sau 2020 hay không (khuyến nghị chỉ nêu cam kết đến 2018 và việc đóng thẩm tra 2022).
- Chi phí đo được (tương đương API, không phải hoá đơn Pro): research 90 lượt / 623 s / $1.48; research-review 37 lượt / 144 s / $0.72.
- Lần dán nhầm một kịch bản podcast tiếng Anh vào chat: không liên quan, bỏ qua.

## Cập nhật 2026-12-19: PS-06 evidence chỉ có 5 ảnh (PS-02 có 43 file, PS-01 có 67)

- `RESULT kind=ok turns=51 cost_usd=0.62 secs=164`. Thu được e01–e02 (cắt chữ từ PDF COMCO), e03–e05 (ảnh Wikimedia). Commit `75ab522`.
- Nguyên nhân (chẩn đoán):
  1. **Không có công cụ chụp trang web trên runner.** PS-02 có 22 file `chữ` chụp màn hình từ trang web (Richemont, armbanduhren-online, A. Lange). Trên runner Claude chỉ cắt được PDF, nên mọi claim dựa vào báo chí hoặc trang hãng (c03–c08, c13–c17, c19, c22, c24, c25, c33–c36) đều "chưa có hình".
  2. **Skill không đặt mức phủ tối thiểu.** Claude tự dừng sau 51 lượt, không thử lại swatchgroup.com, "không thu ảnh báo chí", và chưa cắt bảng thị phần c28–c29 dù đã có sẵn PDF.
  3. **Lệnh bị chặn:** Claude tự viết `/tmp/tools/render.sh`, `search.py`, rồi chạy bằng `bash` nên bị từ chối. Mất vài lượt.
- Đề xuất: (a) thêm công cụ chụp trang web bằng Chromium headless của Playwright (đã có trong `setup-env.sh lemo`), (b) thêm vào skill yêu cầu mức phủ: mọi claim có nguồn mở được thì thử lấy hình/trích dẫn trước khi ghi "thiếu", (c) cho phép `pdftoppm`, `bash /tmp/*`.
### Đã làm (A, B, C)
- **A.** `working-space/tools/evidence/web_shot.py` (chạy bằng `uv run`, dùng Chrome có sẵn qua Playwright, không tải trình duyệt). `--find "câu"` cắt câu cùng đoạn văn chứa nó; thoát 0 chụp được, 1 trang không mở, 3 không thấy câu. Đã thử trên Mac (Wikipedia). Preflight thêm bước 7b chụp thử example.com khi chạy thật giai đoạn 1.
- **B.** Skill `channel-slate-evidence` có mục "Coverage": đi từng claim; nguồn chính thức thì cắt từng bảng/câu, trang web mở được thì chụp bằng web_shot, người/địa điểm tìm ảnh Commons, nguồn timeout thử lại một lần bằng đường khác trước khi ghi "thiếu".
- **C.** `stages.json` cho phép thêm `pdftoppm`, `pdftocairo`, `bash /tmp/*`, `rm`, `sed`, `mv` (`rm -rf` vẫn cấm).
- Chạy lại: `redo_step=evidence`, `stop_after=evidence`.
- Lỗi preflight 7b lần đầu: trang example.com không còn chữ "Example Domain" trong thân trang (chỉ ở thẻ title), nên `--find` trả mã 3. Đã đổi sang câu "This domain is for use in documentation"; preflight giờ in 15 dòng lỗi cuối; `web_shot.py` tự cài Chromium của Playwright nếu không có Chrome.

## Cập nhật 2026-12-19: evidence làm lại vẫn 5 ảnh
- Lần làm lại: 29 lượt, 238 s, $0.28. Claude chỉ mở lại các nguồn "chưa mở" (lời nhắc REDO tập trung vào đó), không dùng `web_shot.py`, bỏ bài swissinfo/Reuters vì "có bản quyền", dừng sớm. Mức Medium cộng với skill chỉ nêu nguyên tắc nên nó chọn việc ít nhất.
- Sửa: bước có thể mang khoá `extra` trong `stages.json` (lời nhắc riêng, luôn gắn vào prompt, kể cả khi làm lại). Bước `evidence` có quy trình 6 bước bắt buộc (mọi claim phải có hàng evidence hoặc ghi "đã thử gì"; cắt từng câu của nguồn chính thức; chụp trang web bằng `web_shot.py`; tìm ảnh Commons ít nhất 2 từ khoá; mục `## Phủ claim`), và `max_turns` 120 (mặc định 60).
- Chặn nhập sai: `stop_after` sai tên trước đây không dừng và chạy hết các bước (tốn quota); giờ báo lỗi ngay. `redo_step`, `mark_done`, `episode_id` đã được kiểm tra từ trước.

## Cập nhật 2026-12-19: chủ kênh trả lời "quyết định của chủ kênh" thế nào
- Server chạy không giám sát nên không hỏi giữa chừng: Claude chọn khuyến nghị, ghi `decision-log.md` và liệt kê ở cuối báo cáo mục "Quyết định của chủ kênh".
- Cách trả lời: (1) đồng ý = không làm gì; (2) muốn đổi = chạy lại bước với ô mới `owner_note` (chỉ dẫn tự do, ưu tiên hơn khuyến nghị của Claude, được ghi vào decision-log) cùng `redo_step`; (3) sửa tay file trên nhánh (outline.md, script...) rồi chạy tiếp, các bước sau đọc bản đã sửa.
- Thêm input `owner_note` (workflow) -> biến `OWNER_NOTE` -> `build_prompt` (cắt 2000 ký tự; truyền qua biến môi trường, không nội suy vào lệnh shell).
- PS-06 outline: 13 lượt, $0.50; outline-review: 20 lượt, $0.42. Outline bỏ qua việc tìm ảnh đồng hồ và nguồn thứ hai cho c14/c15/c23.

## Cập nhật 2026-12-20: chạy một lượt cả giai đoạn thì "review nhỏ từng bước" nằm ở đâu
- Bỏ qua không gây lỗi. Mỗi bước vẫn chạy, Claude tự chọn khuyến nghị; hậu quả là sai lệch lặng lẽ (ví dụ thiếu ảnh đồng hồ đi thẳng vào kịch bản), không phải lỗi.
- Các lớp đỡ: (1) 6 bước review tự động trong chuỗi (research-review, evidence-review, outline-review, viewer-review, honesty-check, apply-review); (2) script kiểm của hệ thống sau mỗi bước (khi có `check`); (3) danh sách "phải bỏ / nói rõ" của outline đi vào bước write; (4) PR cuối là cổng duyệt của chủ kênh.
- Lỗ hổng: báo cáo từng bước (mục "Quyết định của chủ kênh", nguồn chưa mở) chỉ nằm trong Summary. Đã sửa: stage1.sh lưu mỗi báo cáo vào `working-space/episodes/scenario/<ID>/auto-reports/<bước>.md` (commit vào nhánh), PR body trỏ tới thư mục đó.
- Muốn chủ động dừng giữa chừng ở mốc quan trọng: dùng `stop_after` (ví dụ `outline-review`) rồi chạy tiếp.

## Cập nhật 2026-12-20: phản hồi bằng file `owner-review.md`
- Chủ kênh chép mẫu `working-space/docs/templates/owner-review.md` thành `working-space/episodes/scenario/<ID>/owner-review.md` TRÊN NHÁNH của tập (sửa trên web GitHub), viết ý kiến dưới tiêu đề `## <tên bước>` (research, evidence, outline, write... và `## chung`), rồi chạy stage-1-script với `episode_id=<ID>`, không điền ô khác.
- Hệ thống (`owner_review.py`, `stage1.sh`): tự phát hiện file; làm lại bước SỚM NHẤT được nêu và MỌI bước sau nó (dây chuyền, để khớp nhau); mỗi bước nhận đúng chỉ dẫn của nó (+ mục chung); bước chỉ chạy theo dây chuyền nhận câu "cập nhật cho khớp phần đã đổi". Tên mục lạ thì báo lỗi, không bỏ sót im lặng. Mục trống/chú thích bị bỏ qua.
- Cho phép chạy lại khi trạng thái `awaiting_review` (PR chưa merge) nếu nhánh có file; sau khi áp dụng xong cả chuỗi, file được cất vào `owner-reviews/review-<run>.md`. Có dấu `applied-review-<hash>` trên R2 để chạy lại sau lỗi giữa chừng không đánh dấu lại các bước đã xong. Nếu dùng `stop_after` thì file giữ nguyên.
- Đã kiểm: 4 test mới (`tests/auto/test_owner_review.py`) và chạy dry-run trọn vòng trên bản sao có remote giả: PR ở `awaiting_review`, thêm file review, chạy lại -> làm lại từ `outline` đến `apply-review`, file được cất. Chưa thử với Claude thật.

- 2026-12-20: chạy full giai đoạn 1: bước `write` max_turns 120; khi PR đã có (PR một phần), stage1.sh cập nhật tiêu đề và mô tả (gh pr edit). Các bước write, viewer-review, honesty-check, apply-review CHƯA từng chạy với Claude thật.
- 2026-12-20: mô tả các ô redo_step, mark_done, stop_after trong workflow liệt kê đủ 10 bước theo thứ tự. Nguồn gốc danh sách: working-space/tools/auto/stages.json.

## Cập nhật 2026-12-20: bổ sung auto-reports cho 6 bước đầu của PS-06
- Tính năng lưu `auto-reports/` ra đời sau khi 6 bước đầu đã chạy, nên PR #2 chỉ có báo cáo từ `write`. Đã dựng lại 6 file (research, research-review, evidence, evidence-review, outline, outline-review) từ sự kiện `result` cuối của transcript trên R2 (`PS-06/logs/transcript-<bước>-<run>.jsonl`). Mỗi file ghi rõ "dựng lại từ transcript".
- Số đo thực tế (quy đổi API): research 90 lượt/$1.48/623 s; research-review 37/$0.72/144 s; evidence (làm lại có quy trình mới) 188 lượt/$2.18/956 s; evidence-review 16/$0.23/39 s; outline 13/$0.50/96 s; outline-review 20/$0.42/86 s.

## Cập nhật 2026-12-20: giảm câu trả lời "tìm lại, thử lại" cho chủ kênh
Vấn đề: báo cáo ghi "không tìm được" mà thiếu lý do, nên chủ kênh chỉ biết trả lời "thử lại". Ba lớp:
1. **Chính sách khoảng trống thường trực** (`run_step.py`, gắn vào lời nhắc của MỌI bước): không tìm được thì thử ít nhất hai đường khác (nguồn thay thế, Wayback, trang chỉ mục, từ khoá/ngôn ngữ khác, cách chụp khác); chỉ chấp nhận thiếu khi hết đường; mỗi khoảng trống còn lại ghi một dòng vào `scenario/<ID>/gaps.md` (bước | mục thiếu | đã thử | kết quả/mã lỗi | LÝ DO | đường chưa thử). Dòng thiếu lý do là chưa đạt.
2. **Workflow `draft-owner-review`** (`.github/workflows/draft-owner-review.yml`, `working-space/tools/auto/draft_review.sh`, lời nhắc `prompts/draft_review.md`): nhập `episode_id`, một bước Claude ngắn (tối đa 40 lượt) đọc `auto-reports/`, `gaps.md`, `decision-log.md`, rồi ghi `owner-review.draft.md` lên nhánh của tập (không mở PR, không đổi trạng thái, không đụng `owner-review.md` nên chưa áp dụng gì). Khoảng trống có lý do và còn đường thử -> chỉ dẫn thử đường đó; đã thử >= 2 đường và có lý do -> "chấp nhận thiếu" kèm cách nói trong kịch bản; thiếu lý do -> yêu cầu nêu lý do. Câu hỏi quyết định đã có khuyến nghị -> "Đồng ý khuyến nghị". Script kiểm định dạng bằng `owner_review.py` trước khi đẩy.
3. **Cảm nhận kịch bản vẫn là của chủ kênh**: mục `## write` trong bản nháp chỉ có khung theo chương trong chú thích HTML (không tính là ý kiến); Claude không được bịa cảm nhận.
Cách dùng: chạy `Draft owner review` -> mở `owner-review.draft.md` trên nhánh -> sửa, điền cảm nhận -> đổi tên thành `owner-review.md` -> chạy `stage-1-script`.
Công cụ riêng (không thuộc chuỗi 10 bước) khai trong `stages.json` mục `tools`, gọi bằng `run_step.py --step <tên>`. Chưa chạy thử với Claude thật.

## Cập nhật 2026-12-20: chạy lại PS-06 theo owner-review, evidence dừng vì hết lượt
- research (96 lượt, $1.81, 416 s, 47 claim) và research-review (41 lượt, $0.80, 239 s) xong. evidence lỗi `kind=other` thật ra là `subtype=error_max_turns`: 121 lượt vượt `max_turns` 120 (955 s, $2.80). Không phải lỗi công cụ. Việc đã làm được lưu lên nhánh (commit "dở dang", thư mục evidences 65 file).
- Sửa: `max_turns` của evidence 120 -> 220; `run_step.py` in dòng `HET_LUOT:` khi bị cắt vì hết lượt. Chạy lại cùng workflow để tiếp tục (dấu `applied-review-<hash>` trên R2 giữ nguyên nên không làm lại research; evidence vẫn nhận chỉ dẫn của owner-review).
- Mức dùng quota quan sát: tới hết evidence gần 50% cửa sổ Pro. Còn evidence-review, outline, outline-review, write, viewer-review, honesty-check, apply-review.

## Cập nhật 2026-12-20: workflow `Stage 1 review` (chỉ evidence và kịch bản)
- Lý do: chạy theo `owner-review.md` kiểu cũ làm lại cascade từ `research` đến hết (tốn gần 50% một cửa sổ Pro chỉ để tới evidence). Khi đã có nghiên cứu, chủ kênh chỉ cần duyệt evidence và kịch bản.
- Cách làm: cùng `stage1.sh` nhưng `SCOPE=review` (workflow `.github/workflows/stage-1-review.yml`, nhập `episode_id`; `stop_after` và `redo_step` tuỳ chọn). Bước của chế độ review khai trong `stages.json` bằng `review_track`: nhánh evidence = `evidence`, `evidence-review`; nhánh kịch bản = `script`, `viewer-review`, `honesty-check`, `apply-review`. Bước `script` là MỚI, chỉ dùng ở review (`review_only`): skill `channel-script-apply-review`, SỬA TỐI THIỂU `script.vi.txt` theo chỉ dẫn chủ kênh, không viết lại từ đầu.
- `owner_review.py`: thêm `--groups` (dây chuyền chỉ chạy trong từng nhánh), `--ignore` (mục research/outline/... bị bỏ qua, không lỗi), `--alias write=script` (ý kiến viết ở mục write dùng cho bước script). `steps_for_scope.py` cho danh sách bước theo phạm vi.
- Ở chế độ review: các bước ngoài phạm vi được đánh dấu đã xong; evidence dùng `review_extra` (chỉ làm đúng chỉ dẫn, giữ ảnh cũ, không chạy lại quy trình phủ claim); các bước chấm điểm nhận câu "chấm lại BẢN MỚI". Dấu áp dụng trên R2 có thêm đuôi `-review` nên file review cũ vẫn dùng được cho chế độ này. Thiếu `owner-review.md` thì báo lỗi, không chạy.
- Đã kiểm: dry-run trọn vòng trên bản sao có remote giả (6 bước chạy, research/outline giữ nguyên, file được cất), 7 test `test_owner_review`. Chưa thử với Claude thật.

## Cập nhật 2026-12-20: chuẩn bị bàn giao sang gen audio (giai đoạn 2)
- **Lỗi nghiêm trọng đã tìm ra:** bước `write` thêm 13 tên riêng (COMCO, Nivarox, Sellita...) vào `working-space/tools/voice/pronounce.json` nhưng file này nằm trong `working-space/tools/`, nên (1) bị phủ lại bằng bản main ở mỗi lần chạy, (2) không nằm trong danh sách `git add`. Kết quả: các mục phiên âm bị mất, Vbee sẽ đọc sai tên. Đã sửa: `pronounce.json` được coi là NỘI DUNG dùng chung (overlay giữ bản của nhánh; `add_paths` commit nó cùng PR). 13 mục đã khôi phục từ transcript R2 và thêm vào `pronounce.json` trên main. `draft_review.sh` giữ bản của nhánh tương tự.
- **Kiểm tra sẵn sàng gen audio** (`check_voice_ready.py`, chạy cuối giai đoạn 1, không chặn): lỗi cứng (file thiếu/rỗng, dòng sai dạng `Narrator: [tag] câu`, còn TODO/???, chữ số Ả Rập) và cảnh báo (tên riêng/từ nước ngoài chưa có trong `pronounce.json`, câu > 300 ký tự). Báo cáo ghi `scenario/<ID>/auto-reports/voice-ready.md` và hiện trong Summary. PS-06 hiện: 0 lỗi cứng, 1-2 cảnh báo (từ tiếng Việt viết hoa). 3 test mới.
- Còn thiếu để "gen audio chạy tự động": workflow giai đoạn 2 (Vbee async, căn từ, kế hoạch dựng) chưa có; bước sau khi merge PR giai đoạn 1 (`status.py finish`) chưa tự động.

### Cổng "sẵn sàng sang giai đoạn 2" trong workflow Stage 1 review (2026-12-20)
Yêu cầu của chủ kênh: ở chính workflow review phải có bước tự kiểm lại mọi thứ xem đã sang giai đoạn 2 được chưa (không phải Claude/mình kiểm tay hiện trạng PS-06).
- **Vòng xác nhận** (Claude): sau `apply-review`, nhánh kịch bản chạy thêm `viewer-review-final` và `honesty-check-final` (chỉ ở chế độ review; cùng skill, thêm một vòng mới vào bảng lịch sử, không sửa kịch bản). Cần vì `apply-review` sửa kịch bản làm các kết luận trước đó cũ.
- **Cổng** (không Claude, `check_stage1_ready.py`, chạy cuối `stage1.sh` ở cả hai chế độ): ✅/❌/⚠ cho: mọi bước đã xong; không còn `owner-review.md` chưa áp dụng; research qua `check_research.py`; evidence qua `check_evidence.py`; mỗi chương `review.md` vòng cuối có Tổng >= 8 và Hỏng hiểu mở = 0; mỗi chương `script-check.md` vòng cuối "đủ điều kiện G1"; kịch bản qua `check_voice_ready.py` (không lỗi cứng); đếm khoảng trống mở trong `gaps.md` (cảnh báo).
- **Kết quả:** `auto-reports/ready-for-stage-2.md`, Summary, nhãn PR `[CHƯA SẴN SÀNG GĐ2]` + dòng đầu mô tả PR, và `status.json` (`stages.1.ready_for_next` = ok/note/at, lệnh `status.py ready`). Giai đoạn 2 có thể đọc cờ này ở preflight. Cổng không chặn workflow; chưa sẵn sàng thì chủ kênh ghi `owner-review.md` rồi chạy lại.
- Đã kiểm: 3 test `test_stage1_ready`; chạy cổng trên bản sao dữ liệu PS-06 để xác nhận đọc đúng định dạng bảng thật của review.md và script-check.md. Chưa chạy trọn vòng với Claude thật.

## Cập nhật 2026-12-20: phiên âm tên riêng do workflow tự làm (không còn nhập tay)
- Lỗi gốc: skill `write` thêm tên riêng vào `working-space/tools/voice/pronounce.json` (bảng chung, nằm trong `tools/`) nên mất mỗi lần chạy trên CI; workflow review không phát hiện. Mình đã khôi phục tay 13 mục: đó là việc workflow phải tự làm, nên đã HOÀN TÁC chỉnh sửa tay đó (bảng chung trên main không đổi).
- Thiết kế mới: bảng riêng của từng tập `working-space/episodes/scenario/<ID>/pronounce.json` (cùng thư mục với nội dung tập nên được commit trong PR, không đụng bảng chung, không xung đột khi merge nhiều tập). `render_voice.py` (`episode_pronounce_path`, `load_pronounce(path, episode_path)`) và `align_longtake.py` tự gộp bảng chung + bảng của tập, mục của tập thắng khi trùng khoá. Kiểm: COMCO -> "Cô-mô-cô" khi có bảng tập.
- Bước mới `pronounce` (Claude, lời nhắc `prompts/pronounce.md`, 40 lượt) chạy SAU `apply-review` (kịch bản đã chốt chữ), ở cả chạy đầy đủ lẫn review: chạy `check_voice_ready.py` lấy từ chưa có phiên âm, thêm mục vào bảng của tập theo kiểu của bảng chung, thêm mục đồng nhất cho từ tiếng Việt bị báo nhầm ("Ban": "Ban"), ghi vào decision-log mục "Phiên âm" những từ không chắc để chủ kênh nghe thử.
- Cổng giai đoạn 2: tên chưa có phiên âm là mục ❌ chặn (trước là cảnh báo). `check_voice_ready.py` đọc cả bảng của tập.

## Cập nhật 2026-12-20: lỗi cổng báo ✅ nhầm về phiên âm (PS-06, run 50602080091)
- Hiện tượng: PR có `scenario/PS-06/pronounce.json` chỉ với `"Ban": "Ban"`, bảng chung không đổi, cổng báo "mọi tên riêng đã có phiên âm", nhưng kịch bản có COMCO (11 lần), Sellita (7), Nivarox (2) và bảng trên `main` không có các tên này (kiểm lại: checker báo 17 tên thiếu với bảng của main).
- Nguyên nhân: một bước Claude trước `pronounce` (nhiều khả năng `script`, theo thói quen skill) ghi tên vào bảng CHUNG trên đĩa của runner. Bước `pronounce` và cổng đọc bảng đó nên thấy "đã đủ"; sau đó bản sửa bị bỏ vì không được commit. Kết quả: cổng ✅ giả, audio sẽ đọc sai tên.
- Sửa: `stage1.sh` gọi `overlay_tools` SAU MỖI bước Claude để trả công cụ, skill, luật và bảng phiên âm chung về đúng bản main. Từ nay cổng và `pronounce` luôn thấy bảng chung nguyên bản; tên mới đi vào bảng riêng của tập (được commit).
- Chế độ review nay cho phép chạy lại chỉ bằng `redo_step` (không cần owner-review.md), kể cả khi trạng thái là `awaiting_review`.
- Cách chạy lại PS-06: Stage 1 review, `episode_id` PS-06, `redo_step` = `pronounce`.

## Cập nhật 2026-12-20: phiên âm quay lại BẢNG CHUNG (chủ kênh không đồng ý bảng riêng của tập)
- Phản hồi của chủ kênh: bước `pronounce` ghi vào `scenario/PS-06/pronounce.json` chứ không vào `working-space/tools/voice/pronounce.json` (bảng họ dùng khi gen audio) nên không đúng. Mình đã tự chọn thiết kế bảng riêng mà không hỏi; đã bỏ.
- Thiết kế hiện tại: bước `pronounce` sửa BẢNG CHUNG, chỉ thêm mục thiếu (giữ mục cũ và thứ tự), và nếu thấy file riêng cũ `scenario/<ID>/pronounce.json` thì chuyển mục sang bảng chung rồi xoá file đó. `stage1.sh`: `overlay_tools` giữ bản bảng chung đang có trên đĩa khi trả công cụ về bản main (đã kiểm bằng một repo thử), và `add_paths` commit `working-space/tools/voice/pronounce.json` cùng PR. Mọi thứ khác trong `tools/` vẫn trả về bản main sau mỗi bước.
- Giữ: `render_voice.py`/`align_longtake.py` vẫn đọc `scenario/<ID>/pronounce.json` nếu file đó tồn tại (không dùng nữa, vô hại); `check_voice_ready.py` đọc cả hai.
- Lưu ý khi merge: nhánh tập thừa hưởng bản bảng chung của main lúc tạo nhánh; nếu hai nhánh cùng thêm mục ở cuối file thì có thể xung đột khi merge (giải quyết bằng cách giữ cả hai).
- Chạy lại PS-06: Stage 1 review, `episode_id` PS-06, `redo_step` = `pronounce`. 16 mục đã sinh ở bảng riêng (COMCO, Nivarox, Sellita, Louis Erard, Frédérique Constant, Tudor, Andreas Heinemann, "Ban": "Ban"...) sẽ được chuyển sang bảng chung.

## Cập nhật 2026-12-21: workflow giai đoạn 2 (`stage-2-video`)

**Yêu cầu của chủ kênh:** merge PR kịch bản xong thì giai đoạn 2 tự chạy, và có thêm cách chạy tay.

**Trả lời "merge xong có tự chạy không?":** trước đây KHÔNG, mọi workflow chỉ có `workflow_dispatch`. Giờ đã thêm.

### Đã làm
- `.github/workflows/stage-2-video.yml`:
  - Tự chạy khi PR từ nhánh `ps-NN/stage-1-script` được merge vào `main` (điều kiện: `merged == true`, nhánh kết thúc `/stage-1-script`, không phải `dryrun-`). Checkout `main` (không dùng ref merge vì nó có thể không còn).
  - Chạy tay: Actions > stage-2-video > Run workflow. Ô: `dry_run`, `episode_id` (bắt buộc khi chạy tay), `force`, `redo_step`, `mark_done`, `stop_after`, `owner_note`.
  - Khoá `concurrency` theo tập (hai lần chạy cùng tập không chạy song song). `timeout-minutes: 350`.
- `close_stage1.sh` (chạy trước preflight): chốt giai đoạn 1 = `done` trong `status.json` trên R2. Tự chạy: tin sự kiện merge. Chạy tay: hỏi `gh pr list --state merged` cho nhánh stage-1; chưa merge thì dừng. Nếu cổng "sẵn sàng giai đoạn 2" của giai đoạn 1 ghi **chưa sẵn sàng** thì dừng (tránh tốn credit Vbee cho kịch bản chưa đạt), trừ khi `force`. Thiếu cờ (chạy cũ) thì cảnh báo rồi chạy tiếp.
- `stage2.sh` (bản rút gọn của `stage1.sh`): nhánh `<id>/stage-2-video` từ main, overlay công cụ từ main, resume, circuit breaker, `STOP_AFTER`/`REDO_STEPS`/`MARK_DONE`, báo cáo từng bước vào `auto-reports-stage2/`, đổi Status thành `🎬 đang dựng`, mở PR, log lên R2. Giọng và video **không** vào git (đã `.gitignore`); lấy lại từ R2 khi runner mới.
- Các bước (`stages.json` mục `"2"`):
  1. `voice` (công cụ): `render_voice.py` Vbee async từng chương; kéo mp3 cũ từ R2 trước để cache (không tốn credit lại); đẩy `voice.mp3`, `voice-parts` lên `<ID>/voice/chNN/`.
  2. `align` (công cụ): `transcribe_words.py` (faster-whisper) → `words.json`.
  3. `plan` (Claude, skill `channel-video-plan`).
  4. `plan-review` (Claude, skill `channel-video-plan-review`).
  5. `render-prep` (Claude, skill `channel-video-render` chỉ bước 1–4: retime, doodles, box, ảnh kiểm tra; KHÔNG render).
  6. `render` (công cụ): `build_part.py --all` từng chương; kiểm độ dài video = giọng + 0,8 s (±0,05) và có luồng tiếng; đẩy `video.mp4` lên `<ID>/video/chNN/`.
  Lý do tách render ra khỏi Claude: một lệnh render kéo dài hàng chục phút, vượt giới hạn của một lệnh Bash trong Claude, và không cần Claude trông.
- Artifacts: `voice.mp3` và `video.mp4` từng chương được tải lên Artifacts của lần chạy (giữ 7 ngày) để chủ kênh nghe/xem ngay; bản gốc ở R2.
- Cấu hình giọng: `auto-workflow.config.json` mục `voice` (engine vbee, mode async, voice, speed 0.75, pause 0.4).
- Test: `tests/auto/test_stage2_config.py`; 43 test đạt.

### Đã thử và chưa thử
- **Đã thử (chạy giả, R2 thật ở `_dryrun/PS-99/`, `gh` giả):** chốt giai đoạn 1; chạy 3 bước rồi dừng (`STOP_AFTER`); chạy tiếp từ nhánh dở dang; lỗi hết quota giả ở bước `render` thì blocked; gỡ blocked chạy tiếp đủ 6 bước, mở PR; chạy lại khi PR đang chờ thì từ chối.
- **CHƯA thử:** mọi thứ gọi thật: Vbee với kịch bản thật, `transcribe_words.py` trên runner, ba bước Claude (lời nhắc `extra` là mới viết), `build_part.py --all` trên runner (đã thử 1 đoạn trong `render-test`), kiểm độ dài, Artifacts, và sự kiện `pull_request closed` (chỉ chạy được sau khi file workflow nằm trên `main` và một PR thật được merge).

### Điều chủ kênh cần quyết/xác nhận
- **Giọng:** mã trong config là NoNa Phạm `s_hochiminh_female_nonapham_news_vc` (lấy từ ghi chú cũ), speed 0.75, pause 0.4 (lấy từ readme). Readme lại có ví dụ mã `477828f9…_vc`. Chọn giọng nào cho PS-06 thì sửa `voice` trong config trước khi merge PR PS-06.
- Chi phí khi merge: tốn credit Vbee + quota Claude (3 bước) + khoảng giờ runner. Muốn chặn tự chạy tạm thời thì tắt workflow trong tab Actions (Disable workflow).
- `plan-review` chưa có lệnh `check` do hệ thống chạy (`check_plan.py`), để tránh chặn nhầm khi có mục chỉ chủ kênh quyết được.
- Giai đoạn 3 (xuất bản) và bước `status.py finish` cho giai đoạn 2 sau khi merge PR video: chưa làm.

**Chốt giọng (2026-12-21):** chủ kênh chọn `477828f933db4cb8875404730b3ca987_vc`, đã ghi vào `auto-workflow.config.json` mục `voice`. Tốc độ 0.75 và khoảng nghỉ 0.4 vẫn là số lấy từ readme, chưa được xác nhận.

### 2026-12-21: chạy song song theo chương (sau lần chạy thật đầu: voice 14 phút, align 24 phút, plan 9,5 phút, plan-review 17 phút, render còn chạy; tổng gần 2 giờ)
- **Nguyên nhân chậm:** runner 2 lõi chạy ba chương nối tiếp; align ~3 giây chạy / giây âm thanh; render Linux chậm hơn Mac 8,8 lần.
- **Thiết kế mới** (`stage-2-video.yml`, các job): `prep` (chốt giai đoạn 1, preflight, lấy danh sách chương) → `audio` (mỗi chương một job: Vbee + căn từ, song song) → `claude` (một job: plan, plan-review, render-prep, cần đủ mọi chương) → `render` (mỗi chương một job, song song) → `finish` (kiểm đủ video trên R2, mở PR). Chạy thử (`dry_run`) vẫn một job `dry`.
- **Truyền dữ liệu giữa job:** media qua R2 (`<ID>/voice/chNN/`, `<ID>/align/chNN/words.json` + `voice.sig`, `<ID>/video/chNN/video.mp4`); văn bản qua nhánh `<id>/stage-2-video` (pha claude đẩy lên, job render lấy về). Các job song song KHÔNG ghi `status.json` (tránh ghi đè lẫn nhau); pha claude và finish kiểm file trên R2 rồi mới chốt bước `voice`, `align`, `render`.
- **Căn từ có chữ ký:** `voice.sig` = sha1 các câu mp3; giọng không đổi thì dùng lại `words.json` trên R2 (bỏ qua ~24 phút). `redo_step` có `align` hoặc `voice` thì bắt căn lại.
- `stage2.sh` có biến `PHASE` (all | claude | finish); `s2_tools.sh` có `SECTION`, bước `audio`. Môi trường dùng chung: `.github/actions/setup-stage2/action.yml`.
- `stop_after=voice|align`: chỉ chạy job audio, không mở PR. `plan|plan-review|render-prep`: pha claude mở PR một phần. `render` hoặc để trống: chạy đủ.
- **Dự kiến:** align và render mỗi thứ còn khoảng 1/3 thời gian; voice ~ 1/3; cộng thêm vài phút cài môi trường mỗi job (lemo/Chromium cho render).
- **Hạn chế đã biết:** lỗi hết credit Vbee trong job audio không được ghi vào bộ ngắt mạch (`status.json`) nên chạy lại sẽ thử lại Vbee; lỗi ở job render chỉ hiện trên Actions (chạy lại cùng episode_id là làm lại, tập hợp video đã xong không bị mất vì ở R2, nhưng render làm lại cả chương).
- **Đã thử:** chạy giả từng pha (all dừng ở plan → claude → finish) trên R2 thật `_dryrun/PS-99`; cú pháp YAML; chọn chương, chữ ký giọng. **Chưa thử:** cả luồng nhiều job trên GitHub.

### 2026-12-21: review video bằng `owner-review.md` (giống giai đoạn 1)
- Chủ kênh xem video (R2 `<ID>/video/chNN/video.mp4` hoặc Artifacts), chép `working-space/docs/templates/owner-review-video.md` thành `working-space/episodes/scenario/<ID>/owner-review.md` **trên nhánh `<id>/stage-2-video`**, ghi ý kiến vào mục của bước (nêu chương, câu/mốc giờ), rồi chạy stage-2-video với `episode_id` (không điền ô khác).
- Mục hợp lệ: `voice, align, plan, plan-review, render-prep, render, chung`. Sai tên mục thì `prep` dừng ngay và báo (trước khi tốn gì). Làm lại bước sớm nhất được nêu và mọi bước sau nó. Các bước Claude có `review_extra`: **chỉ sửa đúng chỗ được nêu**, không lập lại kế hoạch từ đầu; ý kiến cần ảnh chưa có thì ghi báo cáo, không tự tìm ảnh.
- Job giọng/căn từ chỉ chạy khi review hoặc `redo_step` nhắc `voice`/`align` (khi đó ép căn lại); còn lại dùng bản trên R2. `render` luôn dựng lại cả chương bị ảnh hưởng (chưa dựng lại từng đoạn).
- Sau khi áp xong, file được cất ở `owner-reviews/review-video-<run>.md`; PR giai đoạn 2 hiện có được cập nhật (không mở PR mới). Dấu `applied-review-<sha>-s2` trên R2 chống áp lại khi chạy tiếp sau lỗi.
- Sửa lỗi phát hiện khi thử: pha `finish` không còn `die` khi không có gì để commit (lần chạy review, văn bản đã được pha claude commit).
- Đã thử chạy giả: áp review, cất file, báo lỗi tên mục. Chưa thử trên GitHub.

**Đổi giọng (2026-12-21):** chủ kênh chuyển sang `s_hochiminh_female_vyquangcao_advertise_vc`, giữ speed 0.75 và pause 0.4. Sửa ở `auto-workflow.config.json` mục `voice`. Voice cũ đã gen cho PS-06 là giọng `477828f9…`; muốn dùng giọng mới cho PS-06 phải gen lại (cache Vbee theo giọng nên toàn bộ câu sẽ gen lại, tốn credit) bằng review có mục `## voice` hoặc `redo_step=voice`. File config nằm trên `main`: cần push `main` thì job giọng mới dùng.

## Cập nhật 2026-12-21: luật, skill và thư viện nét vẽ theo review video PS-06 (v1.4.0 của channel-rules)
Chủ kênh yêu cầu (owner-review PS-06): vẽ tay nhiều hơn, ảnh đồng hồ đẹp ở bước evidence, dữ liệu dày chỉ đánh dấu nhẹ. Bot không được tự sửa luật/skill/workflow nên phần này làm ở phiên làm việc riêng (cần push `main` để các lần chạy sau dùng).
- **R6.1 nâng** (`working-space/rules/channel-rules.md`): vẽ tay nhiều là mặc định; hook 3-4 giây đầu chương không giấy trắng; mật độ tối thiểu (1 nhóm nét / 3-4 câu, câu >5 giây trên giấy trống phải có nét, vài hình vẽ hẳn mỗi chương, quan hệ vẽ bằng ô + mũi tên/cái cân/trục thời gian, đa dạng kiểu); hình minh hoạ chung không được ngụ ý chi tiết claim không có.
- **R6.2 mới:** ảnh/bảng dày thông tin KHÔNG khoanh tròn; dùng `highlight` (dải mảnh nửa trong suốt) hoặc `underline` đúng dòng/ô; `circle` chỉ cho mục tiêu nhỏ đứng riêng.
- **R12.7:** bước evidence chủ động tìm ảnh đồng hồ đẹp, tối thiểu 8-10 ảnh dùng được mỗi tập; không đủ thì ghi `gaps.md` kèm đường đã thử; không bịa nguồn/giấy phép.
- **Thư viện** `working-space/tools/render/ink.py` + `page.html`: thêm 16 hình (`person`, `factory`, `house`, `coin`, `stack`, `document`, `gear`, `question`, `check`, `magnifier`, `clock`, `timeline`, `scales`, `star`, `bolt`, `brace`), hàm tiện `icon`, `node`, `link`, `timeline`, và kiểu mark `highlight`. API cũ không đổi.
- **Skill:** `channel-video-plan` (marks `highlight`, hook không trắng, mật độ), `channel-video-plan-review` (hai mục kiểm mới: circle trên dữ liệu dày; vẽ quá ít), `channel-video-render` (bước 2 mật độ + bước 3 mark nhẹ cho ảnh dày), `channel-slate-evidence` (mục "Watch photos"), `channel-evidence-review` (đếm ảnh đồng hồ).
- **Công cụ:** `check_plan.py` có dòng `warn:` (không đổi mã thoát) khi `circle` nằm trên ảnh `chữ` mà box rộng (≥30% bề ngang) hoặc mỏng (≤5% chiều cao); `stages.json` bước `evidence` thêm mục 7 (ảnh đồng hồ đẹp). `channel-spec.md` cập nhật tên hình và kiểu mark.
- **Đã kiểm tra:** cú pháp JS của `page.html` (`node --check`); cả 16 hình + hình cũ trả điểm hữu hạn; 8 file `doodles.py` của PS-01/PS-02 chạy lại bình thường với `ink.py` mới (trên bản sao); render thật bằng lemo-opuscar trên Mac: ảnh tĩnh có đủ các hình mới, ô chữ + mũi tên, trục thời gian, và mark `highlight` hiện dải mờ trên chữ vẫn đọc được; `check_plan.py` báo cảnh báo đúng trên PS-01 (9 circle trên ảnh chữ), không cảnh báo PS-02; 43+ test trong `tests/auto` đạt.
- **Chưa kiểm tra:** chạy thật một tập với luật mới (Claude có tự vẽ nhiều và đúng không, bước evidence có tìm đủ 8-10 ảnh đồng hồ không); render trên runner Linux (chỉ thử trên Mac); chất lượng nghệ thuật của các hình ở khung 9:16 trong video đầy đủ (mới xem ảnh tĩnh); hình `scales` có chân hơi chạm ô chữ khi đặt sát (cần để chỗ cách); đã bỏ hình `handshake` vì nét vẽ xấu. `check_plan.py` của PS-02 báo lỗi `flag missing from plan.md` từ trước, không liên quan thay đổi này.

### 2026-12-21: lần chạy review video đầu tiên (luồng song song) bị lỗi ở job `claude`
- **Triệu chứng:** `prep`, 3 job `audio` xanh; `claude` đỏ, `render` và `finish` bị bỏ qua. Hai annotation lỗi.
- **Nguyên nhân 1 (lỗi thật):** bước `render-prep` chạy hết 3000 giây (giới hạn mặc định `timeout_s` của một bước Claude) nên bị cắt, loại `transient`, `failures=1` (chưa blocked). Lần này Claude vẽ nhiều nét hơn nhiều và xuất ảnh kiểm tra bằng lemo trên Linux (chậm 8,8 lần), nên vượt 50 phút. `plan` và `plan-review` đã xong và được lưu.
- **Nguyên nhân 2 (phụ):** annotation "Can't find action.yml ... .github/actions/setup-stage2": nhánh `ps-06/stage-2-video` được tạo trước khi thư mục action tồn tại trên main, nên lúc chuyển sang nhánh thì thư mục bị gỡ khỏi đĩa, bước dọn của action không tìm thấy. Sửa: `overlay_tools` của `stage2.sh` phủ thêm `.github/actions` từ main (không commit).
- **Sửa:** `stages.json` đặt `timeout_s`: plan 4500, plan-review 4500, render-prep 8400 giây; job `claude` `timeout-minutes` 330. Phần đã làm của `render-prep` được lưu lên nhánh; chạy lại cùng `episode_id` thì dấu `applied-review` trên R2 giữ nguyên, chỉ chạy tiếp `render-prep` (và `render`), vẫn áp ghi chú review.
- **Hướng giảm thời gian về sau (chưa làm):** tách `render-prep` thành ba lần chạy Claude song song, mỗi chương một lần.

## Tách `render-prep` thành mỗi chương một job Claude song song (2026-12-21)

**Vì sao:** lần chạy review đầu tiên, `render-prep` (chuẩn bị render cho cả 3 chương, vẽ nhiều nét hơn theo luật R6.1/R6.2, xuất ảnh kiểm tra trên Linux chậm) vượt giới hạn 3000 s của bước. Chạy 3 chương nối tiếp trong một lần Claude vừa lâu vừa dễ hết giới hạn.

**Luồng job mới:** `prep` → `audio` (mỗi chương) → `claude` (chỉ `plan`, `plan-review`) → `chapter_prep` (mỗi chương một job, `PHASE=prep`, `SECTION=NN`) → `join` (`PHASE=join`) → `render` (mỗi chương) → `finish`.

- `chapter_prep`: chạy Claude với skill `channel-video-render`, chỉ phần chuẩn bị, chỉ cho chương của job (lời nhắc có "PHẠM VI LẦN CHẠY NÀY"). Không ghi git, không ghi `status.json`. Cuối job: đóng gói các file văn bản đã đổi (đúng những gì git sẽ giữ, tính theo `git status`) thành `<ID>/prep/chNN/prep-<run>.tgz` trên R2; `decision-log.md` và `gaps.md` là file dùng chung nên chỉ lấy các dòng chương này thêm vào (`prep-<run>.decision-log.txt`, `.gaps.txt`). Báo cáo nằm ở `auto-reports-stage2/render-prep-chNN.md`.
- `join`: tải gói của mọi chương, giải nén vào nhánh, nối ghi chú vào `decision-log.md` và `gaps.md`, đánh dấu `render-prep` xong, cất `owner-review.md` vào `owner-reviews/` (việc này trước đây làm ở job `claude`, nay dời về `join` để các job prep còn đọc được file review), commit và đẩy nhánh.
- Giới hạn mỗi chương: 8400 s cho bước (`stages.json`), 170 phút cho job. Lỗi của job prep không tính vào bộ ngắt mạch (giống job audio); chạy lại cả workflow sẽ chạy lại các chương chưa đóng gói trong cùng lần chạy, còn lần chạy mới thì làm lại cả ba chương (render-prep vẫn chưa `done`).
- Điều kiện: `chapter_prep` và `join` chạy khi `stop_after` rỗng, `render-prep` hoặc `render`; `stop_after=render-prep` dừng ở `join` và mở PR một phần.
- Chạy tay một job (`PHASE=all`, chạy giả) vẫn làm `render-prep` cho mọi chương một lượt như cũ.

**Đã thử:** chạy giả PS-99 (kho git cục bộ, R2 `_dryrun/PS-99`): `claude` → `prep` chương 01, 02 (mỗi cái một bản clone mới) → `join`: file được gộp, `decision-log.md` có đủ dòng của cả hai chương, `render-prep` được đánh dấu xong. Chưa thử: Claude thật chạy song song trên GitHub.
**Lưu ý dọn:** lần thử đầu (trước khi sửa tiền tố) vô tình ghi vài file thử vào `PS-99/prep/` ở gốc bucket R2 (không phải `_dryrun/`); là file giả, xoá được.

## Sau khi video giai đoạn 2 đã ổn: việc tiếp theo (2026-12-21)

1. Chủ kênh merge PR giai đoạn 2 (`ps-06/stage-2-video`) = duyệt video. Merge xong, bảng planning của PS-06 có Status `🎬 đang dựng`.
2. Giai đoạn 3 (xuất bản: video dài 16:9, short, thumbnail, tiêu đề và mô tả) **chưa có workflow**. Làm tay bằng các skill `channel-publish-long-video`, `channel-publish-short-video`, `channel-publish-pack`, hoặc nhờ dựng workflow `stage-3-publish.yml` (cùng khuôn giai đoạn 2: kích hoạt khi merge PR giai đoạn 2, kết thúc bằng PR).
3. Chưa tự động: `status.py finish` cho giai đoạn 2 sau merge; cron hàng tuần (chưa bật, xem mục trước); `phrase_02_planning`; thông báo Telegram.

## Workflow giai đoạn 3 (xuất bản) đã dựng (2026-12-21)

**Kích hoạt:** tự chạy khi PR giai đoạn 2 (`ps-NN/stage-2-video`) được merge; hoặc chạy tay `stage-3-publish` với `episode_id`. Merge PR giai đoạn 3 = duyệt gói đăng. Việc đăng lên YouTube/TikTok/Reels vẫn do chủ kênh làm tay.

**File mới:** `.github/workflows/stage-3-publish.yml`, `working-space/tools/auto/stage3.sh` (điều phối, `PHASE=all|claude|finish`), `s3_tools.sh` (ghép short, dựng video dài), `close_stage2.sh` (chốt giai đoạn 2 khi PR đã merge), `working-space/docs/templates/owner-review-publish.md`, `tests/auto/test_stage3_config.py`; mục `"3"` trong `stages.json`. `run_step.py` giờ thay `{ID}` trong `extra`.

**Bước:** `pack` (skill channel-publish-pack: tiêu đề, mô tả, caption, thumbnail, mốc chương, `check_pack.py`) → `side-scenes` (skill channel-publish-long-video, chỉ phần viết `side_scenes.py`) → `taglines` (skill channel-publish-short-video, chỉ phần viết `taglines.json`) → `short` (ghép intro + chương + outtro) và `long` (video dài 16:9), hai bước dựng chạy bằng công cụ, không qua Claude.

**Job:** `prep` (chốt giai đoạn 2, preflight) → `claude` (3 bước Claude, lưu văn bản và thumbnail lên nhánh `<id>/stage-3-publish`) → `short` và `long` song song (lấy văn bản từ nhánh, video chương từ R2 `<ID>/video/chNN/`, đẩy kết quả lên R2 `<ID>/publish/`) → `finish` (kiểm dấu hoàn tất `built-short-<run>`, `built-long-<run>` và file trên R2, chạy `check_pack.py`, đổi Status thành `✅ xong`, mở PR). Lỗi `check_pack` hoặc mô tả không khớp mốc chương không chặn PR mà được ghi vào mô tả PR.

**Chỗ khác giai đoạn 2:** nhánh tạo thẳng từ `main` (giai đoạn 2 đã merge); short và long luôn dựng lại mỗi lần chạy (dấu hoàn tất theo mã lần chạy, tránh nhận nhầm file cũ); `stop_after` chỉ nhận `pack`, `side-scenes`, `taglines`; review qua `owner-review.md` trên nhánh giai đoạn 3, mục `pack, side-scenes, taglines, short, long, chung`, dây chuyền như giai đoạn 2.

**Đã thử:** chạy giả PS-99 (`PHASE=all`; `claude` rồi `finish` với dấu giả trên R2 `_dryrun`), `close_stage2.sh`, test cấu hình. **Chưa thử:** Claude thật, `build_thumbnail`, ghép short và dựng video dài trên Linux (chưa biết tốc độ; `~/lemo-opuscar` và intro/outtro dựng bằng trình duyệt), `check_pack.py` trên runner. Chưa tự động: chốt giai đoạn 3 (`status.py finish`) sau khi merge PR giai đoạn 3.

## Lần chạy giai đoạn 3 đầu tiên: job short và long lỗi cùng một nguyên nhân (2026-12-22)

**Triệu chứng:** `short`: "LỆCH chuong_01: 255.2s (dự kiến 255.2s), 1080,1920," rồi "ghép short lỗi". `long`: "pillarbox: .../video.mp4 phải là 1080x1920 (đang 1080,1920,)". Hai job `prep` và `claude` đều xanh.
**Nguyên nhân:** ffprobe trên runner Linux (bản mới hơn bản trên Mac) in `width,height` kèm một dấu phẩy ở cuối (`1080,1920,`). Các script so sánh chuỗi với đúng `1080,1920` nên báo sai khổ dù video đúng 1080×1920 và độ dài khớp.
**Sửa (tất cả là công cụ dùng chung, cũng chạy được trên Mac):** `working-space/tools/render/pillarbox.sh` (cắt dấu phẩy cuối), `.agents/skills/channel-publish-short-video/scripts/join_short.py` (`size()` cắt dấu phẩy), `.agents/skills/channel-publish-pack/scripts/check_pack.py` (cùng lỗi, sẽ gặp ở `finish`). `build_long.py` đọc ffprobe dạng JSON nên không bị.
**Chưa thử lại trên GitHub.**

## Mốc: cả 3 giai đoạn đã chạy thật trên PS-06 (2026-12-22)

Giai đoạn 1, 2, 3 đều chạy thành công trên GitHub Actions; chủ kênh hài lòng với thành phẩm. Còn lại (chưa làm): merge PR giai đoạn 3 và đăng tay; tự chốt giai đoạn 3 (`status.py finish`) sau merge; bật cron hàng tuần (chưa bật, cần `phrase_02_planning`, cron chỉ nên mở tập mới khi tập trước đã qua duyệt); thông báo Telegram; quyết định fork lemo-opuscar; nhận biết lỗi Vbee/quota từ job song song trong bộ ngắt mạch; thử thêm các tập khác để tìm lỗi chỉ lộ ở tập khác.

## Tự chốt giai đoạn 3 sau khi merge PR xuất bản (2026-12-22)

Thêm `.github/workflows/stage-3-close.yml` + `working-space/tools/auto/close_stage3.sh`: khi PR nhánh `ps-NN/stage-3-publish` được merge, workflow đặt giai đoạn 3 = `done` trong `status.json` trên R2 (cần giai đoạn 2 đã `done`). Có chạy tay (`workflow_dispatch`, điền `episode_id`) cho trường hợp PR được merge trước khi workflow này có trên `main`. Chưa thử trên GitHub.

## Xác nhận 2026-12-22

`env-test` và `render-test` đạt với repo lemo riêng tư (token `LEMO_TOKEN`). Merge PR giai đoạn 3 của PS-06 làm `stage-3-close` tự chạy và đạt (38 s); `stage-2-video` và `stage-3-publish` cũng được kích hoạt bởi sự kiện đóng PR nhưng bị bỏ qua (đúng: nhánh không khớp điều kiện). Fork lemo-opuscar: xong. Giai đoạn 3 của PS-06: đã chốt.

## Thiết kế cron hàng tuần cho giai đoạn 1 (đề xuất 2026-12-22, chưa làm)

**Lịch:** `schedule: cron: "0 16 * * 1"` = 16:00 UTC thứ 2 = 23:00 thứ 2 giờ Việt Nam. Sáng thứ 3 PR kịch bản đã sẵn để duyệt. GitHub có thể trễ vài chục phút; lịch chỉ chạy từ workflow trên `main`.

**Chỉ giai đoạn 1 chạy theo lịch.** Giai đoạn 2 và 3 chạy sau khi chủ kênh merge PR, nên cả chuỗi vẫn theo nhịp duyệt của người, không tự tốn Vbee hay giờ render.

**Cần sửa trước khi bật:**
1. **Nhánh đã merge không được tính là "dở dang".** `select_episode.py --check-open` (cron dùng khi không ép tập) đang coi mọi nhánh `ps-*/stage-*` còn trên remote là dở dang; hiện `ps-06/stage-1-script`, `stage-2-video`, `stage-3-publish` còn nguyên sau khi merge, nên cron sẽ từ chối mãi (mã 4). Sửa: nhánh chỉ tính là dở dang nếu chưa nằm trong `main` (`git merge-base --is-ancestor`, đúng với PR merge bằng "Merge pull request"); và nên bật Settings > General > "Automatically delete head branches".
2. **Thêm `phrase_02_planning.md`** vào `planning_files` trong `auto-workflow.config.json` (sau `phrase_01`). Hiện cron hết tập sau PS-10; `phrase_02` có 5 dòng ⬜.
3. **Công tắc tắt/bật:** biến repo `AUTO_CRON` (Settings > Variables); job theo lịch chỉ chạy khi `vars.AUTO_CRON == '1'`. Mặc định tắt cho tới khi bạn bật.

**Khi cron bị chặn:** còn tập chưa xong (mã 4) = bỏ qua êm, ghi vào Summary (chưa tới lượt, không có gì sai). Hết tập khả dụng (mã 3) hoặc lỗi hệ thống = để job đỏ để GitHub gửi email báo. Telegram để sau.

**Khi cron chạy:** không có đầu vào `inputs` nên `dry_run` coi như tắt = chạy thật, tốn token gói Pro (một tập giai đoạn 1 vài USD tương đương theo số lượt đã đo ở PS-06). Mỗi tuần một tập tối đa vì còn nhánh dở dang thì không mở tập mới.

**Khuyến nghị bật:** sau khi chạy tay thêm một tập nữa (ví dụ PS-10) để xem giai đoạn 1 có ổn với tập khác không.

## Cron giai đoạn 1: đã làm, mặc định TẮT (2026-12-22)

Chủ kênh chọn: chạy rạng sáng thứ 2 (02:00 giờ Việt Nam = `0 19 * * 0`, tức 19:00 UTC chủ nhật), có công tắc, và dùng chính cron để thử với PS-10 (không chạy tay trước).

- `.github/workflows/stage-1-script.yml`: thêm `schedule`; job chỉ chạy theo lịch khi biến repo `AUTO_CRON` = `1` (chạy tay luôn được). Lượt theo lịch không có `inputs` nên chạy thật, bảng và tập tự chọn.
- Chọn tập: dòng `⬜` đầu tiên theo thứ tự `planning_files`. Đã thêm `phrase_02_planning.md` sau `phrase_01` trong `auto-workflow.config.json`. Tập đã làm có Status khác `⬜` nên cron không bao giờ chọn lại tập cũ. Tập kế tiếp hiện là **PS-10**, sau đó PS-34, PS-52, PS-42, PS-28.
- Cổng "không mở tập mới khi tập trước chưa xong" (`--check-open`) là một lớp riêng với việc chọn tập: nó chặn khi còn nhánh `ps-*/stage-*` chưa merge. Đã sửa để nhánh đã có PR merge (`gh pr list --state merged`) không còn tính là dở dang; không hỏi được thì coi là còn mở (thận trọng). Nghĩa là cron chỉ mở tập mới khi tập trước đã merge đủ cả 3 PR. Có test.
- Lượt theo lịch gặp tập chưa xong thì thoát êm (exit 0, ghi Summary); hết tập hoặc lỗi hệ thống thì đỏ để GitHub gửi email.

**Cách bật và thử PS-10:** push `main`; Settings > Secrets and variables > Actions > Variables > New repository variable: `AUTO_CRON` = `1`. Lượt tự chạy kế tiếp: 02:00 thứ 2 28/12/2026. Muốn thử ngay không chờ: chạy tay stage-1-script với `dry_run` tắt và bỏ trống `episode_id` (cùng đường chọn tập và cổng như cron). Tắt cron: xoá biến hoặc đặt khác `1`.
**Chưa thử:** lần chạy theo lịch thật trên GitHub.

## Hỏi đáp: vì sao lượt cron đầu tiên chạy trễ (2026-12-28)

- Lịch `0 19 * * 0` = 02:00 thứ 2 giờ Việt Nam: đúng.
- Lượt `stage-1-script` #29 được GitHub tạo lúc 22:42:52 UTC chủ nhật 27/12 = 05:42 thứ 2 giờ Việt Nam, trễ 3 giờ 43 phút. Lượt đã bắt đầu ngay khi được tạo (`startedAt` = `createdAt`), nên chỗ trễ nằm ở bộ lập lịch của GitHub, trước khi có lượt chạy.
- GitHub ghi trong tài liệu: sự kiện `schedule` có thể bị trễ khi tải cao, nhất là đầu mỗi giờ, và khi quá tải có thể bị bỏ luôn. Nguyên nhân cụ thể của riêng lượt này không xem được. Ước tính "vài phút / vài chục phút" ghi trước đây là quá lạc quan.
- Cách giảm (chưa làm):
  1. Đổi sang phút lẻ và đặt sớm hơn, ví dụ `17 17 * * 0` (00:17 thứ 2 giờ Việt Nam). Đơn giản, nhưng không đảm bảo đúng giờ.
  2. Dịch vụ cron bên ngoài gọi `workflow_dispatch`. Đúng giờ hơn, nhưng phải cấp token GitHub cho dịch vụ đó, và phải sửa workflow: `dry_run` mặc định là `true`, `CRON_RUN` và công tắc `AUTO_CRON` chỉ áp dụng cho sự kiện `schedule`.
- Khuyến nghị: cách 1. Kịch bản chỉ cần có trước lúc duyệt, lệch vài giờ không hại gì.
- Đã làm (2026-12-28): chủ kênh chọn cách 1, lịch đổi thành `17 17 * * 0` (00:17 thứ 2 giờ Việt Nam). Có hiệu lực sau khi vào `main` trên GitHub.

## 2026-12-28: run PS-10 dừng, điểm review không lên 8

**Vì sao run đỏ?** `git push` bị từ chối: main đổi file workflow (commit 721ed4a) khi run đang chạy, GitHub không cho token của Actions tạo nhánh mang bản workflow cũ. Sửa: `stage1.sh` tạo nhánh trên GitHub ngay đầu run.

**Vì sao điểm không tới 8?** Chạy full chỉ có một vòng `viewer-review` và `honesty-check`, đều trước `apply-review`, nên cổng đọc điểm của kịch bản chưa sửa. Sửa:
- `viewer-review-final` và `honesty-check-final` chạy cả ở chế độ full.
- Skill viewer-review (tham khảo `narron-listener-review`, `recheck-listener-review` của repo podcast): vòng đầu soát từng câu và liệt kê đủ lỗi; Tổng tính theo bảng đếm lỗi; vòng sau chỉ chấm lỗi đã nêu và dòng đã sửa, trần 8.
- Không lấy phần agent nghe lại thứ hai và `draft.py` của repo kia (tốn thêm token).

Chưa chạy thử với Claude thật và chưa thử bước tạo nhánh sớm trên GitHub.


## 2026-12-28: run lỗi thì kết quả đã chạy phải còn lại

**Vì sao PS-10 mất file?** `stage1.sh` chỉ đẩy nhánh khi một bước lỗi hoặc ở cuối run, trong khi `status.json` ghi bước đã xong ngay. Push cuối hỏng là mất hết.

Cách mới, dùng chung cho giai đoạn 1, 2, 3 (`working-space/tools/auto/git_save.sh`):
- Tạo nhánh trên GitHub ngay đầu run.
- Commit và push sau mỗi bước; push được mới đánh dấu bước xong. Job bị huỷ hay hết giờ chỉ mất bước đang chạy.
- Push hỏng thì dừng, gói file chữ lên R2 `<ID>/logs/wip-stage<N>-<run>.tgz`.
- Nhánh không còn mà status ghi đã có bước xong thì dừng, không chạy tiếp.

Đã giả lập trên máy (remote git giả, R2 giả, `DRY_RUN=1`): push bị từ chối giữa chừng rồi chạy lại, và chạy trọn giai đoạn 2, 3. Chưa chạy trên GitHub. Pha song song của giai đoạn 2 chưa được giả lập.

## 2026-12-29: chuyển hẹn giờ giai đoạn 1 sang Cloudflare

**Vì sao?** Đổi sang phút lẻ là cách giảm trễ, không phải cách chữa. Lịch của GitHub trễ hàng giờ ở cả hai repo: repo này đặt 02:00 thứ 2 28/12, chạy 05:42; repo podcast đặt 00:17 thứ 3 29/12, chạy 08:06.

**Cách làm:** lấy từ repo podcast (`working-space/tools/timer`). Một Cloudflare Worker thức dậy lúc 00:17, 00:32, 00:42 thứ 2 giờ Việt Nam: lần đầu gọi `workflow_dispatch`, hai lần sau chỉ gọi lại nếu chưa có lượt nào. Cài đặt và cách dùng: [tools/timer/README.md](../../tools/timer/README.md).

**Khác với repo podcast:**
- Thêm ô `cron_run` cho `stage-1-script`. Trước đây `CRON_RUN` nhận biết qua sự kiện `schedule`; lượt Cloudflare gọi là `workflow_dispatch`, không có ô này thì gặp tập chưa xong sẽ báo đỏ thay vì bỏ qua êm.
- Lịch là `SUN` theo UTC (rạng sáng thứ 2 ở Việt Nam).
- Không nhắn tin qua ntfy: chủ kênh bỏ vì ntfy giới hạn số lần gửi theo IP. Đổi lại, cả ba lần gọi đều hỏng thì không có báo động, phải tự xem GitHub Actions hoặc nhật ký Cloudflare.

**Đã bỏ:** `schedule` và công tắc `AUTO_CRON`. Muốn tạm dừng thì sửa `crons` trong `wrangler.jsonc`.

**Trạng thái:** code và test xong, chưa deploy. Bản của repo podcast đã chạy thử được: đặt 10:17 ngày 29/12, GitHub tạo lượt lúc 10:17:44.
