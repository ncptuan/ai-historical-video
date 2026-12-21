# Spec: kênh câu chuyện kinh doanh đồng hồ (xương sống dự án)

> **Phiên bản:** 1.1.0 (2026-12-14)
> **Dành cho:** chủ kênh và mọi agent làm việc trong repo.
> **Quan hệ:** file này định nghĩa *làm gì*: sản phẩm, dây chuyền, file, cổng duyệt, tiêu chí xong. Luật *làm thế nào* (trung thực, nguồn, giọng, hài, bản quyền) nằm ở [channel-rules.md](../rules/channel-rules.md). Đọc rule trước.
> **Thay thế:** phần "hợp đồng giữa các bước" của [pipeline-spec.md](pipeline-spec.md) 0.1.0. File đó vẫn giữ làm tham chiếu cho các mục chưa đổi (checklist chương, ghép chương, bản đồ, đo token); mục nào hai file khác nhau thì **file này thắng**. Xem mục 9.

---

## 1. Sản phẩm

| Mục | Giá trị |
|---|---|
| Kênh | Kể câu chuyện kinh doanh của các hãng đồng hồ. Chỉ đồng hồ, chưa đa ngành |
| Series đầu | "Lịch sử hình thành thương hiệu": drama, suýt phá sản, đứng dậy, bài học kinh doanh |
| Mục tiêu giai đoạn đầu | Nội dung hay, video đẹp, lượt xem. **Chưa** affiliate, chưa gợi ý mua |
| Công thức mỗi tập | Động lực (cảm xúc) + một bài học kinh doanh dễ nhớ + ít nhất một điểm tranh luận (rule R5) |
| Hình thức | Ảnh bằng chứng thật đặt trên giấy sổ tay, nét mực pick ý, giọng kể. Không hoạt hình |
| Giọng đọc | Tiếng Việt, ElevenLabs, một giọng cố định (chưa chọn) |
| Phụ đề | Không có (chủ kênh chốt 2026-12-15: nhiều chữ trên một màn hình làm rối mắt) |
| Định dạng | 9:16, 1080×1920, 30 fps, −14 LUFS. Bản YouTube: ghép chương, **giữ 9:16** (không có bản ngang) |
| Đơn vị | **Chương** = sản phẩm chính, khoảng 3–5 phút, đăng TikTok, chia theo nhịp truyện (R12). **Đoạn** 30–60 giây: đơn vị dựng và sửa trong chương. **Tập** = các chương của một `PS-xx` gộp lại khi hết nội dung (YouTube, 9:16); không quy định số chương hay độ dài |
| Công cụ dựng | lemo-opuscar (ghim commit `439b98a`) làm render, âm thanh, ghép. Trang dựng tự viết |

## 2. Ba lớp hình, hai kênh tiếp nhận

| Lớp | Vai trò | Nguồn từ |
|---|---|---|
| Ảnh chụp | Sự thật, không chỉnh sửa | Evidence (mục 5) |
| Nét mực | Đen = sự kiện, đỏ = ý kiến. Trên ảnh: đánh dấu/gạch/nối (`marks`; ảnh dày chữ thì chỉ đánh dấu nhẹ, R6.2). Trên giấy trống: vẽ tay nhiều, gồm chữ, mũi tên, sơ đồ và hình minh hoạ (`ink`, R6.1) | `marks` và `ink` trong kế hoạch dựng chương |
| Giọng kể | Cảm xúc, ý kiến, hài | Kịch bản |

Tai nhận 100% nội dung; mắt nhận ý chính và liên kết bằng chứng. Chi tiết: rule R6.

## 3. Vai trò

| Vai | Làm gì | Ai |
|---|---|---|
| Người duyệt | Chốt G1, xem G2, quyết các mục mở | Chủ kênh |
| Biên tập | Research, thu evidence, kịch bản | Claude (mặc định) |
| Người dựng | Viết cấu hình và trang dựng chương, render | Chưa chốt (Claude hoặc model khác) |
| Người review | Kiểm chương theo checklist mục 7 | Claude (khác với người dựng chương đó) |

## 4. Dây chuyền

