# Spec: dây chuyền sản xuất video lịch sử

> **Phiên bản:** 0.1.0 (nháp, viết trước rule)
> **Dành cho:** chủ kênh và mọi agent (Claude, Grok hoặc model khác) chạy một bước của dây chuyền.
> **Quan hệ với tài liệu khác:** kiến trúc và lý do chọn nằm ở [history-anime-studio-architecture.md](history-anime-studio-architecture.md). File này chỉ định nghĩa **hợp đồng giữa các bước**: đầu vào, đầu ra, định dạng, cổng duyệt, tiêu chí xong. Rule (cách viết, giọng kể, nguồn) sẽ viết sau, sau khi chạy thử một tập thật.

---

## 1. Quyết định đã chốt

| Mục | Giá trị |
|---|---|
| Giọng đọc | **Tiếng Việt**, ElevenLabs, một giọng kể cố định cho cả kênh |
| Phụ đề | **Tiếng Anh**, đốt vào hình, kèm file `.srt` |
| Định dạng chính | 9:16, 1080×1920, 30 fps, âm lượng −14 LUFS |
| Đơn vị dựng | **Chương** 30–60 giây. Một tập = nhiều chương ghép lại |
| Thư viện dựng | lemo-opuscar, ghim commit `439b98a` (26/11/2026), đặt tại `~/lemo-opuscar` |
| Style | Một style cố định cho cả kênh (chưa chốt, demo dùng `stick-explainer`) |
| Bản đồ | **Có thể vẽ**, theo mục 7. Bản đồ có Việt Nam phải có Hoàng Sa và Trường Sa |

**Hệ quả của "giọng Việt, phụ đề Anh"**
- Phụ đề không phải bản chép lại lời đọc mà là **bản dịch**, nên cần một bước dịch và duyệt riêng (mục 4, bước 6).
- Tên riêng trên hình ghi tiếng Việt, lần đầu xuất hiện kèm tên tiếng Anh trong phụ đề (ví dụ "Hoàng Sa (the Paracel Islands)"). Chính sách tên riêng viết trong rule sau.
- Font phụ đề cần hiển thị đủ dấu tiếng Việt cho nhãn trên hình (demo dùng Be Vietnam Pro, OFL).
- Kiểm tra giọng đọc tự động của lemo (`asr_check.py`) **không hỗ trợ tiếng Việt**, nên kiểm tra bằng cách nghe, và đối chiếu phụ đề tiếng Anh với script tiếng Việt.

---

## 2. Vai trò

| Vai | Làm gì | Ai làm |
|---|---|---|
| **Người duyệt** | Chốt kịch bản, xem phim cuối, quyết định những điều spec để mở | Chủ kênh |
| **Biên tập** | Research, kịch bản, dịch phụ đề | Claude (mặc định) |
| **Người dựng** | Viết mã vẽ và âm thanh cho chương, render | **Chưa chốt** (Claude hoặc Grok, xem mục 9) |
| **Người review** | Kiểm tra phim theo checklist mục 6, ghi lỗi | Claude |

Một agent **không** vừa dựng vừa review chính chương đó.

---

## 3. Cấu trúc thư mục một tập

```text
working-space/episodes/<NNN>-<slug>/
├── brief.md            # chủ đề, thời kỳ, góc kể, vì sao người xem quan tâm
├── research.md         # claim + nhãn + nguồn (mục 5)
├── factcheck.md        # kết quả kiểm tra độc lập
├── script.vi.txt       # kịch bản tiếng Việt đã chốt
├── script.en.txt       # bản dịch tiếng Anh (cho phụ đề)
├── chapters.json       # chia chương (mục 5)
├── voice/              # ElevenLabs: tap.mp3, chuong_NN.wav, dur.json
├── chapters/NN/        # project lemo của chương (index.html, mix.py, build.sh, out/)
├── final/              # tap.mp4, tap.en.srt, thumbnail.png
├── publish/            # mô tả YouTube, TikTok
└── LOG.md              # nhật ký: ngày, bước, ai làm, token (mục 8), lỗi gặp
```

