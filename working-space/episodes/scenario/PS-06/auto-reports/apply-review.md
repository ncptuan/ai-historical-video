# Báo cáo của Claude: bước apply-review (RESULT kind=ok turns=26 cost_usd=0.5528736 secs=106)

Mình đã áp xong các sửa vào cả ba chương và đã ghi vào `decision-log.md`. Mình chưa chạy lại `script-check.md` (xem mục cuối).

## Sửa đã vào, theo đúng review
- **Ch1**
  - Dòng 4: thay "hai ba năm" bằng "đến cuối năm 2012", Nivarox "đến cuối năm 2014".
  - Dòng 5: câu mở điều tra nay có luôn "quyết định đầu tiên", để "quyết định tháng sáu" ở dòng 6 có chỗ bám.
  - Dòng 7: tách thành hai đoạn, bỏ ý "bán lại không sửa", đổi "Nên…" thành "Theo mình, ETA giảm giao là đánh thẳng vào Sellita".
  - Dòng 8: thêm câu "Hai năm sau, Swatch đưa ra một thoả thuận…" trước ngày 8.7.2013.
  - Dòng 12 và 13: "thống lĩnh/lạm dụng" thành "đứng đầu áp đảo… dùng vị thế đó để ép người khác".
- **Ch2**
  - Dòng 4: COMCO nói xét lại nếu thị trường "khác hẳn dự kiến". "Theo báo swissinfo" chỉ còn gắn với chỗ đệm cho hãng nhỏ.
  - Dòng 7: câu Swatch xin sửa gì được viết lại.
  - Dòng 8: bỏ "Đó là lời của hãng", chỉ giữ hedge ở dòng 10.
  - Dòng 10: rút gọn.
- **Ch3**
  - Dòng 4: viết lại gọn.
  - Dòng 9: "bí mật kinh doanh".
  - Dòng 12: Nivarox có "dấu hiệu vi phạm nhẹ nhưng không xin mở điều tra vì không tương xứng". Mốc chuyển thành "từ sau ngày đó đến lúc mình làm tập này".

## Sửa đã đổi lời, và lý do
- Ch1 dòng 9: review xin "khoảng chín mươi". Mình giữ "85–95%" vì research (c06) ghi như vậy. Honesty thắng. Mẫu số "2009–2011" đã bỏ khỏi lời.
- Ch1 dòng 8: bỏ "nhanh hơn" khỏi câu review gợi ý, vì nguồn không nói nhanh hơn cái gì.
- Ch3 dòng 4: "bảo lưu quyền kiện" thành "đang cân nhắc kiện", bám nguồn.

## Số chữ (wc, gồm tag)
- Ch1: 835, tăng từ 818. Khoảng 800 chữ lời, sát trần. Nếu vòng sau thấy nặng, cắt ý Louis Erard (dòng 6).
- Ch2: 584.
- Ch3: 703.
- Tổng: 2122.

## Phiên âm thêm vào `pronounce.json` (cần chủ kênh nghe lại)
- COMCO: Kô-mê-cô.
- Nivarox: Ni-va-rốc.
- Sellita: Xê-li-ta.
- Louis: Lu-i.
- Erard: E-ra.
- Frédérique: Phrê-đê-rích.
- Constant: Công-xtăng.
- Nick: Níc.
- Heinemann: Hai-nơ-man.
- Andreas: An-đrê-át.
- Tudor: Tiu-đo.
- swissinfo: Xuýt-xơ-in-phô.
- Group: Gờ-rúp.

Các mục cũ không đổi. JSON đã nạp lại, hợp lệ.

## Khoảng trống research
- Không có khoảng trống mới, nên không thêm dòng vào `gaps.md`.
- Mục "Cần nguyên liệu" của cả ba chương là "Không có". Ch2 vẫn thiếu người để bám, đó là điểm yếu giữ nhịp ở 7, không phải thiếu chữ.
- Phần nhìn: `script-trace.md` chưa gán ảnh e56–e66. Việc đó thuộc `channel-evidence-review`.
- e59 (ảnh tủ Louis Erard) vẫn chưa xác minh giấy phép.

## Cần biết
- Các sửa vừa vào là những mục vòng review sau sẽ kiểm là đã đóng.
- Kịch bản đã đổi đáng kể, nên `script-check.md` của cả ba chương đã cũ. Skill này không tự viết lại nó. Cần một agent khác chạy lại trước G1.
- Mình không dựng audio, không dịch, không đụng `chapters.json`.
