# AI Historical Video — Kiến trúc và quyết định

> **Phiên bản:** 0.2.0 (thay thế bản 0.1.0 do ChatGPT dựng)
> **Trạng thái:** Đã có demo chạy được (Hoàng Sa, 36 giây). Chưa chốt chi phí token và chưa có workflow kịch bản.
> **Dành cho:** chủ kênh và các agent làm việc trong repo này.
> **Tên file** vẫn là `history-anime-studio-architecture.md` cho khỏi gãy link. Kênh không còn nhắm phong cách anime, có thể đổi tên sau.

---

## 1. Tóm tắt quyết định

| Chủ đề | Quyết định |
|---|---|
| Quy mô | Công cụ cá nhân chạy trên máy, không phải SaaS. **Không** dashboard, DB, queue, S3, nhiều worker. |
| Mô hình làm việc | Giống `AI_voice_project`: file text vào, file ra, mỗi bước là một skill hoặc một script, người duyệt ở vài điểm cố định. |
| Hình ảnh | Hoạt hình 2D **vẽ bằng code**, minh hoạ đúng nội dung từng câu. Không cần giống anime. |
| Dựng video | Giao cho thư viện [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar), cài tại `~/lemo-opuscar`. |
| Độ dài | Mỗi lần dựng 30–60 giây. Tập dài chia **chương**, dựng riêng rồi ghép. |
| Định dạng | Dọc 9:16 (1080×1920, 30 fps) cho TikTok/Shorts. Bản ngang 16:9 làm sau. |
| Giọng đọc và phụ đề | Giọng **tiếng Việt** (ElevenLabs, như dự án cũ), phụ đề **tiếng Anh** (bản dịch, có bước duyệt riêng). edge-tts chỉ để thử. |
| Hợp đồng giữa các bước | Xem [pipeline-spec.md](pipeline-spec.md): định dạng file, cổng duyệt, checklist review, đo token. |
| Phần ta tự làm | Ý tưởng, research có nguồn, kịch bản, duyệt, giọng đọc, bàn giao cho lemo, ghép chương. Đây mới là lợi thế của kênh. |

Bản 0.1.0 (monorepo Next.js, PostgreSQL, Redis/BullMQ, MinIO, ComfyUI, 8 worker) **bị bỏ**. Nó giải quyết bài toán của một sản phẩm nhiều người dùng, còn kênh này chỉ cần một dây chuyền cho một người.

---

## 2. Mục tiêu và ràng buộc

**Mục tiêu**
- Kể chuyện lịch sử **chính xác** trên TikTok và YouTube, hình minh hoạ 2D khớp từng câu đọc.
- Mỗi tập có thể sản xuất lặp lại được, người duyệt chỉ cần xem kịch bản và phim cuối.

**Ràng buộc**
- Mỗi claim lịch sử phải có nguồn truy được. Chỗ còn tranh cãi phải được đánh dấu, không viết như chắc chắn.
- Nhân vật và phong cách phải nhất quán trong cả kênh (cùng một style, cùng bảng màu, cùng font).
- Chi phí token mỗi tập phải biết trước khi mở rộng (xem mục 8).
- Kênh cần **quy tắc bản đồ riêng**. Demo hiện chọn cách không vẽ bản đồ nào. Quyết định này thuộc về chủ kênh (mục 9).

---

## 3. Bài học từ dự án cũ (`AI_voice_project`) và cách tái dùng

Dự án cũ chạy tốt vì đơn giản. Đường dẫn gốc: `/Users/tuanngo/Documents/Work/github/ai_postcast_english_learning/AI_voice_project`.