| # | Bước | Đầu vào | Đầu ra | Cổng | Xong khi | Skill |
|---|---|---|---|---|---|---|
| 1 | Ý tưởng | dòng trong `planning.md` | `brief.md` | | Hãng, thời kỳ, góc kể, "vực sâu" và "cú lật kèo", điểm tranh luận dự kiến | `research-to-planning` (chọn và xếp hạng dòng `PS-xx` vào `planning.md`; `brief.md` chưa có skill) |
| 2 | Hồ sơ hãng (research) | `brief.md` | `research.md` | | Bảng mốc thời gian + trích dẫn gốc **trước**, kể chuyện **sau**. Mỗi claim có nhãn, nguồn, trích dẫn (R3) | `channel-slate-research` (ghi `deep-research/{ID}.md`) · `channel-slate-review` (kiểm lại nguồn, sửa file) |
| 3 | Thu evidence | `research.md` | `evidence/` + `evidence.md` | | Mỗi tấm có nhãn ảnh/chữ, `ref`, mức rủi ro, câu cần pick (R4, R9) | `channel-slate-evidence` (thu ảnh, ghi `evidences/{ID}/evidence.md`) · `channel-evidence-review` (kiểm thư mục evidence với research, bù chỗ thiếu) |
| 4 | Fact-check độc lập | `research.md` (không đọc script) | `factcheck.md` | | Mỗi claim: giữ / sửa / bỏ, có lý do | _chưa có_ (`channel-slate-review` kiểm research, chưa phải fact-check độc lập) |
| 5 | Kịch bản | `research.md`, `factcheck.md`, `evidence.md` | `script/section_NN/script.vi.txt` | | Chỉ dùng claim đã giữ; mỗi câu truy về claim; **tự đứng được khi chỉ nghe**; theo R12; mỗi chương có câu hỏi/điểm tranh luận; có bài học; được thêm ảnh đồng hồ vào `evidence/` (R12.7) 5a (lập kế hoạch và chuẩn bị): `channel-script-planning` (ghi `outline.md`, dừng chờ duyệt; sau duyệt thì kiểm nguồn, bổ sung claim, thu ảnh đồng hồ, ghi bảng "sẵn sàng"; không viết lời; trong `episodes/scenario/{ID}/`) · `channel-script-planning-review` (duyệt `outline.md`, làm mọi chương đủ điều kiện viết; không viết lời). 5b (viết hết các chương một lượt, mỗi chương một thư mục `script/section_NN/`, vào `script.vi.txt` + `script-trace.md`, cập nhật status `✍️ có kịch bản`): `channel-script-write` |
| 6 | Duyệt người xem | `script.vi.txt` | `review.md` | | Danh sách chỗ chán/khó hiểu và đã sửa | `channel-script-viewer-review` (ghi `script/section_NN/evaluation/review.md`, đọc không kèm research) · `channel-script-honesty-check` (đối chiếu từng câu với claim, ghi `script/section_NN/evaluation/script-check.md`) · `channel-script-apply-review` (áp sửa vào `script.vi.txt`) |
| **G1** | **Chốt** | `research.md`, `evidence.md`, `script.vi.txt` | dấu duyệt trong `LOG.md` | **Bắt buộc** | Chủ kênh ghi "duyệt" | _thủ công_ |
| 7 | ~~Dịch phụ đề~~ | | | | Bỏ: video không có phụ đề (R8.2) | _bỏ_ |
| 8 | Chia chương + kế hoạch nét | script, `evidence.md` | `chapters.json` | | Chương khoảng 3–5 phút (theo nhịp truyện, không cắt cứng), chia đoạn 30–60 s, cắt ở ranh giới câu; mỗi câu có `marks` (mục 6) | `channel-video-plan` (ghi `episodes/scenario/{ID}/script/section_NN/chapters.json` + `plan.md`, mỗi chương một cặp trong thư mục chương; không render; chờ chủ kênh duyệt) · `channel-video-plan-review` (duyệt `plan.md` và `chapters.json`, sửa phần nguồn cho phép) |
| 9 | Giọng đọc | `script.vi.txt`, `chapters.json` | `voice/*` (hiện: `voice.mp3` + `voice-parts/` trong thư mục chương) | | Một lượt cho cả chương (ElevenLabs), cắt câu theo mốc whisper; Edge/Azure gen từng câu; nghe lại từng chương | `working-space/tools/voice/render_voice.py` (`--mode longtake` mặc định cho ElevenLabs) + `tools/align/align_longtake.py`; xem `tools/voice/readme.md` |
| 10 | Dựng chương | chương, voice, evidence, rule | `chapters/NN/` + `chuong_NN.mp4` (hiện: `video-parts/seg_NN.mp4` + `video.mp4` trong thư mục chương) | | Qua checklist mục 7 | `channel-video-render` (căn từ nét mực, vẽ `doodles.py`, render từng đoạn, ghép thành `video.mp4`) |
| **G2** | **Xem chương** | `chuong_NN.mp4` | dấu duyệt trong `LOG.md` | **Bắt buộc** | Chủ kênh xem | _thủ công_ |
| 11 | Ghép tập | các `chuong_NN.mp4` | `final/tap.mp4` | | Nối mượt (pipeline-spec 6.3) | _chưa có_ (`channel-video-render` mới ghép các đoạn trong một chương) |
| 12 | Đăng | `final/` | `publish/*` | | Mô tả, thumbnail, tiêu đề | _chưa có_ |

