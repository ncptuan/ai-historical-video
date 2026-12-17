# Review kế hoạch dựng — PS-02 chương 01

Reviewer: agent thứ hai (R11.1), 2026-12-17. Vòng 1.

## Kết luận

Plan cũ **chưa dùng được**: `chapters.json` ở schema cũ (thiếu `at` của ảnh rơi, `desk`, `clear` dạng object, `sfx` dạng `{sound, at}`, `start` của nét, `gloss`), nên `check_plan.py` còn không chạy nổi (KeyError). Giọng và kịch bản không lệch: 31 file `s_001..s_031` khớp văn bản kịch bản (chỉ khác cách viết tên riêng cho TTS), tổng 130,21 s khớp `voice.mp3` 130,23 s, không audio nào stale.

Mình đã làm theo 4 câu trả lời của chủ kênh, nâng schema, dựng lại `plan.md` từ JSON. Còn 2 mục mở (A1, A2).

## A. Chủ kênh quyết

**A1. e16 (áp phích Wismut "freiwillig"), câu 16 — chủ kênh chọn (a); chờ chốt lời.** Chủ kênh muốn khai thác chỗ lệch. Mình nghĩ đúng hướng, nhưng bằng hình thì chưa đủ: áp phích không có năm; nếu chỉ gạch "freiwillig" dưới lời "bị bắt đi lao động cưỡng bức", người xem sẽ đọc thành "Lange nói dối", mà không nguồn nào nói vậy (R2: ảnh nói nhiều hơn câu). Để khai thác trung thực cần một câu lời và một claim có nguồn. Tìm nhanh cho thấy có nguồn sử học: lệnh Hội đồng Kiểm soát (17.1.1946) buộc các sở lao động Sachsen điều người về Aue, và Wismut vừa tuyển "tự nguyện" vừa điều động bắt buộc (bpb/APuZ của Rainer Karlsch, "Ein Staat im Staate: der Uranbergbau der Wismut AG in Sachsen und Thüringen"; Der Anschnitt 2-3/1998, Schiffner). Sau khi chủ kênh chọn (a), mình đã mở bài bpb/APuZ: có đúng ba ý dùng được. (1) Wismut mở chiến dịch tuyển với lời hứa lương cao, khẩu phần thêm; (2) "khi nhu cầu nhân lực tăng và tuyển không đủ, các biện pháp cưỡng bức tăng lên", căn cứ pháp lý là lệnh số 3 của Hội đồng Kiểm soát 17.1.1946, đỉnh điểm mùa hè 1947; (3) tháng 10.1947 SMAD phải yêu cầu các sở lao động hạn chế điều người bắt buộc. Lưu ý: nguồn nói đỉnh điểm là 1947, Lange chạy tháng 11.1948, nên câu mới không được nói thành "điều đó xác nhận lời Lange". Mình không sửa research (cần claim mới) và không đổi kịch bản. Lời đề xuất cập nhật theo nguồn đã mở, đặt sau câu 16: *"Áp phích tuyển thợ cho Wismut thì ghi chữ 'tự nguyện'. Nhưng theo một nghiên cứu sử học, khi tuyển không đủ người, họ đã dùng cả ép buộc, nhiều nhất vào năm một nghìn chín trăm bốn mươi bảy."* Mình chưa ghi vào kịch bản vì chủ kênh chưa chốt lời; chốt xong thì mình thêm câu, đánh số lại, đặt `audio.stale` và báo file cần render lại. Phương án: (a) thêm câu như trên, mình gạch "freiwillig" kèm chú thích "tự nguyện" ngay chỗ lời nói tới; (b) giữ e16 nền, không pick (hiện tại, không khai thác); (c) bỏ e16, vì e33 đã là trang chứng minh lời Lange. **Khuyến nghị (a)**, vì biến một điểm yếu thành điểm hay và vẫn đúng R2. Hiện plan để (b), flag `rủi ro` vẫn mở.

**A2. `script-trace.md` cũ hơn script (30 hàng / 31 câu) — chủ kênh đồng ý, đã căn lại.** `check_plan.py` chưa thoát 0 chỉ vì điều này. Hàng 5.1 không còn câu nào; câu 14, 15 chưa có hàng riêng; evidence của câu 6–7, 10–16, 21, 24–25, 28 (e32–e34) chưa ghi. Trace thuộc người viết kịch bản nên mình chỉ sửa khi chủ kênh đồng ý: căn lại theo câu, giữ nguyên claim id và kind.