| Thành phần dự án cũ | Làm gì | Dùng lại cho kênh lịch sử |
|---|---|---|
| `working_space/rules/*.md` (`program-framework`, `scenario_rule`, `narron`, `narron-podcast`) | Luật viết một tập: khung tập, cách phát triển câu chuyện, giọng host, chất lượng chung | **Viết bộ rule tương ứng cho lịch sử** (xem 4.1). Giữ cách tổ chức "mỗi rule một việc, trỏ chéo nhau". Nội dung viết lại hoàn toàn. |
| `working_space/courses/*/planning.md` | Bảng các tập và chủ đề | Thành bảng **kế hoạch tập** (chủ đề, thời kỳ, góc kể, trạng thái). |
| `working_space/idea/*.md` | Brainstorm ý tưởng | Giữ nguyên cách làm, đặt trong `working-space/idea/`. |
| Skill `create_new_episodes` | Tạo tập mới từ kế hoạch | Thành skill viết **research → kịch bản** của một tập. |
| Skill `review_from_listeners_perspective`, `narron-listener-review`, `recheck-listener-review` | Duyệt từ góc người nghe | Thành duyệt **kịch bản từ góc người xem** và **fact-check độc lập**. |
| Skill `apply-self-review`, `narron-naturalness` | Tự duyệt rồi sửa, kiểm tra độ tự nhiên | Giữ cho kịch bản (giọng kể không máy móc). |
| Skill `create_video_and_thumbnails`, `narron-thumbnail`, `narron-video` | Dựng video và thumbnail | Phần video **thay bằng lemo-opuscar**. Thumbnail giữ cách làm cũ. |
| `dialogue/render_dialogue.py` | Chia kịch bản thành request ElevenLabs, ghép mp3 | Tái dùng cho giọng đọc, sửa cho **một người kể** thay vì hai người thoại. Cần `ffmpeg`. |
| `animation/common/align_cues.py` | Lấy timing từng câu | Tái dùng ý tưởng để ra `cues.json` (hoặc dùng thời lượng từng câu như demo). |
| `animation/common/render_episode.mjs`, `render_video.py` | Dựng video từ sprite cố định | **Không dùng.** Cách vẽ sprite cố định chỉ hợp cảnh hai người ngồi nói chuyện, không hợp lịch sử (mỗi cảnh một bối cảnh). |
| `chanel_management/{youtube,tiktok,facebook}` | Mô tả, link, thumbnail từng tập | Giữ cấu trúc, đổi tên kênh. |

**Cần chỉnh khi chuyển sang lịch sử**
- Podcast cũ là **hội thoại** hai nhân vật, đầu ra là kịch bản dạng `Narron: / Kelvin:`. Kênh mới là **một người kể**, kịch bản là các câu liền mạch chia theo chương.
- Dự án cũ tập trung vào chất lượng ngôn ngữ (cấp độ A1–C2). Kênh mới tập trung vào **độ chính xác và nguồn**.

---

## 4. Kiến trúc

Ba tầng. Mỗi bước đọc file của bước trước và ghi file ra thư mục tập.

```
 TẦNG 1: BIÊN TẬP (ta tự làm, chạy bằng Claude Code skill)
 ý tưởng → research có nguồn → fact-check độc lập → kịch bản → duyệt người xem → CHỐT
                                                                                   │
 TẦNG 2: ÂM THANH (tái dùng dự án cũ)                                              ▼
 script.txt → chia chương ≈ 45–60 s → ElevenLabs (một lần cho cả tập) → voice.mp3 → cắt theo chương
                                                                                   │
 TẦNG 3: HÌNH VÀ DỰNG (lemo-opuscar)                                               ▼
 mỗi chương: voice + script + style cố định → lemo-opuscar → chuong_NN.mp4
 ghép các chương bằng ffmpeg → tap.mp4 → thumbnail, mô tả → đăng
```

### 4.1 Tầng 1: biên tập (trọng tâm của kênh)

| Bước | Đầu ra | Ghi chú |
|---|---|---|
| Ý tưởng | dòng trong `kế hoạch tập` | Chủ đề, thời kỳ, góc kể, vì sao người xem quan tâm. |
| Research | `research.md` | Mỗi claim kèm URL nguồn và trích dẫn gốc. Gắn nhãn: *chắc chắn / có tranh cãi / truyền thuyết*. |
| Fact-check độc lập | `factcheck.md` | Một lượt riêng, không đọc script, chỉ kiểm tra lại từng claim. |
| Kịch bản | `script.txt` | Hook ở 3 giây đầu. Chỉ dùng claim trong `research.md`. Mỗi chương một ý. |
| Duyệt | `review.md` | Duyệt từ góc người xem (có chán không, có hiểu không), và đối chiếu claim với nguồn. |
| **Chốt (người duyệt)** | — | Bạn đọc `research.md` và `script.txt` một lần. Đây là cổng duy nhất bắt buộc trước khi tốn tiền giọng và token video. |

