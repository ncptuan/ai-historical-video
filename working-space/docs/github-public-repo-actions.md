# Chuyển repo sang public thì GitHub Actions có miễn phí hết không?

Kiểm tra ngày 2026-12-23.

## Kết luận

Đúng một phần. Số phút chạy trên runner tiêu chuẩn do GitHub cung cấp là miễn phí với repo public. Không phải mọi thứ đều miễn phí.

## Theo tài liệu GitHub

- Miễn phí: runner tiêu chuẩn (ví dụ `ubuntu-latest`) trong repo public; self-hosted runner.
- Vẫn tính tiền: larger runner, kể cả repo public.
- Cache: 10 GB mỗi repo, vượt thì tính phí.
- Artifact: gói Free có 500 MB (chung với Packages). Tài liệu không nói rõ repo public có được miễn mức này không. Chưa kiểm chứng.
- Giới hạn vẫn áp dụng: mỗi job tối đa 6 giờ; 20 job chạy cùng lúc (gói Free).
- Repo public không có hoạt động trong 60 ngày thì workflow hẹn giờ (`schedule`) tự tắt.

Nguồn:
- https://docs.github.com/en/billing/concepts/product-billing/github-actions
- https://docs.github.com/en/actions/reference/limits
- https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows

## Với repo này

- Repo đang private (gọi API không đăng nhập trả về 404).
- Các workflow đã xem đều dùng `ubuntu-latest`, nên phút chạy sẽ miễn phí nếu public.
- Không miễn phí theo: hạn mức Claude (`CLAUDE_CODE_OAUTH_TOKEN`), Vbee, Cloudflare R2.

## Rủi ro khi public

- Lộ toàn bộ mã, kịch bản, research, skill, luật kênh và lịch sử commit.
- Email cá nhân nằm trong thông tin tác giả commit.
- Ảnh trong `working-space/episodes/evidences` thành bản đăng lại công khai; cần xem bản quyền.
- Log và artifact của workflow người khác xem/tải được, gồm voice và video chưa phát hành (giữ 7 ngày).
- Secrets không bị hiện ra. Workflow chạy từ PR của fork không được cấp secrets. Đã rà nhanh lịch sử git theo vài mẫu token (Anthropic, GitHub, JWT) và tên file `.env`: không thấy. Đây không phải quét đầy đủ (chưa quét khoá R2, Vbee).

## Phương án

1. Giữ private, theo dõi số phút dùng ở Settings > Billing (khuyến nghị nếu chưa vượt hạn mức).
2. Self-hosted runner trên máy Mac: không tính phí phút, repo vẫn private.
3. Public: nên tạo repo mới sạch lịch sử, bỏ ảnh evidence và kịch bản chưa phát hành.

## Cập nhật 2026-12-23

Sau khi xem trang Billing, chủ kênh quyết định hướng tới chuyển sang public. Kế hoạch theo dõi: [public_repo_planning/plan.md](public_repo_planning/plan.md). Mục "Phương án" ở trên không còn là khuyến nghị hiện tại.