Điểm khác với pipeline-spec 0.1.0: **thêm bước 3 (thu evidence)**, bỏ khâu hoạt hình, bước chia chương gắn thêm `marks`.

## 5. Cấu trúc thư mục

```text
working-space/
├── docs/                 # spec (file này), kiến trúc, pipeline-spec (tham chiếu)
├── rules/                # channel-rules.md
├── channel_planning/
│   ├── phrase_01_planning.md      # bảng kế hoạch, mã PS-xx
│   └── deep-research/{ID}.md      # research (bước 2)
├── episodes/
│   ├── evidences/{ID}/            # ảnh + evidence.md (bước 3, và ảnh đồng hồ thêm ở bước 5)
│   └── scenario/{ID}/             # kịch bản (bước 5–6)
│       ├── outline.md             # kế hoạch chương, chủ kênh duyệt trước khi viết
│       ├── script/section_NN/     # mỗi chương một thư mục (skill channel-script-write)
│       │   ├── script.vi.txt      # lời thu âm: mỗi dòng `Narrator: [tag] lời đọc`
│       │   ├── script-trace.md    # mỗi câu dựa vào claim và ảnh nào
│       │   ├── chapters.json      # kế hoạch dựng của chương này (bước 8, channel-video-plan)
│       │   ├── plan.md            # bảng kế hoạch để chủ kênh đọc (bước 8)
│       │   └── evaluation/        # đánh giá của chương này
│       │       ├── review.md      # channel-script-viewer-review
│       │       ├── script-check.md # channel-script-honesty-check
│       │       └── plan_review.md # channel-video-plan-review
│       └── LOG.md
│   # các bước sau (chưa có, vị trí chưa chốt): voice/, chapters/NN/ (trang dựng, mix.py, build.sh, out/), final/, publish/
└── watch-kit/            # DỪNG (mục 9)
```

Các mục 6–7 dưới đây nói `research.md`, `evidence.md`, `factcheck.md`: đó là tên vai trò, file thật nằm ở đường dẫn trên. `factcheck.md` (bước 4) chưa có skill; khi có sẽ đặt cạnh `script.vi.txt`.

## 6. Định dạng file

**`research.md`**: mỗi claim một dòng.

```
| id | claim | nhãn | nguồn | trích dẫn gốc |
| c01 | ... | chắc chắn / theo hãng / tranh cãi / truyền thuyết / chưa kiểm chứng | URL hoặc sách+trang | "..." |
```

Kèm một bảng **mốc thời gian** ở đầu file, và danh sách **điểm tranh luận** (loại 1–5, R5).

**`evidence.md`**: mỗi tấm một dòng.

```
| id | file | loại | mục đích | câu cần pick | ref | rủi ro | đọc được ở 9:16 | … | đúng vật? |
| e01 | evidence/e01.png | quảng cáo | chữ / ảnh | "What could be a finer investment?" | <nơi lấy> | thấp / trung bình / cao | có / chưa kiểm | … | đúng vật / cùng mẫu / minh hoạ (ảnh đồng hồ); không áp dụng (còn lại) |
```

Quy tắc: `mục đích` chỉ một giá trị. `mục đích = chữ` thì `câu cần pick` bắt buộc và `đọc được ở 9:16 = có` mới vào kịch bản.

**`chapters.json`**

```json
{
  "episode": "001-ten-hang",
  "lang_voice": "vi",
  "chapters": [
    {
      "id": "01",
      "title": "...",
      "lines": [
        {
          "id": "01-1",
          "vi": "câu tiếng Việt",
          "claims": ["c01"],
          "kind": "fact",
          "marks": [
            { "evidence": "e01", "type": "circle", "target": "1949", "ink": "black", "at": "keyword" }
          ]
        }
      ],
      "est_seconds": 240
    }
  ]
}
```