**Bộ rule cần viết** (đặt trong `working-space/rules/`, theo kiểu dự án cũ):
- `history-channel.md`: chất lượng chung, giọng kể, những điều không được làm (bịa chi tiết, đặt lời vào miệng nhân vật thật mà không có nguồn).
- `history-episode-framework.md`: khung một tập (hook, bối cảnh, diễn biến, hệ quả, kết nối với hôm nay), chia chương.
- `history-sourcing.md`: thế nào là nguồn đủ tốt, ưu tiên nguồn gốc, cách ghi nhãn tranh cãi.
- `history-visual-rules.md`: quy tắc hình (mục 6.3), quy tắc bản đồ.

### 4.2 Tầng 2: âm thanh

- Một giọng kể cố định cho cả kênh (chọn ở ElevenLabs, lưu `voices.json` như dự án cũ).
- Thu **cả tập một lần** rồi cắt theo chương để giọng liền mạch. Chia cắt theo câu, không cắt giữa câu.
- Kiểm tra tự động bằng Whisper của lemo (`asr_check.py`) **không dùng được cho tiếng Việt** (chỉ hỗ trợ Anh, Trung, Nhật, Hàn). Tiếng Việt phải nghe lại bằng tay hoặc dùng bộ kiểm tra khác (chưa chọn).

### 4.3 Tầng 3: hình và dựng

Xem mục 6. Tóm lại: mỗi chương là một lần chạy lemo, cùng một style, đầu ra mp4 có tiếng. Ghép bằng ffmpeg.

---

## 5. Cấu trúc thư mục đề xuất

```text
ai-historical-video/
├── working-space/
│   ├── docs/                       # tài liệu này
│   ├── rules/                      # rule viết tập (mục 4.1)
│   ├── idea/                       # brainstorm
│   ├── planning.md                 # bảng kế hoạch tập
│   ├── style/                      # "My style" của kênh: palette, font, nhân vật (xem 6.4)
│   ├── episodes/
│   │   └── 001-ten-tap/
│   │       ├── research.md         # claim + nguồn
│   │       ├── factcheck.md
│   │       ├── script.txt          # kịch bản đã chốt
│   │       ├── chapters.json       # chia chương: id, câu, thời điểm
│   │       ├── voice/              # ElevenLabs: voice.mp3 + từng chương
│   │       ├── chapters/NN/        # project lemo của chương (index.html, mix.py, build.sh)
│   │       ├── final/              # tap.mp4, tap.srt, thumbnail
│   │       └── publish/            # mô tả YouTube, TikTok
│   └── films/hoang-sa-demo/        # demo đã làm (giữ làm tham chiếu)
└── skills/                         # skill của repo (bmad đã cài)
```

Thư viện `lemo-opuscar` **không** nằm trong repo: nó ở `~/lemo-opuscar`, mỗi project chương trỏ tới đó qua biến `LIB` (như `build.sh` của demo).

---

## 6. Giai đoạn video: lemo-opuscar

### 6.1 Nó là gì (và không phải là gì)

lemo-opuscar là **skill của Claude Code**, không phải công cụ render. Agent tự đạo diễn, rồi **viết code vẽ riêng cho từng phim** (canvas render từng frame, ffmpeg ghép, nhạc tổng hợp bằng code). Có 99 style. Không dùng model video, không dùng footage stock.

- License: phim làm ra thuộc về chủ kênh, kể cả dùng thương mại, không cần ghi credit. Nhạc mẫu, font và dữ liệu bên thứ ba giữ license riêng (ghi trong `CREDITS`).
- Yêu cầu máy: Node 20+, ffmpeg 7+, Python 3.11+.
- Cài thư viện: `sh ~/lemo-opuscar/plugin/skills/lemo-opuscar/scripts/setup.sh deps voice` (đã chạy xong trên máy này). Cài dạng plugin Claude Code là **tuỳ chọn**, chưa làm.

