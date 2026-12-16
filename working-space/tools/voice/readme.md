# Voice: tạo giọng đọc cho kịch bản

`render_voice.py` đọc một file kịch bản (`script.vi.txt`) và xuất ra một file mp3 giọng đọc.
Có hai engine:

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

## Chạy với ElevenLabs

Cài một lần:

```bash
cd working-space/tools/voice
cp .env.example .env                  # điền ELEVENLABS_API_KEY
cp voices.example.json voices.json    # điền voice ID cho "narrator"
```

Chạy:

```bash
python3 working-space/tools/voice/render_voice.py \
  working-space/episodes/scenario/PS-01/script/section_01/script.vi.txt \
  --out working-space/episodes/scenario/PS-01/script/section_01/voice.mp3
```

Mặc định là `--model eleven_v3` (giữ tag cảm xúc, stability 0.5, có phiên âm từ `pronounce.json`). Đây là cấu hình được chọn sau khi nghe thử (xem `test/04_eleven_v3_tag_respell.mp3`). Muốn dùng model cũ thì thêm `--model eleven_multilingual_v2`.

Tùy chọn khác: `--stability`, `--similarity`, `--style`, `--lang vi`.

## Định dạng kịch bản

- Mỗi dòng bắt đầu bằng `Narrator:`, có thể kèm tag như `[serious]`.
- Dòng bắt đầu bằng `#` bị bỏ qua.
- Nếu muốn phiên âm tên riêng, thêm vào `pronounce.json` (khóa là cách viết gốc, giá trị là cách đọc bằng tiếng Việt).

## Xử lý lỗi thường gặp

- `edge-tts is not installed`: chạy `pip install edge-tts` trong đúng Python đang dùng.
- `ffmpeg is required`: cài ffmpeg (`brew install ffmpeg`).
- `edge-tts failed after 4 tries on: ...`: mạng chặn hoặc Microsoft giới hạn tốc độ. Chạy lại sau ít phút.
  Nếu lỗi kéo dài, endpoint có thể đã bị Microsoft đổi hoặc chặn; chuyển sang Azure (xem tài liệu trên).