**Đã quyết (giữ để theo dõi):**
- Chuỗi 42 s không ảnh: chủ kênh yêu cầu tìm thêm. Đã thu e32, e33, e34 (xem mục B).
- Link e30→e02: chủ kênh chưa biết, uỷ mình chọn. **Mình chọn bỏ link ở câu 2, chuyển xuống câu 28.** Lý do: câu 2 là mồi, kết thúc bằng câu hỏi "chuyện gì đã xảy ra?"; nối "Lange → GUB" trước khi lời nói tới GUB làm lộ đáp án, và nét nối 2 chiếc đồng hồ khác năm (1902 và 1958, đều minh hoạ) dễ bị đọc là cùng một chiếc. Hai ảnh đứng cạnh nhau ở câu 2 vẫn cho thấy hai tên khác nhau mà không nói thay. Ở câu 28 ("tên Lange thì biến khỏi mặt số") e30 rơi lại, nét nối e30→e02 đúng lúc lời nói tới; bàn lên 7 ảnh (chồng).
- "Theo mình" ở câu 18, 19: chủ kênh không thêm; mình **đồng ý**. Câu 17 đã khung "Bây giờ bạn là Walter Lange", câu 18 là giả định (có "có thể"), câu 19 là câu hỏi; chèn "theo mình" làm vỡ lối nói ngôi thứ hai và không có nhận định nào để đánh dấu. Nhận định thật là câu 23, đã có "theo mình". Flag ghi quyết định này.

## B. Lỗi của plan (đã sửa)

1. Schema nâng đủ: `lands.at`, `clear {evidence, at, how}`, `desk` theo từng câu, `focus` (danh sách khi nhiều ảnh có nét), `sfx` `{sound, at}`, `marks.start/keyword_est/gloss`, density tính theo số ảnh trên bàn (cũ nói "đầy/chồng" khi bàn chỉ có 3–4 ảnh).
2. Ảnh mới (step 4, không cần hỏi): **e32** (Luxuo: nghỉ phép 7–15.5.1945, sáng 8.5 báo động, câu 6–7), **e33** (Luxuo: tịch thu 4.1948, cha và các chú bị cấm, công đoàn, từ chối, tránh lao động cưỡng bức, chạy đêm 11.1948; câu 10–16, 21), **e34** (Luxuo: cha ở Pforzheim, mất chưa đầy một năm; câu 24–25). Rủi ro trung bình, đọc được ở 9:16, `check_evidence.py` thoát 0. Chuỗi không ảnh dài nhất rút từ ~42 s (câu 6–15) xuống ~26 s (câu 17–23) và ~22 s (câu 10–15, có e33 trên bàn và nét trên ảnh).
3. Không có nguồn cho: c29 (lao động cưỡng bức thời chiến, câu 8–9; chỉ trang sưu tầm không chính thức, nhãn chưa kiểm chứng, nên không chụp); ảnh Glashütte 1945/1948, ảnh Walter Lange; trang WatchTime (câu 20.4.1948 và "tên biến khỏi mặt số") vì bảng cookie phủ mờ ảnh chụp, cần chủ kênh chấp nhận cookie trong cửa sổ Chrome như lần e19.
4. e28 ("đêm cuối của chiến tranh") và e32 ("sáng 8.5") lệch buổi: e28 rời bàn ở câu 6 để không nằm cạnh e32; flag lưu ý ở câu 5, 6.
5. Nét e32/e33/e34 đều là chữ tiếng Anh: thêm `gloss` tiếng Việt cho mọi nét.
6. Câu 7 chọn từ khoá "động" thay "Báo" (từ đầu câu không thể bắt đầu trước 0,15 s trong câu).
7. Camera: bỏ chớp `in`/`ink` ở câu 10–16 và 24–25 (cùng `in`).
8. `voice-parts/s_032.*` (bản trùng s_031, tạo trước bản thu cuối) đã xoá theo lời chủ kênh trong plan cũ; file có trong git nên khôi phục được.
9. Sửa `check_plan.py`: tách câu không cắt ở "A." (khớp `render_voice.py`, sau bước đổi tên riêng), nhận `focus` dạng danh sách (schema cho phép), nhận claim id kiểu "mốc 1845" có trong trace.

## C. Builder còn thiếu

