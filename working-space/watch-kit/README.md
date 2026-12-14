# Watch kit: bộ khung vẽ đồng hồ minh hoạ

Cách chuẩn của kênh để vẽ mỗi chiếc đồng hồ trong video. Mọi mẫu đồng hồ mới làm theo quy trình này.

Trạng thái:
- **Daytona-like**: chủ kênh đã duyệt ở mức "tốt".
- **Submariner-like**: chủ kênh đã duyệt ("ngon rồi"). Dựng trên cùng bộ khung, chỉ thêm kiểu bezel, cọc số, kim và ô ngày. Còn vài chỗ nhỏ chưa chỉnh (xem mục 6).

## 1. Nguyên tắc

1. **Mỗi chi tiết là một file riêng**, để review và sửa từng phần. Một mẫu đồng hồ = tối đa 11 file linh kiện + 1 file ghép. Mẫu không có linh kiện nào (ví dụ không có subdial) thì file đó không được tạo, số thứ tự giữ nguyên.
2. **Mỗi mẫu là một file tham số** (`models/<tên>.json`). Đổi mẫu = đổi tham số, không viết lại code vẽ. Chỉ sửa code vẽ khi mẫu mới có hình dạng mà tham số không tả được, và khi đó ghi vào mục 6.
3. **Đối chiếu ảnh thật.** Mỗi mẫu có thư mục `reference/<tên>/` chứa ảnh tham chiếu và `SOURCES.md` (nguồn, giấy phép). Ảnh chỉ để nghiên cứu hình dáng, không đưa vào video.
4. **Không vẽ logo, không vẽ tên hãng hay tên dòng** (chủ kênh quyết định để tránh vi phạm). Chữ chung của thang đo (ví dụ "UNITS PER HOUR") thì được.
5. **Vẽ lại bằng nét của kênh**, không chép nguyên ảnh. Vẫn phải giữ các nét nhận diện (xem checklist mục 4).
6. Nhân vật và đối tượng chung chung vẽ một bộ dùng lại, không vẽ riêng cho từng video.

## 2. Cấu trúc

```text
watch-kit/
├── watch_gen.py            # bộ sinh: đọc tham số, ghi từng linh kiện SVG
├── render.sh               # sinh SVG rồi render PNG (Chrome headless, macOS)
├── models/<tên>.json       # tham số của từng mẫu
├── reference/<tên>/        # ảnh tham chiếu + SOURCES.md
└── out/<tên>/
    ├── parts/NN_<linh kiện>.svg   # từng linh kiện, cùng canvas, chồng lên nhau được
    ├── watch.svg                  # bản ghép
    └── watch.png                  # ảnh xem nhanh
```

Canvas 1000×1500, tâm mặt đồng hồ ở (500, 750), nhìn thẳng mặt trước. Chỉ dùng thư viện chuẩn của Python.

Chạy: `./render.sh daytona`

## 3. Mười một linh kiện (thứ tự xếp lớp từ dưới lên)

| # | File | Gồm | Tham số chính |
|---|---|---|---|
| 01 | `bracelet` | Dây (hiện là bracelet 3 mắt) | `bracelet_w` |
| 02 | `lugs` | 4 càng, một hình lật ra 4 góc | `case_r`, `bracelet_w` |
| 03 | `case` | Thân vỏ | `case_r` |
| 04 | `crown_pushers` | Núm vặn có chặn, 2 nút bấm vặn khía | `case_r` |
| 05 | `bezel` | Vòng bezel | `bezel_type`, `bezel_ceramic`, `bezel_ink`, `tachy_numerals` |
| 06 | `dial` | Mặt số, vạch phút | `dial_r`, `dial_hi`, `dial_lo`, `ink` |
| 07 | `date_window` | Ô ngày và kính lúp (chỉ khi có) | `date` |
| 08 | `indices` | Cọc số | `indices_type`, `dial_r` |
| 09 | `subdials` | Các subdial và kim phụ (chỉ khi có) | `sub_r`, `subs` |
| 10 | `hands` | Kim giờ, kim phút, kim giây/chronograph | `hands_type`, `hands_pose` |
| 11 | `glare` | Vệt phản chiếu kính | `dial_r` |

### Tham số chọn kiểu

| Tham số | Giá trị đã có | Dùng cho |
|---|---|---|
| `bezel_type` | `tachy` (mặc định), `dive` | `tachy`: thang tachymeter 400→60. `dive`: bezel lặn 60 phút, viền khía, nền màu, tam giác kèm ngọc ở 12 giờ |
| `indices_type` | `baton` (mặc định), `dive` | `dive`: tam giác ở 12, thanh ở 6 và 9, chấm tròn còn lại, bỏ vị trí 3 giờ khi có ô ngày |
| `hands_type` | `baton` (mặc định), `mercedes` | `mercedes`: kim giờ có vòng tròn và ngôi sao ba nan, kim phút kiếm rộng, kim giây có chấm tròn |
| `pushers` | `true` (mặc định), `false` | `false` cho đồng hồ không có nút chronograph |
| `date` | `true`/`false` | Có ô ngày ở 3 giờ hay không |
| `subs` | danh sách, hoặc `[]` | Mỗi subdial là `[dx, dy, "sec"/"min"/"hr"]` |

Thêm kiểu mới (bezel, cọc, kim) = thêm một hàm vẽ và một giá trị tham số, không đổi các kiểu đã có.

## 4. Quy trình làm một mẫu mới