- `kind`: `fact` hoặc `opinion`. `opinion` thì mọi `marks` dùng `ink: red`, và lời đọc có "theo mình".
- `marks.type`: `circle` (chỉ cho mục tiêu nhỏ, đứng riêng) / `underline` / `highlight` (dải mảnh nửa trong suốt, cho ảnh hoặc bảng dày chữ, R6.2) / `link` (nối hai bằng chứng). `at: "keyword"`: nét xuất hiện trước hoặc cùng từ khoá (R6, một lời một nét).
- `marks` có thể rỗng cho câu chuyển ý.
- `ink` (tuỳ chọn, trên câu mà nhóm bắt đầu): nét vẽ độc lập trên giấy, `[{id, start, w, h, items}]`; `items` là chữ hoặc hình (`line`, `arrow`, `curve`, `wave`, `circle`, `rect`, `cross`, `path`, `watch`, `bank`, và từ 2026-12-21: `person`, `factory`, `house`, `coin`, `stack`, `document`, `gear`, `question`, `check`, `magnifier`, `clock`, `timeline`, `scales`, `star`, `bolt`, `brace`) với `t0`/`t1` tuyệt đối. Không viết tay: sinh bằng `doodles.py` của chương (thư viện `tools/render/ink.py`). Cùng câu có thể có `frame` (id ảnh + nhóm để camera `ink` khung chung) và `lands[].w/dx/same_row` để đặt ảnh nhỏ cạnh nhau.
- Mỗi chương một file: `chapters.json` nằm trong `scenario/{ID}/script/section_NN/` và mảng `chapters` chỉ có một phần tử (`id` = `NN`). Không gộp nhiều chương vào một file.

`voice/dur.json`: thời lượng từng câu (giây), dạng `{ "01-1": 4.786 }`.

## 7. Chương: tiêu chí và checklist review

Giữ thông số kỹ thuật và ghép chương của [pipeline-spec 6.1, 6.3](pipeline-spec.md), thêm/đổi các mục dưới đây. Người review điền *đạt / không đạt / ghi chú*.

**Trung thực**
- [ ] Mỗi câu truy được về claim trong `research.md`; không claim ngoài file.
- [ ] Câu `opinion` có nói "theo mình" và dùng nét đỏ; câu `fact` không dùng nét đỏ.
- [ ] Claim `theo hãng`, `chưa kiểm chứng`, `tranh cãi`, `truyền thuyết` đều được nói rõ trong lời.
- [ ] Không có chi tiết cảm tính không nguồn; cảnh tái hiện có nhãn "minh hoạ giả định".

**Evidence**
- [ ] Mỗi ảnh có `ref` viết tay dưới ảnh; không có nguồn "chưa xác định".
- [ ] Ảnh không bị chỉnh sửa nội dung.
- [ ] Evidence `chữ`: đọc được ở kích thước điện thoại; câu pick đã zoom đủ lớn.
- [ ] Tấm chìm (nền) mờ; chỉ tấm đang pick sắc nét. **Không bao giờ mờ** (chủ kênh chốt 2026-12-16, PS-01 ch.5): ảnh đang có nét khoanh/gạch trong câu (kể cả hai ảnh cùng được pick: `focus` là mảng), và ảnh minh hoạ (`lands[].w`). Cái gì đang được vẽ viết lên thì phải sắc nét.
- [ ] Ảnh minh hoạ (đồng hồ…) nhỏ (`lands[].w` ≈ 380, không để ảnh dọc cao 1000) và nằm trọn khung cùng ảnh đang pick: câu có ảnh minh hoạ dùng camera `out`, không `in` (zoom vào nét làm ảnh minh hoạ ra khỏi khung hoặc to tràn màn hình).
- [ ] Không chớp cảnh: trong một cụm câu liền nhau (ảnh minh hoạ nối tiếp) giữ một kiểu camera, không đổi `in`/`out` xen kẽ từng câu.

**Nét mực và đồng bộ**
- [ ] Mỗi ý lớn một nét; nét không bao giờ trễ so với từ khoá.
- [ ] Nét chỉ nhặt ý, không chép cả câu.
- [ ] Zoom in vào chi tiết, zoom out ở cảnh quy mô.

**Nghe-không-nhìn**
- [ ] Nghe riêng phần tiếng: nắm đủ nội dung, không câu nào phụ thuộc vào hình.
- [ ] Xem riêng phần hình tắt tiếng (không phụ đề): hiểu được ý chính qua ảnh, nét mực và dòng nguồn.

**Âm thanh**
- [ ] SFX giấy/bút nhỏ hơn giọng (`SFX_LEVEL` = 0.385 trong `tools/render/mix_part.py`; nghe thử đoạn nhiều nét mực); −14 LUFS; true peak ≤ −1 dB.

