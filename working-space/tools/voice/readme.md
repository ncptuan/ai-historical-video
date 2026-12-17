# Voice: tạo giọng đọc cho kịch bản

`render_voice.py` đọc một file kịch bản (`script.vi.txt`) và xuất ra một file mp3 giọng đọc.
Có ba engine (edge, azure: gen từng câu; elevenlabs: mặc định gen cả chương một lượt, xem mục ElevenLabs):

| Engine | Chi phí | Ghi chú |
|---|---|---|
| `edge` (khuyên dùng để thử) | Miễn phí | Giọng `vi-VN-HoaiMyNeural`, đọc tên tiếng Anh khá tốt. Dùng endpoint không chính thức của Microsoft, **chưa rõ quyền dùng thương mại**. |
| `elevenlabs` (mặc định) | Trả phí | Cần API key và voice ID. Hiểu tag cảm xúc ở model v3. |

Muốn chuyển sang Azure AI Speech (bản chính thức, có giấy phép rõ ràng) thì xem
[docs/voice-azure-migration.md](../../docs/voice-azure-migration.md).

## Chạy với Edge TTS (miễn phí)

Cài một lần:

```bash
pip install edge-tts
brew install ffmpeg        # nếu chưa có
```

Chạy từ thư mục gốc của repo:

```bash
python3 working-space/tools/voice/render_voice.py \
  working-space/episodes/scenario/PS-XX/script/section_XX/script.vi.txt \
  --engine edge \
  --out working-space/episodes/scenario/PS-XX/script/section_XX/voice.mp3 \
  --pause 0.5
```

Tùy chọn:

- `--edge-voice vi-VN-NamMinhNeural`: đổi giọng (mặc định `vi-VN-HoaiMyNeural`, giọng nữ; `NamMinh` là giọng nam).
- `--rate -10%`: đọc chậm hơn (hoặc `+10%` để nhanh hơn).
- `--pause 0.4`: khoảng lặng giữa các câu, tính bằng giây (mặc định 0.25).

Cách hoạt động:

1. Bỏ nhãn `Narrator:` và tag như `[serious]` (Edge không hiểu tag).
2. Áp bảng phiên âm `pronounce.json` (ví dụ `Donzé` → `Đôn-dê`).
3. Tách thành từng câu, mỗi câu một request (timeout 25 giây, thử lại tối đa 4 lần).
4. Cắt khoảng lặng Edge tự thêm vào đầu (~0,2 giây) và cuối (~0,85 giây) mỗi câu, để `--pause` là khoảng nghỉ duy nhất giữa các câu.
5. Ghép các câu bằng ffmpeg, chèn khoảng lặng `--pause`, chuẩn hóa âm lượng.

Các file từng câu nằm trong thư mục `<tên-file-out>-parts/` cạnh file mp3, tiện nghe lại một câu.

**Vì sao tách từng câu:** gửi cả kịch bản trong một request thì stream của Edge có thể đứng giữa chừng và
làm rơi mất phần cuối mà không báo lỗi (đã gặp ở PS-01 chương 1: mất khoảng 20 giây cuối). Tách câu và
thử lại tránh được lỗi đó. Nếu một câu vẫn lỗi sau 4 lần, script dừng và in rõ câu nào, không âm thầm bỏ câu.

## Chạy với ElevenLabs (cả chương một lượt)

Cài một lần:

```bash
cd working-space/tools/voice
cp .env.example .env                  # điền ELEVENLABS_API_KEY
cp voices.example.json voices.json    # điền voice ID cho "narrator"
python3 -m venv ~/.venvs/align && ~/.venvs/align/bin/pip install mlx-whisper   # để căn câu (lần đầu tải model whisper)
```

Chạy (một lệnh, `--out` phải là `<thư mục chương>/voice.mp3`):

```bash
python3 working-space/tools/voice/render_voice.py \
  working-space/episodes/scenario/PS-02/script/section_01/script.vi.txt \
  --out working-space/episodes/scenario/PS-02/script/section_01/voice.mp3
```

Lệnh làm ba việc:

1. Gửi **cả chương trong một request** (tối đa 5000 ký tự với v3; chương dài hơn thì tách chương) và ghi `voice-parts/part_01.mp3` cùng `part_01.txt` (khoá cache: chữ, giọng, model, stability). Chạy lại mà không đổi gì thì in `cached`, không tốn credit.
2. Gọi `tools/align/align_longtake.py`: chạy whisper trên file dài, khớp từng từ với `script.vi.txt` (đã áp `pronounce.json`), rồi cắt thành `voice-parts/s_NNN.mp3` nối liền nhau, ghi `voice-parts/timing.json` (start/dur từng câu) và `words.json` (thời điểm từng từ).
3. Ghi `voice.mp3` = file dài qua bộ lọc giọng (nhịp nghỉ tự nhiên được giữ, không ghép).

In ra `khớp N/N từ`; dưới ~95% nghĩa là audio và script lệch nhau, nên nghe lại trước khi dựng.

**Vì sao một lượt, không gửi từng câu:** model v3 chọn cao độ, tốc độ và mức cảm xúc riêng cho mỗi request và không nhận `previous_request_ids` (API trả 400). Gen từng câu nghe như các mảnh ghép lại. Cả chương một lượt thì nghe như một lần đọc. Thẻ `[sad]`, `[curious]`... chỉ cần ghi một lần ở đầu đoạn đổi cảm xúc.

Mặc định là `--model eleven_v3` (giữ tag cảm xúc, stability 0.5, có phiên âm từ `pronounce.json`; xem `test/04_eleven_v3_tag_respell.mp3`). Muốn dùng model cũ: `--model eleven_multilingual_v2`. Tùy chọn khác: `--stability`, `--similarity`, `--style`, `--lang vi`.

**Thử một câu / gen từng câu:** thêm `--mode sentence` (mỗi câu một request, cache từng câu, thẻ cảm xúc lặp ở mỗi câu). Dùng để thử giọng hoặc sửa một câu, không dùng cho bản đăng.

**Sửa một câu sau khi đã có bản một lượt:** v3 không cho gen nối vào giữa, nên sửa chữ thì gen lại cả chương (cache nhận ra chữ đổi). Nghe lại trước khi dựng lại hình; mốc câu đổi nên phải chạy lại `retime.py` và `apply_alignment.py` (xem skill `channel-video-render`).

**Cả hai flow cho ra cùng một bố cục** trong thư mục chương: `voice.mp3`, `voice-parts/s_NNN.mp3`, và khi là bản một lượt thêm `part_01.mp3` + `timing.json`. Các bước sau (kế hoạch dựng, dựng hình) không cần biết giọng nào.

## Định dạng kịch bản

- Mỗi dòng bắt đầu bằng `Narrator:`, có thể kèm tag như `[serious]`.
- Dòng bắt đầu bằng `#` bị bỏ qua.
- Nếu muốn phiên âm tên riêng, thêm vào `pronounce.json` (khóa là cách viết gốc, giá trị là cách đọc bằng tiếng Việt).

## Xử lý lỗi thường gặp

- `edge-tts is not installed`: chạy `pip install edge-tts` trong đúng Python đang dùng.
- `ffmpeg is required`: cài ffmpeg (`brew install ffmpeg`).
- `edge-tts failed after 4 tries on: ...`: mạng chặn hoặc Microsoft giới hạn tốc độ. Chạy lại sau ít phút.
  Nếu lỗi kéo dài, endpoint có thể đã bị Microsoft đổi hoặc chặn; chuyển sang Azure (xem tài liệu trên).
