# Kế hoạch chuyển repo sang public

Ngày lập: 2026-12-23. Trạng thái: **đang làm** (nhánh `chore/public-repo` đã push, chưa mở PR).
Bối cảnh: [../github-public-repo-actions.md](../github-public-repo-actions.md).

## Lý do

- Tháng này đã dùng $4.40 / $12.00 compute (trang Billing, 2026-12-23), gần như toàn bộ từ repo này.
- Nếu mỗi tập tốn khoảng $4.40 thì hạn mức đủ khoảng 2,7 tập/tháng, không đủ 1 tập/tuần. Con số này có thể gồm cả các lần chạy thử, nên chi phí thật mỗi tập chưa kiểm chứng.
- Hai repo sắp thêm, nếu để private, dùng chung hạn mức này.
- Repo public chạy runner tiêu chuẩn (`ubuntu-latest`) không tính phút.

## Quyết định cần chốt

| # | Câu hỏi | Đề xuất | Chốt |
|---|---|---|---|
| Q1 | Đổi repo hiện tại sang public, hay tạo repo mới? | Chủ kênh chọn **đổi repo hiện tại**, không tạo repo mới | ✅ 2026-12-23 |
| Q2 | Ảnh evidence (ảnh của bên thứ ba) để đâu? | Chuyển lên R2. **Lưu ý:** ảnh vẫn còn trong lịch sử và ref của PR cũ | ✅ 2026-12-23, cần xem lại lưu ý |
| Q3 | Voice/video chưa phát hành đang đưa lên artifact | Đưa lên R2, gửi link có thời hạn. Link không được in ra log | ✅ 2026-12-23 |
| Q4 | Kịch bản, research, skill, luật kênh có công khai không? | Nếu không chấp nhận thì phải tách sang repo private, và kế hoạch này cần thiết kế lại | ✅ 2026-12-23 |
| Q5 | Giấy phép cho repo | Không thêm `LICENSE` (mặc định giữ mọi quyền; người khác vẫn xem và fork được trên GitHub) | ✅ 2026-12-23 |

Các giai đoạn dưới đây viết theo các đề xuất trên.

## Giai đoạn 0: Chuẩn bị

- [x] Chốt Q1–Q5.
- [x] Merge hoặc đóng hết PR và nhánh đang dở (`ps-06/*`). Không bắt đầu tập mới trong lúc chuyển. **→ 2026-12-23: cả 3 nhánh ps-06 đã nằm trong main**
- [x] Sao lưu: `git clone --mirror` và chép nguyên thư mục làm việc. **→ `~/Documents/Work/github/ai-historical-video-backup-2026-12-23/` (mirror + thư mục làm việc)**

## Giai đoạn 1: Làm sạch nội dung 

- [x] Quét secret bằng `gitleaks` (máy chưa cài) trên cả thư mục làm việc và lịch sử. Khoá nào từng bị commit thì đổi khoá. **→ gitleaks 8.30.1: không thấy; so giá trị thật khoá R2, Vbee, ElevenLabs trong lịch sử: không thấy**
- [x] Bỏ theo dõi 9 file media còn trong git: `publish/module/` (intro, outtro, voice) và file rác `PS-06/script/section_02/video.mp4.12658.part.mp4`. Đưa `publish/module` lên R2 và sửa workflow/tool tải về. **→ đã lên R2 `_shared/module/`, so khớp từng byte; `tools/ci/assets.sh` tải về**
- [x] Chuyển `working-space/episodes/evidences` lên R2 (Q2). Sửa tool, skill, workflow đang đọc ảnh từ git. **→ 182 ảnh lên R2 `<ID>/evidence/`, khớp từng byte; `evidence.md` vẫn ở git. Chưa chạy thử trên runner. Ảnh không còn hiện trong PR giai đoạn 1**
- [x] Kiểm ảnh khác trong git: thumbnail ở `publish/media`, ảnh trong `working-space/watch-kit/out`, `_bmad-output/`. **→ `watch-kit/reference` là ảnh Wikimedia CC BY-SA (có ghi nguồn, chưa ghi tên tác giả); nền `desk_landscape_bg.jpg` là vân giấy trơn; thumbnail và avatar giữ lại**
- [x] Bỏ hoặc sửa đường dẫn máy cá nhân trong `_bmad-output/.../evidence-seiko.md` và `docs/temporary-document/`.
- [ ] Rà `docs/temporary-document/` và `_bmad-output/`: bỏ thứ không muốn công khai. **→ chủ kênh tự quyết: bỏ gì trong hai thư mục này?**
- [x] Nội dung bên thứ ba: kiểm giấy phép của `.agents/skills/bmad-*`; thêm file giấy phép cho font `PatrickHand.ttf`; kiểm repo không chép tài liệu `.md` của `lemo-opuscar` (CC BY-NC, xem [../lemo-opuscar-fork.md](../lemo-opuscar-fork.md)). **→ thêm `LICENSE-BMAD` (MIT) và `PatrickHand-OFL.txt`; không thấy file `.md` nào trùng với `lemo-opuscar`**

## Giai đoạn 2: Siết workflow