1. **Tìm ảnh tham chiếu** (Wikimedia Commons là nguồn ưu tiên vì giấy phép rõ). Cần ít nhất: mặt trước toàn cảnh, cận núm và nút bấm, cận càng và dây. Lưu vào `reference/<tên>/`, ghi nguồn và giấy phép vào `SOURCES.md`.
2. **Đo tỉ lệ từ ảnh**, không đoán. Các tỉ lệ đã đo ở Daytona để làm mốc: bán kính mặt số ≈ 0,83 bán kính vỏ (bezel mỏng); bán kính subdial ≈ 0,29 bán kính mặt số; chiều rộng dây ≈ 0,38 đường kính vỏ.
3. **Tạo `models/<tên>.json`** bằng cách sao chép file gần nhất rồi sửa.
4. **Chạy `./render.sh <tên>`** và so ảnh render với ảnh thật.
5. **Review theo từng linh kiện.** Chủ kênh mở từng file trong `out/<tên>/parts/` và chỉ ra linh kiện nào lệch. Sửa đúng linh kiện đó.
6. **Duyệt** khi qua checklist bên dưới.

### Checklist nhận diện (người review điền)

- [ ] Tỉ lệ: bezel dày/mỏng, mặt số to/nhỏ so với vỏ khớp ảnh thật.
- [ ] Càng: dày, ngắn, góc cạnh đúng dòng (không phình tròn).
- [ ] Núm vặn và nút bấm: hình dạng, vị trí (3, 2, 4 giờ) khớp.
- [ ] Bezel: đủ thang chữ và vạch, chiều quay đúng.
- [ ] Cọc số: đúng kiểu (baton, nhọn ngắn, hình chữ nhật…) và đúng vị trí.
- [ ] Kim: đúng kiểu (baton, kiếm, dauphine…).
- [ ] Số subdial, vị trí và chức năng đúng.
- [ ] Không có logo, tên hãng hay tên dòng.

## 5. Bài học từ mẫu Daytona (đừng lặp lại)

- **Bezel thang tachymeter:** góc của số N tính bằng `21600 / N` độ, tính từ 12 giờ theo chiều kim đồng hồ. Công thức này đưa 400 về khoảng 2 giờ và 100 về khoảng 7 giờ, khớp ảnh thật. Đừng chia đều.
- **Bezel đầu tiên làm quá dày**, mặt số quá nhỏ. Dùng tỉ lệ đo từ ảnh.
- **Càng:** các bản đầu bị "bầu". Dùng đa giác góc cạnh, không dùng đường cong.
- **Cọc số:** phần nhọn chỉ chiếm khoảng 20% chiều dài, đầu bo nhẹ. Không làm nhọn như mũi kim.
- **Kim "baton" nghĩa là hai cạnh song song, đầu cắt vuông.** Không phải kim thon nhọn. Hỏi lại chủ kênh nếu tên kiểu kim không rõ nghĩa.
- **Núm vặn và nút bấm** dòng dụng cụ (screw-down) to và có khía; khác nhiều so với núm mảnh của đồng hồ thường.
- Khi chủ kênh nói "chi tiết X không giống", mở file linh kiện X để sửa, đừng sửa lan sang chỗ khác.

## 6. Còn thiếu, chưa làm (ghi lại để mẫu sau cải thiện)

- Bộ khung đã chạy với hai mẫu (Daytona, Submariner) nhưng cả hai cùng kiểu: vỏ tròn, nhìn thẳng, bracelet. Chưa thử vỏ vuông (Cartier Tank), vỏ không tròn, hay dây da.
- Submariner đã duyệt nhưng còn chi tiết nhỏ chưa chỉnh: vòng kim giờ hơi nhỏ, ngôi sao Mercedes chưa đúng kiểu, chấm kim giây trùng thanh ở 6 giờ; chưa có mẫu mặt số xanh hoặc nhiều màu bezel.
- Càng đang là đa giác đơn giản, hơi dài so với ảnh thật.
- Bracelet là các khối chữ nhật bo góc, chưa có chi tiết mắt xích. Chưa có dây da, dây NATO, dây cao su.
- Subdial chưa có số. Chưa có cửa sổ ngày, chưa có lịch.
- Kim và subdial chồng lên nhau ở tư thế 10:10; có thể đổi tư thế qua `hands_pose`.
- Chỉ vẽ **mặt trước, nhìn thẳng**. Góc nghiêng, 3D và cảnh tháo cơ cấu để sau.
- **Chưa tích hợp vào lemo-opuscar.** Hiện bộ khung ra SVG và PNG tĩnh. Việc đưa nó vào style chung của kênh (và xử lý quy tắc "không dùng vật thể hãng thật" của thư viện, xem `DIRECTOR.md` của lemo) cần quyết định sau khi chốt style.

## 7. Pháp lý (chủ kênh cần tự xác minh)

- Vẽ lại từ ảnh có thể vẫn bị coi là tác phẩm phái sinh; chưa có kết luận pháp lý ở đây.
- Logo là nhãn hiệu, nên bộ khung không vẽ logo. Hình dáng đồng hồ nổi tiếng cũng có thể được bảo hộ ở một số nơi.
- Ảnh tham chiếu mang giấy phép CC BY-SA, dùng để nghiên cứu, không phân phối lại trong sản phẩm.

## 8. Nhật ký

| Ngày | Việc | Kết quả |
|---|---|---|
| 2026-12-14 | Dựng khung và mẫu Daytona-like | Duyệt sau 3 vòng sửa (càng, bezel, cọc số, kim) |
| 2026-12-14 | Thêm mẫu Submariner-like, thêm kiểu bezel/cọc/kim/ô ngày | Duyệt ngay vòng đầu |