---

## 4. Các bước, đầu vào, đầu ra

| # | Bước | Đầu vào | Đầu ra | Cổng | Xong khi |
|---|---|---|---|---|---|
| 1 | Ý tưởng | dòng trong `planning.md` | `brief.md` | | Có chủ đề, thời kỳ, góc kể, câu hỏi người xem muốn biết |
| 2 | Research | `brief.md` | `research.md` | | Mỗi claim có nhãn, URL, trích dẫn gốc (mục 5) |
| 3 | Fact-check | `research.md` (không đọc script) | `factcheck.md` | | Mỗi claim: *giữ / sửa / bỏ*, có lý do |
| 4 | Kịch bản | `research.md`, `factcheck.md` | `script.vi.txt` | | Chỉ dùng claim đã giữ; mỗi câu truy được về một claim |
| 5 | Duyệt người xem | `script.vi.txt` | `review.md` | | Danh sách chỗ chán/khó hiểu và đã sửa |
| **G1** | **Chốt (người duyệt)** | `research.md`, `script.vi.txt` | dấu duyệt trong `LOG.md` | **Bắt buộc** | Chủ kênh ghi "duyệt" |
| 6 | Dịch phụ đề | `script.vi.txt` | `script.en.txt` | | Mỗi câu Việt có đúng một câu Anh tương ứng; không thêm, không bớt ý |
| 7 | Chia chương | script đã chốt | `chapters.json` | | Mỗi chương 30–60 giây ước tính, cắt ở ranh giới câu |
| 8 | Giọng đọc | `script.vi.txt`, `chapters.json` | `voice/*` | | Thu cả tập một lần, cắt theo chương; nghe lại từng chương |
| 9 | Dựng chương | chương trong `chapters.json`, voice, style, rule hình | `chapters/NN/` + `chuong_NN.mp4` | | Qua checklist mục 6 |
| **G2** | **Xem phim chương** | `chuong_NN.mp4` | dấu duyệt trong `LOG.md` | Bắt buộc | Chủ kênh xem |
| 10 | Ghép tập | các `chuong_NN.mp4` | `final/tap.mp4`, `final/tap.en.srt` | | Nối mượt (mục 6.3) |
| 11 | Đăng | `final/` | `publish/*` | | Mô tả, thumbnail, tiêu đề |

Bước 6 và 7 chạy **sau G1** để không dịch hay chia chương một kịch bản chưa chốt.

---

## 5. Định dạng file

**`research.md`**: mỗi claim một dòng bảng.

```
| id | claim | nhãn | nguồn (URL) | trích dẫn gốc |
| c01 | ... | chắc chắn / tranh cãi / truyền thuyết | https://... | "..." |
```

Quy tắc: kịch bản chỉ dùng claim *chắc chắn*; claim *tranh cãi* phải được kể là tranh cãi và nêu các phía; *truyền thuyết* phải được nói là truyền thuyết.

**`chapters.json`**

```json
{
  "episode": "001-ten-tap",
  "lang_voice": "vi",
  "lang_subtitle": "en",
  "chapters": [
    {
      "id": "01",
      "title": "...",
      "lines": [
        { "id": "01-1", "vi": "câu tiếng Việt", "en": "English line", "claims": ["c01", "c02"] }
      ],
      "est_seconds": 45
    }
  ]
}
```

Mỗi `line` có `claims` (id trong `research.md`) để truy ngược nguồn, và `en` là câu phụ đề tương ứng đúng một-một.

**`voice/dur.json`**: thời lượng từng câu (giây), cùng dạng với `out/voice/dur.json` của demo (`{ "01-1": 4.786, ... }`).

---

## 6. Chương: yêu cầu kỹ thuật và checklist review

### 6.1 Thông số bắt buộc

