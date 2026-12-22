# Có nên fork lemo-opuscar không? (giải thích để bạn tìm hiểu rồi quyết định)

Ngày lập: 2026-12-18. Trạng thái (2026-12-22): **đã chọn phương án D (repo riêng tư), đã đẩy bản sao và đổi `lemo.pin`; còn cấp token cho runner** (xem mục "Kết quả đã làm"). Các điểm về GitHub và giấy phép dưới đây là hiểu biết chung, chưa kiểm chứng kỹ cho trường hợp của bạn.

Thuộc kế hoạch tự động hoá: [auto_workflow_planning/planning.md](auto_workflow_planning/planning.md).

## Vấn đề đang cần giải quyết

Công cụ render video của bạn gọi dự án `lemo-opuscar` của người khác, nằm ở `https://github.com/lemomo-ai/lemo-opuscar`. Repo của bạn không chứa nó. Mỗi tuần, server sẽ tải nó từ GitHub về rồi mới render được.

Chúng ta đã chọn **ghim** một phiên bản cụ thể: mã commit `439b98af08b04400f8fd8a8dd19cd773c0c96532` (trong file `working-space/tools/ci/lemo.pin`). Ghim giúp tuần nào cũng render bằng đúng một bản, không bị đổi ngầm khi tác giả cập nhật.

**Rủi ro còn lại:** bản ghim vẫn nằm trong repo của người khác. Nếu tác giả xoá repo, đổi tên, đặt thành riêng tư, hoặc viết lại lịch sử (làm commit đó biến mất), thì server không tải được nó nữa. Khi đó tuần đó không render được, và nếu tác giả đã xoá thì bạn cũng không lấy lại được đúng bản đó (trừ khi còn bản trên máy bạn, hiện vẫn còn ở `~/lemo-opuscar`).

Khả năng xảy ra: thấp nhưng không bằng 0 (đây là dự án đang hoạt động). Hậu quả nếu xảy ra: workflow hỏng, bạn phải xử lý lúc đó.

## "Fork" là gì

Fork là một bản sao của repo của người khác, nằm trong tài khoản GitHub của bạn. Bản sao này của bạn, tác giả gốc không xoá được. Sau đó bạn ghim vào bản sao của bạn thay vì bản gốc.

## Các lựa chọn

| | Làm gì | Ưu | Nhược |
|---|---|---|---|
| **A. Không làm gì thêm** | Giữ ghim vào repo gốc | Không tốn công | Còn rủi ro ở trên |
| **B. Fork** | Fork về tài khoản bạn (`ncptuan`), đổi địa chỉ trong `lemo.pin` sang bản fork | Chắc chắn còn bản; dễ cập nhật về sau nếu muốn | Xem mục "Lưu ý về giấy phép" |
| **C. Sao lưu một bản nén lên R2** | Nén đúng commit ghim thành một file, để ở R2 (`_shared/`); script cài ưu tiên tải từ GitHub, không được thì lấy file này | Không đụng tới vấn đề công khai hay giấy phép; dùng R2 đã định dùng | Phải viết thêm một bước dự phòng trong `setup-env.sh` |
| **D. Sao chép vào repo riêng của bạn** | Tạo một repo **riêng tư** của bạn, đẩy bản sao lịch sử vào | Hơi giống fork nhưng riêng tư | Runner phải có quyền đọc repo riêng đó (cần thêm khoá hoặc token trong Secrets) |

## Lưu ý về giấy phép (quan trọng, cần bạn tự đọc)

Mình đã đọc file `LICENSE` của `lemo-opuscar`. Tóm tắt, không phải tư vấn pháp lý:
- **Code** (thư mục `core/`, `tools/`...) theo giấy phép **MIT**: cho phép sao chép và dùng, kể cả thương mại.
- **Tài liệu** (các file `.md`) theo **CC BY-NC 4.0** (chỉ phi thương mại). Có thêm một quyền bổ sung cho phép dùng tài liệu để **làm phim của bạn**, nhưng quyền này **không bao gồm việc chia sẻ tài liệu cho người khác**.
- Phim bạn làm ra là của bạn, kể cả thương mại.

Vì vậy một **bản fork công khai** có thể bị xem là chia sẻ lại tài liệu (phần `.md`) ra công khai, và đó là điều giấy phép không cho phép rõ ràng. Fork của repo công khai trên GitHub mặc định là công khai (mình chưa kiểm chứng việc chuyển nó sang riêng tư). Vì thế:
- Lựa chọn **C** (bản nén riêng ở R2 của bạn) hoặc **D** (repo riêng tư) ít vướng vấn đề này hơn.
- Nếu bạn vẫn muốn fork công khai, nên hỏi tác giả (`lemomo.studio@gmail.com` có trong `LICENSE`) hoặc đọc kỹ giấy phép trước.