### 6.2 Cách dùng cho kênh

Ta không dùng nguyên quy trình hỏi đáp của lemo, mà **bàn giao** cho nó đầu vào đã chốt:
1. `script.txt` của chương (đã duyệt) và `voice` của chương (ElevenLabs).
2. Style cố định của kênh (mục 6.4).
3. Quy tắc hình riêng của kênh (mục 6.3).
4. Yêu cầu kỹ thuật: 1080×1920, 30 fps, phụ đề tiếng Việt, −14 LUFS.

Agent dựng đọc `DIRECTOR.md`, `TECHNIQUE.md` và `STYLE.md` của style, viết treatment, viết `index.html` và `mix.py`, render, rồi tự kiểm tra. Lemo cho phép dùng giọng có sẵn thay vì TTS của nó.

### 6.3 Quy tắc hình cần chốt cho kênh

- **Bản đồ**: được vẽ. Bản đồ có Việt Nam phải có quần đảo Hoàng Sa và Trường Sa (tên tiếng Việt). Mục §13 trong `DIRECTOR.md` của lemo viết cho bản đồ theo góc nhìn Trung Quốc (ví dụ vẽ đường chín đoạn khi Biển Đông trong khung), **không áp dụng cho kênh này**. Dữ liệu bản đồ mặc định (Natural Earth, OpenStreetMap) không vẽ theo góc nhìn Việt Nam; cần dùng bản biến thể theo góc nhìn Việt Nam hoặc tự vẽ, và phải xác minh trước. Chi tiết ở [pipeline-spec.md](pipeline-spec.md), mục 7. Demo Hoàng Sa chưa dùng bản đồ (chỉ sơ đồ).
- **Nhân vật thật**: không vẽ khuôn mặt cụ thể của nhân vật lịch sử khi không có nguồn. Dùng người que hoặc biểu tượng.
- **Nhãn trên hình**: hình mang tính sơ đồ phải ghi rõ "sơ đồ minh hoạ, không theo tỉ lệ" (demo đã làm vậy).
- **Style hợp chủ đề**: tránh style mang dấu ấn văn hoá không liên quan (ví dụ ink-wash, papercut, shadow-puppet là phong cách Trung Hoa) khi kể lịch sử Việt Nam.

### 6.4 Chọn style và độ nhất quán giữa các chương

Demo dùng `stick-explainer` (người que, một màu nhấn đỏ cam, giấy kem). Các style khác đáng thử cho lịch sử, **chưa thử**: `map-explainer`, `comic-history` (cần công cụ tạo ảnh, ✦), `engraving`, `woodcut`, `isometric-picture-book`.

Rủi ro chính khi ghép chương là **hình trôi giữa các chương**, vì mỗi chương do agent vẽ lại. Biện pháp dự kiến:
- Dùng tính năng "My style" của lemo để khoá palette, font, quy tắc, lưu ở `working-space/style/`.
- Tái dùng mã vẽ chung (bộ khung người que, thuyền, nền) thay vì viết lại mỗi chương. **Chưa kiểm chứng** chất lượng khi tái dùng (lemo khuyên chống việc chỉ thay nội dung vào demo).

---

## 7. Demo Hoàng Sa (đã làm)

Vị trí: `working-space/films/hoang-sa-demo/` (xem `hoang-sa-demo.mp4`, `TREATMENT.md`, `build.sh`).

| Mục | Giá trị |
|---|---|
| Style | `stick-explainer`, vẽ hoàn toàn bằng code |
| Định dạng | 1080×1920, 30 fps, 36 giây, −14 LUFS |
| Giọng | edge-tts `vi-VN-HoaiMyNeural` (chỉ để thử) |
| Nội dung | Đoàn người ra thuyền, nhặt đồ trên đảo, nối tay thành chuỗi 9 người truyền đồ về bờ |
| Kịch bản | Giả định để thử video, **chưa kiểm chứng lịch sử, không được đăng** |
| Thời gian chạy máy | Render 39 giây (3 worker, máy của chủ kênh) |
| Đánh giá của chủ kênh | Đạt khoảng 80% yêu cầu, sẽ cải thiện sau |