- 1080×1920, 30 fps, h264 + aac, độ dài 30–60 giây.
- Âm lượng −14 LUFS (lemo `mux.sh` tự chuẩn hoá), true peak ≤ −1 dB.
- Phụ đề tiếng Anh đốt vào hình, nằm ngoài vùng bị UI TikTok che (khung phụ đề dưới cùng, y ≈ 1380–1560 ở 1920).
- Mỗi chương giữ khoảng lặng ≥ 0,5 giây ở đầu và cuối (để ghép).
- Cùng style, palette, font với các chương khác của kênh.
- `build.sh` chạy lại được bằng một lệnh, đặt `LIB=~/lemo-opuscar`; không đường dẫn tương đối kiểu `../..`.
- `CREDITS` liệt kê font, giọng, nhạc, dữ liệu bên thứ ba (kèm giấy phép).

### 6.2 Checklist review (người review điền, mỗi mục *đạt / không đạt / ghi chú*)

**Nội dung**
- [ ] Mỗi câu đọc khớp `chapters.json`; không câu nào thêm hay bớt ý so với kịch bản đã chốt.
- [ ] Phụ đề tiếng Anh đúng nghĩa với lời Việt, khớp thời điểm, đọc kịp (≥ 1,8 giây hoặc lời đọc + 0,6 giây).
- [ ] Không có claim nào ngoài `research.md`.
- [ ] Hình minh hoạ khớp ý từng câu (không chỉ trang trí).

**Hình**
- [ ] Nhân vật/đối tượng chính chiếm ít nhất 1/3 chiều cao khung ở các khoảnh khắc chính.
- [ ] Không có chữ chồng lên hình, phụ đề không che chủ thể.
- [ ] Màu và nét nhất quán với chương trước.
- [ ] Không có khung đen, khung NaN (`ffmpeg blackdetect`).
- [ ] Nếu có bản đồ: qua mục 7.

**Âm thanh**
- [ ] Giọng nghe rõ, không bị nhạc lấn (giọng cao hơn nhạc khoảng 10 dB RMS).
- [ ] Có ít nhất một khoảng lặng cố ý trước đoạn cao trào.
- [ ] −14 LUFS, đã đo.

**Kỹ thuật**
- [ ] `build.sh` chạy lại ra cùng kết quả (render xác định, không dùng `Math.random()` không seed).
- [ ] Có `TREATMENT.md` của chương (cấu trúc, nhịp, danh sách cảnh).

### 6.3 Ghép chương

- Nối bằng ffmpeg; khoảng lặng đầu/cuối mỗi chương làm đệm, không cắt vào lời đọc.
- Crossfade âm thanh 0,2–0,3 giây giữa hai chương; hình nối bằng một chuyển cảnh nhất quán của style (không dùng cắt cứng ngẫu nhiên).
- Sau khi ghép: kiểm tra lại độ lệch phụ đề và âm lượng toàn tập.

---

## 7. Quy tắc bản đồ

Mục đích: bản đồ có Việt Nam hoặc Biển Đông phải thể hiện đúng chủ quyền theo góc nhìn của kênh, và việc này phải kiểm tra được.

1. **Quy tắc bản đồ của lemo-opuscar (`DIRECTOR.md` §13) không áp dụng cho kênh này.** Mục đó viết cho bản đồ theo góc nhìn Trung Quốc và sẽ xung đột. Spec này thay thế nó.
2. **Mọi bản đồ có phần biển phía đông Việt Nam phải thể hiện quần đảo Hoàng Sa và quần đảo Trường Sa**, ghi bằng tên tiếng Việt. Phụ đề tiếng Anh dùng cặp tên theo chính sách tên riêng (ví dụ "Hoàng Sa (Paracel Islands)", "Trường Sa (Spratly Islands)").
3. **Dữ liệu bản đồ:** không dùng mặc định của Natural Earth, OpenStreetMap hay world-atlas, vì chúng vẽ theo quan điểm thực tế (de facto) hoặc quan điểm khác. Natural Earth có bộ biến thể theo góc nhìn từng nước (có mã `vnm`); **cần xác minh trực tiếp** rằng file này thể hiện đúng hai quần đảo trước khi dùng (mình chưa mở file nên chưa khẳng định). Nếu dữ liệu có sẵn không đạt, vẽ tay bằng SVG/canvas từ nguồn tham chiếu đã ghi rõ.
4. **Kiểm tra từng khung có bản đồ**: phóng to, xác nhận có hai quần đảo, tên đúng, không có nét/nhãn của quan điểm khác.
5. **`CREDITS` ghi** tên dữ liệu bản đồ, nguồn, giấy phép và góc nhìn (ví dụ "Natural Earth 1:10m, Vietnam point-of-view").
6. Các chủ đề có tranh chấp: kể theo mục 5 (claim *tranh cãi*), nhưng **bản đồ minh hoạ của kênh** vẫn theo điểm 2.
7. Phim chỉ cần sơ đồ (như demo Hoàng Sa, không vẽ bản đồ) vẫn hợp lệ; ghi "sơ đồ minh hoạ, không theo tỉ lệ".

