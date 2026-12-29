# historical-timer: hẹn giờ chạy giai đoạn 1

Rạng sáng thứ 2 hàng tuần, Cloudflare gọi GitHub chạy `stage-1-script`, rồi nhắn kết quả vào điện thoại. Máy Mac tắt vẫn chạy. Lý do không dùng lịch của GitHub: nó trễ nhiều giờ (xem mục 2026-12-29 trong [planning.md](../../docs/auto_workflow_planning/planning.md)).

| Giờ Việt Nam, thứ 2 | Việc | Chữ trong nhật ký |
|---|---|---|
| 00:17 | Chưa có lượt nào thì gọi GitHub chạy | `started` |
| 00:32 | Có lượt rồi thì thôi, chưa có thì gọi lại | `already-running` hoặc `started` |
| 00:47 | Không gọi nữa, chỉ nhắn tin | `reported` |

- "Lượt" là mọi lượt `stage-1-script` bấm chạy trên `main` từ 00:00, kể cả lượt bạn tự bấm.
- Lượt chạy bị lỗi thì không tự chạy lại, vì tốn token.
- Tập trước chưa merge đủ PR thì GitHub vẫn được gọi, nhưng lượt đó bỏ qua êm và không làm tập mới. Tin nhắn vẫn báo "đã chạy"; mở link để biết.

## Cài đặt (làm một lần)

1. **Push thay đổi lên `main` trước.** Worker gửi ô `cron_run`; workflow trên GitHub chưa có ô này thì trả lỗi 422. Push xong thì lịch cũ của GitHub cũng hết hiệu lực, nên cài tiếp trước đêm chủ nhật.
2. **Tạo khoá GitHub:** Settings → Developer settings → Fine-grained tokens. Chỉ chọn repo `ai-historical-video`, quyền **Actions: Read and write**. Ghi ngày hết hạn vào lịch của bạn.
3. **Chỗ nhận tin:** dùng lại chủ đề ntfy của kênh podcast được, tin của kênh này bắt đầu bằng "Kênh đồng hồ".
4. **Đưa bản chạy thử lên.** Thay `3` bằng giờ UTC sắp tới (giờ Việt Nam trừ 7), chừa ít nhất 15 phút trước phút 17:

   ```
   cd ~/Documents/Work/github/ai-historical-video/working-space/tools/timer
   npx wrangler login
   npx wrangler deploy --var DRY_RUN:1 --triggers "17,32,47 3 * * *"
   npx wrangler secret put GITHUB_TOKEN
   npx wrangler secret put ALERT_URL
   ```
5. **Xem:** phút 17 có một lượt chạy thử (PS-99, không gọi Claude), phút 32 không có lượt thứ hai, phút 47 có tin nhắn.
6. **Đưa bản thật lên:** `npx wrangler deploy`. Đừng quên: bản thử chạy mỗi ngày và không làm tập mới.
7. **Dọn:** đóng PR `[DRY-RUN]`, đừng merge, xoá nhánh `dryrun-ps-99/stage-1-script`. Xoá biến `AUTO_CRON` trên GitHub, giờ không còn tác dụng.

Repo này công khai: **không ghi `GITHUB_TOKEN` và `ALERT_URL` vào file nào, không gửi vào chat.** `ALERT_URL` có dạng `https://ntfy.sh/<tên chủ đề>`; ai biết tên chủ đề đều đọc được tin.

## Dùng hàng ngày

Các lệnh chạy trong thư mục này.

| Muốn | Làm |
|---|---|
| Xem nhật ký trực tiếp | `npx wrangler tail` |
| Tạm dừng | Đổi thành `"crons": []` trong `wrangler.jsonc`, rồi `npx wrangler deploy`. Đừng xoá hẳn dòng `crons`, lịch cũ sẽ còn |
| Đổi giờ | Sửa `crons` và lịch trong `test_worker.mjs`, rồi deploy |
| Thay khoá | `npx wrangler secret put GITHUB_TOKEN` (hoặc `ALERT_URL`) |
| Chạy test, không gọi mạng | `node --test test_worker.mjs` |
| Cần tập ngay | GitHub → Actions → `stage-1-script` → Run workflow, bỏ tick `dry_run` |

- Lịch tính theo **giờ UTC**: 17:17 chủ nhật UTC là 00:17 thứ 2 ở Việt Nam. Viết `SUN`, đừng viết số: Cloudflare đếm `1` là Chủ nhật, GitHub đếm `0`.
- Đổi giờ thì giữ ba mốc phút trong cùng một giờ, chỉ mốc cuối từ phút 45 trở đi (đó là mốc nhắn tin).
- Push lên GitHub không cập nhật Cloudflare. Sửa file xong phải deploy. Sửa trên trang web Cloudflare sẽ bị lần deploy sau ghi đè.

## Khi có lỗi

| Thấy | Cách sửa |
|---|---|
| `Could not detect a directory containing static files` | Đứng sai thư mục, `cd` vào thư mục này |
| `GitHub trả lỗi 401` | Khoá sai hoặc hết hạn: tạo khoá mới, nạp lại |
| `GitHub trả lỗi 403` hoặc `404` | Khoá thiếu quyền Actions, hoặc chưa chọn repo này |
| `GitHub trả lỗi 422` | Ô `dry_run` hoặc `cron_run` trên `main` không khớp `worker.js` |
| `đã gọi nhưng GitHub không tạo lượt chạy nào` | Xem [githubstatus.com](https://www.githubstatus.com), rồi chạy tay |
| Không có tin nào | Xem Cloudflare → Workers & Pages → `historical-timer`: Trigger events, Observability; kiểm `ALERT_URL` |
