# Báo cáo của Claude: bước evidence-review (dựng lại từ transcript run 50493266759; 16 lượt, ~$0.23 quy đổi API, 39s)

Tôi đã rà evidence PS-06 và không sửa hàng nào trong `evidence.md`. Tôi chưa thu thêm ảnh nào. Script `check_evidence.py` chưa chạy, vì hệ thống sẽ chạy sau.

**Đã kiểm:**
- Tôi đối chiếu cả 42 hàng (e01–e42) với research: id claim đều có trong research, rủi ro thuộc ba mức, và `ref` ghi trang nguồn.
- Tôi chỉ mở ra xem ba tấm: e20, e29 và e42. Chữ đọc được, claim và file name khớp.
- Các tấm `chữ` còn lại tôi chưa mở lại ảnh hay đối chiếu với nguồn gốc. Tôi dựa vào lần thu ngày 2026-12-19 và các ghi chú sẵn có.
- Số đo ảnh (độ phân giải) tôi chưa lấy được vì lệnh đo bị chặn.

**Claim chưa có ảnh:**
- **c14** (nghĩa vụ assortiments "tạm thời" trong thoả thuận 2013): nguồn là thông cáo admin.ch 2013, trả 403 với script nên không cắt được. Câu này nên được mang bằng một vết cắt văn bản, không phải ảnh chụp.
- **c15** (27.10.2016 COMCO từ chối sửa thoả thuận): bài swissinfo 2016 đã có ở e29 và e31 nhưng chưa cắt câu này. Nên cắt thêm từ bài đó.
- **c25** (hơn 25.000 nhân viên, số 2011): đây là con số, nên dùng vết cắt từ bài swissinfo 24.12.2011. e23 đến e28 cắt từ các bài swissinfo 2011 nhưng chưa có câu này. Claim này không chặn việc viết kịch bản.
- Không có hàng nào thiếu claim.

**Nguồn chưa mở:**
- Thông cáo admin.ch 2013 (403).
- Thông cáo Swatch 18.12.2019 (timeout). Trang Wayback vẫn dùng được cho e42.
- Ba nguồn này đã ghi trong research.

**Chưa kiểm:**
- **e42**: giữ `chưa kiểm` ở 9:16. Ảnh rộng 2200 px nên chữ sẽ nhỏ khi thu về 1080 px. Nên cắt lại hẹp hơn.
- c23 chỉ là lời của Swatch, chưa đối chiếu với hồ sơ COMCO.

**Chọn lọc chủ kênh quyết:**
- Có thu thêm c15 và c25 bằng vết cắt từ bài báo (rủi ro `trung bình`) hay không.
- Có cắt lại e42 hay không.
- e01 chép điều khoản 2013 nằm trong quyết định 2019. Khi cần "văn bản 2013" thì dùng e20.

Tôi đã ghi quyết định này vào `working-space/episodes/scenario/PS-06/decision-log.md`.