- [x] Thay `upload-artifact` cho voice, short, video dài trong `stage-2-video.yml`, `stage-3-publish.yml`, `render-test.yml` (Q3). **→ bỏ artifact; xem bằng `r2.sh review-links <ID>` trên máy (đã thử với PS-06). Không gửi link vì chưa có kênh riêng**
- [ ] Rà những gì in ra log (log công khai): output của Claude, link R2, nội dung chưa phát hành. **→ không in link R2; báo cáo của Claude vẫn in ra Summary (nội dung này đã công khai theo Q4)**
- [x] Job chạy theo `pull_request` (`stage-2-video`, `stage-3-publish`, `stage-3-close`): thêm điều kiện `github.event.pull_request.head.repo.full_name == github.repository`.
- [x] Giữ nguyên: không dùng `pull_request_target`, `issue_comment`.
- [x] Xoá workflow thử không còn dùng (`align-test`, `render-test`, `env-test`, `net-test`, `r2-test`). **→ xoá 5 workflow thử**

## Giai đoạn 3: Rà phần nằm ngoài file trong git

- [x] Quét lịch sử git, gồm mọi nhánh và ref PR 1–4 (2026-12-23): không thấy khoá theo các mẫu đã dùng, không thấy giá trị `VBEE_TOKEN`, `VBEE_APP_ID`, `ELEVENLABS_API_KEY` trong `.env`. Chưa so giá trị thật của khoá R2, Claude, Lemo. Không xem nội dung ảnh, video.
- [x] Quét log của mọi lần chạy Actions (cần `gh auth login`). **→ 2026-12-23: 138 file log của 54 lần chạy, không thấy khoá, token, email, đường dẫn máy. Không quét được phần Summary của từng lần chạy (sẽ công khai)**
- [x] Đọc mô tả và bình luận của PR 1–4. **→ sạch, không có bình luận**
- [x] Xoá artifact còn lại, và log nào không muốn công khai. **→ đã xoá 15 artifact (bản PS-06 đã có trên R2); giữ log**
- [ ] Chấp nhận: email cá nhân trong thông tin commit sẽ công khai. Từ nay dùng email `noreply`.

## Giai đoạn 4: Công khai và kiểm tra

- [x] Xem lại lần cuối. **Đã public thì không thu hồi được**: người khác có thể đã clone hoặc fork, gồm cả lịch sử. **→ chủ kênh đồng ý 2026-12-23**
- [x] Chuyển repo sang public. **→ đã public, truy cập không đăng nhập trả 200**
- [x] Kiểm ruleset "Protect main", bật secret scanning và push protection. **→ repo private gói Free không thực thi ruleset (API trả 403), kiểm lại ngay sau khi public** **→ active trên main (chặn xoá, force push, bắt PR; admin được bỏ qua); secret scanning và push protection bật, 0 cảnh báo**
- [ ] Settings > Actions: yêu cầu duyệt workflow cho mọi người đóng góp bên ngoài; token mặc định chỉ đọc; cho phép Actions tạo PR. **→ hiện token mặc định đang là `write`** **→ đã bật duyệt cho mọi người ngoài; token mặc định vẫn `write`, cần đổi sang read**
- [ ] Chạy `preflight`, rồi `stage-3-publish` với `dry_run`.
- [ ] Sau vài lần chạy, xem Billing: compute tính tiền phải bằng $0.
- [x] Lưu ý: repo public không hoạt động 60 ngày thì cron tự tắt. **→ không còn áp dụng từ 2026-12-29: hẹn giờ chuyển sang Cloudflare, repo không còn `schedule`**

## Hai repo còn lại

Mỗi repo cần tự quyết định public hay private và đi qua giai đoạn 1, 2, 4. Repo public không trừ vào hạn mức; repo private vẫn dùng chung $12.

## Nhật ký

| Ngày | Việc |
|---|---|
| 2026-12-23 | Lập kế hoạch |
| 2026-12-23 | Chốt Q1–Q5 (Q1: đổi repo hiện tại). Quét lịch sử git |
| 2026-12-23 | Xong giai đoạn 0; phần lớn giai đoạn 1 và 2 trên máy. Chưa commit, chưa chạy thử trên runner. Giai đoạn 3 chờ `gh` đăng nhập |
| 2026-12-23 | Chủ kênh push nhánh và đăng nhập `gh`. Xong rà log, PR, artifact |
| 2026-12-23 | PR #5 đã merge vào `main`. Người có quyền chạy workflow: chỉ `ncptuan` (không có collaborator, deploy key). Chưa chạy `preflight`, `dry_run` |
| 2026-12-23 | `preflight` (giai đoạn 3, PS-06, gọi thật Vbee và Claude) đạt. `stage-3-publish` dry_run lỗi ở preflight vì lỗi có sẵn (đọc sai đường dẫn status khi chạy thử); sửa trên nhánh `fix/preflight-dryrun`, chờ merge rồi chạy lại |
| 2026-12-23 | Bản sửa preflight đã vào `main` (7cdb5a5). `stage-3-publish` dry_run đạt; đã đóng PR #6 và xoá nhánh chạy thử. Chờ chủ kênh xác nhận để chuyển public |
| 2026-12-23 | Chuyển public. Còn: token mặc định read, chạy lại preflight và dry_run, kiểm Billing |