**Điểm yếu đã biết:** người que nhỏ trong khung dọc, nhiều giấy trống ở trên và dưới, cảnh đoàn người trên đảo hơi rối (đứng chồng các ụ đảo).

**Build lại:** `sh working-space/films/hoang-sa-demo/build.sh` (cần `LIB=~/lemo-opuscar`).

---

## 8. Chi phí token (chưa đo)

Chưa có số liệu đáng tin. Những gì đã biết:
- Repo lemo tự ghi: mỗi phim khoảng 30–60 phút agent và "khá nhiều token". `DIRECTOR.md` ghi: trên 2–3 phút thì thời gian và token tăng nhiều lần.
- Chi phí chạy máy rất nhỏ (render 36 giây mất 39 giây). Token nằm ở việc agent đọc hướng dẫn (khoảng 15–25 nghìn token mỗi lần), viết code vẽ (vài trăm dòng đến vài nghìn dòng) và các vòng xem ảnh để sửa.
- Phiên làm demo **không** phải phép đo sạch: có lẫn việc tìm hiểu repo, trao đổi, và mình rút gọn vài bước (không dùng nhạc mẫu, bộ khung đơn giản).

**Cách đo cho đúng:** trước khi bắt đầu một chương mới, ghi số `/cost` hoặc `/usage`; chạy cả quy trình; ghi lại sau khi xong. Chạy ít nhất 3 chương rồi lấy trung bình. Một tập 10 phút bằng khoảng 10–12 chương, nên chi phí tập ≈ 10–12 × chi phí chương, trừ khi tái dùng mã vẽ chung làm giảm được.

**Việc cần làm trước khi nhân rộng:** đo, rồi quyết định có nuôi nổi một tập mỗi tuần không.

---

## 9. Độ chính xác lịch sử

Đây là phần khó nhất và không có repo nào làm sẵn. Cách làm đề xuất:

1. Mỗi claim ghi trong `research.md` theo mẫu: `claim | nhãn (chắc chắn / tranh cãi / truyền thuyết) | nguồn URL | trích dẫn gốc`.
2. Script **chỉ** dùng claim có nhãn *chắc chắn*; claim *tranh cãi* phải được kể như tranh cãi ("theo X…, theo Y…").
3. Lượt fact-check độc lập chạy với bản `research.md`, không biết kịch bản.
4. Người duyệt đọc `research.md` một lần trước khi dựng.
5. Chủ đề nhạy cảm chính trị (như Hoàng Sa): nguồn phải đa dạng (tư liệu gốc, nghiên cứu học thuật), và chủ kênh quyết định cách thể hiện. Hình sơ đồ luôn ghi rõ là minh hoạ.

Lemo có sẵn quy ước `FACTS.md` (mỗi claim kèm nguồn) cho phim dùng dữ liệu thật. Có thể dùng chung định dạng.

---

## 10. Rủi ro

| Rủi ro | Mức | Giảm thiểu |
|---|---|---|
| Token mỗi tập quá cao | Cao | Đo sớm (mục 8), tái dùng mã vẽ, chọn style đơn giản |
| Hình lệch giữa các chương | Trung bình | "My style", mã vẽ chung, kiểm tra ghép 2 chương trước |
| Kết quả không tất định (chạy lại ra phim hơi khác) | Trung bình | Khoá build của chương đã duyệt, không dựng lại nếu không cần |
| Sai lịch sử | Cao | Mục 9, cổng duyệt bắt buộc |
| Lemo thay đổi lớn ở bản sau | Thấp | Ghim phiên bản (commit) của `~/lemo-opuscar` cho kênh |
| Quy tắc bản đồ của lemo xung đột với góc nhìn kênh | Đã gặp | Mục 6.3, không vẽ bản đồ, quy tắc riêng |
| Giọng edge-tts có điều khoản thương mại riêng | Trung bình | Dùng ElevenLabs cho bản đăng |
| Không kiểm tra giọng tiếng Việt tự động | Thấp | Nghe tay, hoặc tìm bộ kiểm tra khác |
| Ghép chương: nhịp, âm thanh nối không mượt | Chưa kiểm chứng | Thêm đuôi tĩnh 0,5 giây, crossfade âm thanh khi ghép |

