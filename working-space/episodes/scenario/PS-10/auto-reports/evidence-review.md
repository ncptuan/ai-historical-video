# Báo cáo của Claude: bước evidence-review (RESULT kind=ok turns=220 cost_usd=2.9009409 secs=2075)

Đã review xong evidence PS-10. Bảng giờ có 126 ảnh, và `check_evidence.py` báo đạt. Tôi dừng ở bước này.

**Đã kiểm**
- Đã mở cả 122 ảnh cũ.
- Câu trích ở các dòng `chữ` cũ (e01–e93) đều khớp nguồn. Riêng e46 và e47 (bản án đã rút) lần này đã mở được qua bản lưu Wayback ngày 27.1.2024 và khớp.
- Giấy phép của các tệp Wikimedia Commons khớp bảng.
- Không nguồn nào cần cho một dòng trong bảng còn bị chặn.

**Đã sửa**
- **Thêm e123–e126:** bốn đoạn cắt từ một tin bán của chính BeckerTime (bản lưu 21.1.2021). Hãng tự ghi kim cương gắn thêm, vành bezel và dây không phải của Rolex, mặt số làm lại. Đây **không phải** một trong hai chiếc Rolex mua.
- **Bỏ claim** ở e111, e116, e117, e121 (toà nhà, chân dung, quảng cáo), vì ảnh không chứng minh nội dung phán quyết.
- **e74:** ghi chú cũ nói sai người phát biểu. Câu này là của BeckerTime dẫn lại con số của Rolex.
- **e104:** nâng rủi ro lên trung bình, vì ảnh trông như chụp lại một trang in. Tôi chưa xác minh được điều này.

**Còn thiếu ảnh** (các claim liên quan vẫn có ảnh chữ)
- Carolyn Becker, Tracy Olivares, Lisa Silvey.
- Hai chiếc đồng hồ Rolex mua để điều tra: phụ lục đơn kiện không lấy được.
- Cơ sở BeckerTime ở Texas.
- Ảnh đủ lớn của một chiếc BeckerTime đã độ.
- Mặt đáy khắc "CUSTOMIZED BY BECKERTIME".

Ảnh đồng hồ đạt mức 8–10 của R12.7. Các đường đã thử và lý do thiếu nằm trong `gaps.md`.

**Chủ kênh quyết**
- **Ảnh và trích của BeckerTime** (e03, e65, e66, e122–e126): không ghi giấy phép, rủi ro trung bình.
- **e119 (Willett ở cuộc tuần hành chính trị 2012):** tôi khuyên không dùng.
- **e118 (390x488) và e117 (615x638):** nhỏ, chỉ nên đặt làm ảnh nhỏ trên bàn.
- **Một ảnh tôi cố ý không lưu:** ảnh sản phẩm rất nét trên tin bán M732089MT. Tiêu đề trùng chiếc thứ hai Rolex mua nhưng giá và mặt số khác, nên người xem dễ tưởng là chiếc trong vụ.

**Chưa kiểm chứng, cần nhớ khi viết**
- c22 là chỗ hai bên nói khác nhau (tranh cãi).
- c49 và c50 dựa vào bản chép lời tự động, chưa ai nghe lại ghi âm. Không trích nguyên văn trước khi nghe.
- c37, c47, c54 vẫn là `chưa kiểm chứng`, c36 là lời hai bên đối nhau.

Các file đã sửa:
- `working-space/episodes/evidences/PS-10/evidence.md`
- `working-space/episodes/scenario/PS-10/decision-log.md` (mục 19–23)
- `working-space/episodes/scenario/PS-10/gaps.md`