Điểm khó thực sự không nằm ở việc vẽ, mà ở **công cụ và dữ liệu mặc định**: lemo ép quy tắc theo góc nhìn khác, và các bộ dữ liệu phổ biến không vẽ theo góc nhìn Việt Nam. Vì vậy cần ghi rõ ở đây để agent dựng không tự áp dụng lại §13 của lemo.

---

## 8. Đo token và chi phí

Mỗi lần chạy một bước, người chạy ghi vào `LOG.md`:

```
| ngày | bước | agent/model | token vào | token ra | thời gian | số vòng sửa | ghi chú |
```

- Với bước 9 (dựng chương), ghi riêng: số lần render lại, số vòng review.
- Lấy số từ `/cost` hoặc `/usage` (Claude Code) hoặc bộ đếm của công cụ khác; ghi "ước tính" nếu không có bộ đếm.
- **Mục tiêu đo:** sau 3 chương, tính trung bình token mỗi chương và mỗi tập (≈ 10–12 chương nếu tập dài 10 phút).
- Chưa có ngưỡng chấp nhận. Chủ kênh đặt ngân sách mỗi tập sau khi có số.

---

## 9. Việc còn để mở

| Mục | Câu hỏi | Ai quyết |
|---|---|---|
| Người dựng | Dùng Claude hay Grok cho bước 9? README của lemo khuyến cáo model khác "có thể không tái tạo style tốt". Cần bake-off: cùng một chương, hai model, review bằng checklist 6.2, so sánh số vòng sửa và token | Chủ kênh, sau thử nghiệm |
| Mã vẽ dùng chung | Làm chương sau gần như chỉ đổi dữ liệu (tái dùng mã vẽ của chương đầu) để dùng model rẻ hơn? Chưa kiểm chứng chất lượng | Thử ở chương 2 |
| Style kênh | Chốt `stick-explainer` hay thử style khác, và lưu thành "My style" của lemo | Chủ kênh |
| Chính sách tên riêng | Khi nào kèm tên Anh, viết thế nào, cho tên người, địa danh, triều đại | Viết trong rule |
| Dữ liệu bản đồ | File Natural Earth `vnm` có đạt không, nếu không dùng nguồn nào | Xác minh trước tập có bản đồ |
| Kiểm tra giọng Việt | Cách kiểm tra tự động nào thay cho `asr_check.py` | Tìm sau |
| Bản ngang 16:9 | Có làm không | Chủ kênh |
| Ngân sách token | Mức chấp nhận mỗi tập | Chủ kênh, sau khi đo |

---

## 10. Việc kế tiếp (theo spec này)

1. Cập nhật demo Hoàng Sa: phụ đề sang tiếng Anh (cần thêm `script.en`), cải thiện cỡ nhân vật và bố cục.
2. Dựng thêm 2 chương từ cùng một kịch bản ngắn để đo token và thử ghép (mục 8, 6.3).
3. Chạy bake-off người dựng (mục 9) nếu chủ kênh muốn thử Grok.
4. Viết rule (`working-space/rules/`) dựa trên những gì chạy thật.
