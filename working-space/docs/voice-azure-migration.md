# Chuyển giọng đọc từ Edge TTS sang Azure AI Speech

Trạng thái: **hướng dẫn, chưa cài đặt trong `render_voice.py`**. Các bước dưới đây chưa được chạy thử.

## Vì sao cần chuyển

Edge TTS (`--engine edge`) miễn phí và giọng tốt, nhưng nó gọi endpoint "Read Aloud" của trình duyệt Edge,
không phải API chính thức:

- Microsoft không có văn bản nào cho phép dùng thương mại
  ([Q&A](https://learn.microsoft.com/answers/a/12839267)).
- Điều khoản giấy phép Edge cấm dùng token của phần mềm để gọi dịch vụ Azure riêng
  ([điều khoản](https://explore.microsoft.com/edge/terms)).
- Endpoint có thể bị đổi hoặc chặn bất cứ lúc nào.

Azure AI Speech dùng cùng họ giọng neural (`vi-VN-HoaiMyNeural`, `vi-VN-NamMinhNeural`), nên chất lượng
gần như giữ nguyên. Điều khoản sản phẩm của Azure cho phép dùng audio tạo ra cho mục đích thương mại ở
gói trả phí.

**Khi nào chuyển:** trước khi đăng video công khai hoặc bật kiếm tiền. Khi còn thử nghiệm nội bộ thì Edge là đủ.

## Chi phí

- Gói F0 (miễn phí): 0,5 triệu ký tự neural mỗi tháng. Chương 1 PS-01 dài khoảng 2.500 ký tự, nên đủ cho
  vài trăm chương như vậy.
- Quyền thương mại với gói miễn phí đang **mâu thuẫn** trong các câu trả lời của Microsoft
  ([thread](https://learn.microsoft.com/en-us/answers/questions/5805156/please-clarify-the-conflicting-information-regardi)).
  Một câu nói được, một câu nói chỉ gói trả phí mới có quyền dùng audio. Muốn chắc thì dùng gói trả phí
  (Standard S0, tính theo ký tự) hoặc đọc Product Terms / hỏi Microsoft.
- Giá hiện hành xem tại [trang giá Azure AI Speech](https://azure.microsoft.com/en-us/pricing/details/speech/).
- Giọng HD không nằm trong phần miễn phí. Cần kiểm tra `vi-VN-HoaiMyNeural` thuộc loại nào trong danh sách giọng.

## Bước 1: tạo tài nguyên Speech trên Azure

1. Đăng nhập [portal.azure.com](https://portal.azure.com), tạo tài khoản Azure nếu chưa có.
2. Tạo tài nguyên: **Create a resource → AI Services → Speech**.
3. Chọn subscription, resource group, **Region** (ví dụ `southeastasia`), đặt tên, **Pricing tier = Free F0**
   (hoặc Standard S0 nếu cần quyền thương mại rõ ràng).
4. Sau khi tạo xong: vào tài nguyên → **Keys and Endpoint**, copy **KEY 1** và **Location/Region**.

## Bước 2: lưu khóa

Thêm vào `working-space/tools/voice/.env` (file này đã nằm trong `.gitignore`, không commit):

```
AZURE_SPEECH_KEY=<KEY 1>
AZURE_SPEECH_REGION=southeastasia
```

Thêm hai dòng trống tương ứng vào `.env.example` để người khác biết cần điền gì.

## Bước 3: thêm engine `azure` vào render_voice.py

Chỉ cần thêm một hàm thay cho `edge_render`. Dùng REST API, không cần cài SDK. Định dạng đầu ra
`audio-24khz-48kbitrate-mono-mp3` trùng với Edge, nên `silence()` và `stitch()` giữ nguyên.

```python
AZURE_VOICE = "vi-VN-HoaiMyNeural"


def azure_render(text: str, voice: str, rate: str, tries: int = 4) -> bytes:
    from xml.sax.saxutils import escape
    key = os.environ.get("AZURE_SPEECH_KEY", "").strip()
    region = os.environ.get("AZURE_SPEECH_REGION", "").strip()
    if not key or not region:
        raise SystemExit(f"Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION in {HERE / '.env'}")
    ssml = (
        f"<speak version='1.0' xml:lang='vi-VN'><voice name='{voice}'>"
        f"<prosody rate='{rate}'>{escape(text)}</prosody></voice></speak>"
    )
    req = urllib.request.Request(
        f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1",
        data=ssml.encode("utf-8"),
        headers={
            "Ocp-Apim-Subscription-Key": key,
            "Content-Type": "application/ssml+xml",
            "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3",
            "User-Agent": "ai-historical-video",
        },
        method="POST",
    )
    last = None
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403):  # sai key hoặc hết hạn mức: thử lại cũng vô ích
                raise SystemExit(f"Azure {exc.code}: {exc.read().decode(errors='replace')}")
            last = exc
        except Exception as exc:
            last = exc
        time.sleep(2 * attempt)
    raise SystemExit(f"Azure TTS failed after {tries} tries on: {text[:60]!r} ({last!r})")
```

Trong `render_edge`, đổi tên thành `render_sentences(args, render_fn)` rồi truyền hàm tương ứng:
`edge_render` hoặc `azure_render`. Thêm `azure` vào `--engine choices`, và `load_env(HERE / ".env")` trước khi gọi.
Chạy thử:

```bash
python3 working-space/tools/voice/render_voice.py \
  working-space/episodes/scenario/PS-01/script/section_01/script.vi.txt \
  --engine azure --out /tmp/azure-test.mp3
```

## Khác biệt so với Edge

- **Hỗ trợ SSML đầy đủ:** có thể điều chỉnh `rate`, `pitch`, `<break time="500ms"/>`, `<phoneme>` để sửa cách
  đọc tên riêng. Edge đã bị khóa SSML tùy chỉnh. `pronounce.json` vẫn dùng được, nhưng với Azure có thể
  chuyển dần sang `<phoneme>` hoặc `<sub alias>` cho chính xác hơn.
- **Ổn định hơn:** API chính thức, không gặp lỗi stream đứng như endpoint của Edge. Vẫn nên giữ cách tách
  từng câu và thử lại.
- **Giới hạn:** mỗi request tối đa khoảng 10 phút audio. Tách câu thì không bao giờ chạm giới hạn này.

## Kiểm tra sau khi chuyển

1. Chạy chương 1 PS-01 bằng cả `edge` và `azure`, nghe so sánh. Giọng phải giống nhau.
2. Đếm số file `s_*.mp3` bằng số câu trong kịch bản (chương 1 có 41 câu) để chắc không rơi câu.
3. Kiểm tra tên riêng (Donzé, Hayek, Swatch…) đọc đúng như bản Edge.
4. Ghi lại engine đã dùng trong CREDITS của video: `Voice: Azure AI Speech (vi-VN-HoaiMyNeural)`.