---

## 11. Phương án đã cân nhắc

| Phương án | Kết luận |
|---|---|
| Kiến trúc SaaS của bản 0.1.0 (Next.js, Postgres, Redis, MinIO, 8 worker) | Bỏ. Quá lớn cho một kênh. |
| Sprite cố định của dự án cũ (`render_episode.mjs`) | Bỏ cho video lịch sử. Chỉ hợp cảnh hội thoại cố định. |
| [Remotion `template-prompt-to-video`](https://github.com/remotion-dev/template-prompt-to-video) | Chưa dùng. Là hướng dự phòng nếu cần video 8–10 phút liền mạch với ảnh AI, rẻ token hơn nhưng hình kém ăn khớp nội dung. |
| Ảnh AI cho từng cảnh | Chưa dùng. Ảnh đẹp, đa dạng nhưng nhân vật dễ lệch giữa các cảnh và tốn tiền ảnh. Có thể kết hợp sau (lemo có style cần công cụ tạo ảnh). |
| Các repo "chủ đề ra video" (MoneyPrinter, ShortGPT, short-video-maker, OpenMontage) | Không dùng làm lõi. Chúng ghép footage stock, khó bám sát nội dung từng câu lịch sử. |
| Cài lemo dạng plugin Claude Code | Tuỳ chọn. Hiện dùng thư viện trực tiếp. |

---

## 12. Việc tiếp theo

**Trước tiên (rẻ, quyết định hướng đi)**
1. Đo token: dựng thêm 2 chương từ cùng một kịch bản ngắn, ghi `/cost` trước và sau mỗi chương (mục 8).
2. Thử **ghép 2 chương** và xem độ lệch hình, độ mượt âm thanh.
3. Cải thiện demo: nhân vật to hơn, bố cục dọc, đảo gọn hơn.

**Sau đó**
4. Viết bộ rule biên tập (mục 4.1), dựa trên `rules/` của dự án cũ.
5. Viết skill: `research → factcheck → script → review` cho tập lịch sử.
6. Chuyển giọng đọc sang ElevenLabs (tái dùng `render_dialogue.py`, sửa cho một người kể).
7. Chốt style của kênh (thử 2–3 style trên cùng một chương) và lưu "My style".
8. Chạy trọn một tập thật, từ ý tưởng đến file đăng.

**Câu hỏi còn mở**
- Người dựng chương: Claude hay Grok? README của lemo khuyến cáo model khác có thể không tái tạo style tốt. Cần thử cùng một chương với hai model (xem spec, mục 9).
- Tần suất ra tập và ngân sách token chấp nhận được mỗi tập.
- Có đăng cả bản ngang 16:9 không?

---

## 13. Phụ lục: lệnh và vị trí

| Việc | Lệnh / vị trí |
|---|---|
| Thư viện lemo | `~/lemo-opuscar` (clone nông, đã cài gói core và voice) |
| Cập nhật thư viện | `sh ~/lemo-opuscar/plugin/skills/lemo-opuscar/scripts/setup.sh` |
| Build demo | `sh working-space/films/hoang-sa-demo/build.sh` |
| Ảnh xem trước | `node ~/lemo-opuscar/core/render/still.mjs <thư mục> <giây…> --size 1080x1920 --out <thư mục ảnh>` |
| Giọng edge-tts (thử) | `~/lemo-opuscar/.venv/bin/python ~/lemo-opuscar/core/tts/tts_zh.py lines.json out/voice` |
| Dự án cũ | `/Users/tuanngo/Documents/Work/github/ai_postcast_english_learning/AI_voice_project` |
| Tài liệu lemo | `~/lemo-opuscar/DIRECTOR.md`, `TECHNIQUE.md`, `core/README.md`, `styles/<style>/STYLE.md` |