- Nét trên giấy (`ink` groups) chưa có `start` theo word timing; `pen` của nét giấy không nằm trong `sfx` (checker chỉ đếm pen của nét trên ảnh). Render step quyết.
- Câu 21: camera `ink` phải giữ e33 trong khung. Ghi ở chú thích plan.
- Chưa có word timing: mọi `start` là ước lượng, đã kẹp ở đầu câu, nên một vài nét chỉ có biên 0,2–0,3 s (câu 10, 11, 15, 20); cần ASR/alignment trước khi render.

## Chưa kiểm

Không nghe audio (chỉ so văn bản và độ dài file). Không mở kỹ các nguồn Wismut ở A1. Chưa chụp được WatchTime. e33 chụp từ trang Luxuo bản hiện tại; chưa đối chiếu với bản gốc của hãng ([17] press.alange-soehne.com) về từng chữ.

## Tình trạng sau khi sửa

| Mục | Trạng thái |
|---|---|
| A1 e16 | đóng: chủ kênh duyệt lời đề xuất (2026-12-17); thêm 2 câu 01-17, 01-18 sau câu 16, e16 rơi ở câu 17 với nét gạch "freiwillig" (gloss "tự nguyện"); xem mục Vòng 2 |
| A2 trace | đóng: căn lại 31 hàng (bỏ 5.1 cũ, thêm 7.3, 7.4, ghi e32–e34 và e30), giữ claim id và kind |
| Ảnh cho chuỗi 42 s | đóng một phần: e32, e33, e34; c29 không có nguồn |
| Link e30→e02 | đóng: chuyển sang câu 28 (mình chọn, chủ kênh uỷ) |
| "Theo mình" câu 18, 19 | đóng: không thêm |
| B1–B9 | đóng |
| `check_plan.py` | thoát 0 (31 câu, 13 nét, 11 câu có ảnh rơi) |

## Vòng 2 (2026-12-17): thêm câu cho e16

Chủ kênh dùng lời đề xuất. Đã làm:
- `script.vi.txt`: thêm hai câu sau câu 16 (đúng lời đề xuất, hai câu: *Áp phích tuyển thợ cho Wismut thì ghi chữ "tự nguyện".* / *Nhưng theo một nghiên cứu sử học, khi tuyển không đủ người, họ đã dùng cả ép buộc, nhiều nhất vào năm một nghìn chín trăm bốn mươi bảy.*). Chương thành 33 câu; mọi id sau câu 16 tăng 2 (câu "Bây giờ bạn là Walter Lange" từ 01-17 thành 01-19, v.v.).
- `chapters.json`: 01-17 (e16 rơi, nét gạch "freiwillig"), 01-18 (nét giấy: "theo nghiên cứu sử học" đỏ, "Wismut: tuyển + ép buộc (đỉnh 1947)" đen). Desk, density, segments tính lại (segment 2 = 01-10…01-21, 49,2 s; segment 3 = 01-22…01-33, 50,0 s).
- `script-trace.md`: thêm hàng 8.2, 8.3 (claim **c42**), đổi số 8.4–8.6.
- Audio: `s_017.mp3`…`s_031.mp3` cũ đã đổi tên thành `s_019`…`s_033` (nội dung giữ nguyên). **Cần render mới `s_017.mp3` (câu "Áp phích…") và `s_018.mp3` (câu "Nhưng theo một nghiên cứu…")**, rồi nối lại `voice.mp3` (hiện 130,23 s, cũ). Cho tới đó mọi thời điểm từ 01-17 trở đi là ước lượng (dịch +11,84 s; dur câu mới ước 3,0 và 7,8 s). `audio.stale` đặt trên 01-17, 01-18; `timing_note` đã ghi.
- Chờ audio hoàn chỉnh (theo chủ kênh): word timing, và các mốc nét; `check_plan.py` hiện chỉ báo "31 s_*.mp3 cho 33 lines", sẽ hết khi render xong hai file.
- Mở cho người viết/research: ghi **c42** vào research (bpb/APuZ, Karlsch, Zwangsverpflichtungen theo lệnh số 3 của Hội đồng Kiểm soát 17.1.1946, đỉnh mùa hè 1947; SMAD hạn chế 10.1947) và hàng `evidence.md` của e16 (claim c42) trước G-gate. Chưa chụp trang bpb làm ảnh (câu 18 chỉ có nét giấy).
- Lưu ý đã ghi trong flag 01-17: áp phích không có năm; lời chỉ nói về Wismut nói chung, không được hiểu là xác nhận lời Lange (đỉnh ép buộc 1947, Lange chạy 11.1948).