**Hài** (nếu có)
- [ ] Chỉ đùa vào lời quảng cáo, quyết định, tình huống; không đùa người chịu thiệt.

Các mục còn lại (1080×1920, 30 fps, khung đen, `build.sh` chạy lại được, `CREDITS`, `TREATMENT.md`) giữ nguyên như pipeline-spec 6.1–6.2.

## 8. Đo token

Giữ nguyên [pipeline-spec mục 8](pipeline-spec.md): mỗi bước ghi `LOG.md`, sau 3 chương tính trung bình, chủ kênh đặt ngân sách sau khi có số.

## 9. Thay đổi so với tài liệu cũ (đọc khi thấy mâu thuẫn)

| Tài liệu cũ nói | Hiện hành |
|---|---|
| Kênh kể lịch sử Việt Nam (demo Hoàng Sa) | Kênh kể kinh doanh đồng hồ. Hoàng Sa chỉ còn là demo kỹ thuật, **không đăng** |
| Hoạt hình 2D vẽ bằng code; style `stick-explainer` | Ảnh bằng chứng + nét mực + giọng kể. Không hoạt hình |
| `watch-kit` vẽ đồng hồ (Daytona, Submariner) | **Dừng.** Đồng hồ là ảnh thật làm evidence. Giữ thư mục làm tham chiếu, không phát triển thêm |
| Nhãn claim: chắc chắn / tranh cãi / truyền thuyết | Thêm: theo hãng, chưa kiểm chứng, ý kiến |
| Pipeline không có bước thu evidence | Thêm bước 3 |
| Không quy định điểm tranh luận | Mỗi tập ≥ 1, ưu tiên loại 3–5 |
| "Không vẽ khuôn mặt nhân vật thật; dùng người que" | Ảnh người thật được dùng làm evidence (theo mức rủi ro R9); vẫn không vẽ khuôn mặt giả |
| Demo 24 fps | Chuẩn là 30 fps. Demo chưa theo |
| Giọng đọc demo: macOS `say` | Chỉ để thử. Bản đăng dùng ElevenLabs |

Quy tắc chung: tài liệu brainstorm mới nhất thắng pipeline-spec; file này và rule thắng cả hai.

## 10. Việc còn mở (theo thứ tự nên làm)

| # | Việc | Ai quyết |
|---|---|---|
| 1 | Chọn hãng và tập đầu tiên | Chủ kênh |
| 2 | Kiểm bản quyền các ảnh định dùng (Patek 1949 và ảnh khác) | Chủ kênh, Claude hỗ trợ tra |
| 3 | Kiểm độ rõ chữ evidence ở 9:16 với ảnh thật độ phân giải đủ | Thử ở tập đầu |
| 4 | Tách trang dựng demo thành **bộ khung đọc `chapters.json`** (ảnh, nét, lời → video). Bản đầu có thể là một file cấu hình | Người dựng |
| 5 | Chọn giọng ElevenLabs; viết lại script thu giọng cho một người kể | Chủ kênh |
| 6 | Chạy trọn một tập thật để thử các mô-típ chưa thử: mật độ bàn, nét mực biểu cảm, zoom out cuối tập | Cả hai |
| 7 | Viết quy tắc hài chi tiết; chính sách tên riêng | Sau tập đầu |
| 8 | Skill biên tập: `research → evidence → factcheck → script → review` | Sau tập đầu |
| 9 | Người dựng: Claude hay model khác (bake-off) | Chủ kênh |
| 10 | Kiểm tra giọng Việt thay `asr_check.py`; bản 16:9; ngân sách token | Sau khi đo |

## 11. Nhật ký thay đổi

| Ngày | Thay đổi |
|---|---|
| 2026-12-15 | Bỏ phụ đề tiếng Anh: bỏ bước 7 (dịch), `tap.en.srt`, trường `en` và `lang_subtitle`, R8.2 và R8.4 cũ. Lý do: quá nhiều chữ trên một màn hình |
| 2026-12-15 | Cập nhật bảng dây chuyền (mục 4): thêm skill `channel-slate-evidence`, `channel-evidence-review`, `channel-script-planning-review`, `channel-video-plan-review`, `channel-video-render`; ghi đầu ra thực tế của bước 9–10 |
| 2026-12-15 | v1.1.0: thêm `ink` (nét vẽ trên giấy) vào `chapters.json`, thư viện `tools/render/ink.py`, camera `ink` |
| 2026-12-14 | v1.0.0: tổng hợp từ hai brainstorm và pipeline-spec 0.1.0 |