## Kết quả đã làm (2026-12-22)

Chủ kênh chọn **D**: repo riêng tư `https://github.com/ncptuan/lemo-opuscar` (không chọn fork công khai vì giấy phép phần `.md`).

- [x] Tạo repo riêng tư, đẩy đúng commit ghim `439b98a` vào nhánh `pinned` (từ bản clone lại repo gốc, vì thư mục cũ `~/lemo-opuscar` đã mất; commit vẫn lấy được từ repo gốc). Đã xem trên GitHub: 151 commit, `439b98a` là commit mới nhất của nhánh.
- [x] Đổi `LEMO_REPO` trong `working-space/tools/ci/lemo.pin` sang repo riêng. `LEMO_SHA` giữ nguyên.
- [x] `setup-env.sh` dùng biến `LEMO_TOKEN` (nếu có) khi clone, gửi qua header, không đưa token vào URL. Không có `LEMO_TOKEN` thì git chạy như cũ (máy có SSH hoặc đăng nhập sẵn).
- [x] Chủ kênh tạo fine-grained token (chỉ repo `ncptuan/lemo-opuscar`, Contents: Read-only) và lưu thành secret `LEMO_TOKEN` (2026-12-22).
- [x] Workflow truyền `LEMO_TOKEN` cho `setup-env.sh`: `env-test.yml`, `render-test.yml` (qua `env`), và `setup-stage2/action.yml` (qua input `lemo-token`; composite action không đọc được secrets, nên 6 job trong `stage-2-video.yml` và `stage-3-publish.yml` có `lemo` đều truyền `lemo-token: ${{ secrets.LEMO_TOKEN }}`). Token **không hết hạn** (chủ kênh chọn), chỉ đọc một repo. Nếu nghi lộ token: xoá ở GitHub → Settings → Developer settings, tạo cái mới và cập nhật secret.
- [x] Chạy lại `env-test` (1m40s) và `render-test` (4m20s): cả hai đạt, runner clone được repo riêng qua `LEMO_TOKEN` (chủ kênh xác nhận 2026-12-22).

Cập nhật bản ghim về sau: `git pull origin main` ở bản clone, `git push mirror <SHA mới>:refs/heads/pinned` **trước**, rồi mới đổi `LEMO_SHA`.

## Mình khuyến nghị (ý kiến ban đầu, trước khi chọn)

Chọn **C** (bản nén dự phòng lên R2), vì:
- không đụng đến vấn đề giấy phép tài liệu;
- dùng R2 mà ta đã định dùng (không cần khoá mới);
- xử lý đúng rủi ro duy nhất (repo gốc biến mất).

Nếu bạn muốn yên tâm hơn nữa, có thể làm cả **A** (giữ nguyên) lẫn **C** làm dự phòng. Nên làm sau khi tạo xong R2.

## Việc bạn có thể tự tìm hiểu trước khi quyết định

1. Đọc `~/lemo-opuscar/LICENSE`, đoạn "WHICH LICENCE APPLIES" và "ADDITIONAL PERMISSION FOR THE DOCS".
2. Với GitHub: một fork của repo công khai có đặt riêng tư được không (hiện chưa chắc, cần tra).
3. Chọn A, B, C hay D.

## Việc mình làm khi bạn chọn

- **A:** không cần làm gì.
- **B hoặc D:** bạn tạo fork hoặc repo, mình đổi `LEMO_REPO` trong `working-space/tools/ci/lemo.pin` và hướng dẫn cấp quyền cho runner nếu là repo riêng.
- **C:** mình thêm vào `setup-env.sh` bước dự phòng (tải file nén từ R2 khi GitHub không tải được) và hướng dẫn cách tạo và tải file nén lên R2.

### Sửa sau khi xem commit 65a9bb6 (2026-12-22)

`setup-env.sh`: bước `git checkout --detach FETCH_HEAD` trước đây chạy không kèm token. Vì clone dùng `--filter=blob:none`, checkout còn phải tải nội dung file từ repo riêng tư, nên sẽ bị từ chối khi không có đăng nhập sẵn (trên runner). Đã đổi sang `lemo_git`. Chưa thử trên GitHub: chạy `env-test` để xác nhận.
