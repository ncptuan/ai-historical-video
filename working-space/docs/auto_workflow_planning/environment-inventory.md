# Kiểm kê môi trường cần có trên runner

Ngày lập: 2026-12-18. Nguồn: đọc mã trong repo, đọc `~/lemo-opuscar` và hai venv trên máy bạn. Chưa cài hay chạy thử gì trên Linux. Mọi mục "trên Linux" là dự kiến, cần thử.

Thuộc kế hoạch [planning.md](planning.md), giai đoạn 1.

## Phát hiện chính

**Render video phụ thuộc một dự án nằm ngoài repo: `~/lemo-opuscar`.** Các script render ([build_part.py](../../tools/render/build_part.py), `build_module.py`, `build_side.py`, `build_thumbnail.py`) gọi `node core/render/still.mjs` và `video.mjs` trong thư mục đó. Repo này không chứa nó. Runner clone repo sẽ không có nó, nên phải cài riêng.

Về `lemo-opuscar` (đọc trên máy bạn):
- Là dự án mã nguồn mở của người khác: `https://github.com/lemomo-ai/lemo-opuscar`. Máy bạn đang ở commit `439b98a`, bằng `origin/main`, không có thay đổi cục bộ (`git status` sạch).
- Đây là bản clone "sparse" (bỏ qua demo, ảnh lớn), do script `setup.sh` của nó tạo ra (`lemo.managed=true`). Mỗi lần chạy `setup.sh`, nó **cập nhật về `main` mới nhất của upstream**. Nếu upstream đổi, render của bạn có thể đổi hoặc hỏng mà bạn không biết. Cần ghim đúng commit trên server.
- Dùng Node 20 trở lên (máy bạn: v22.11.0), `playwright-core` và `three`. Playwright dùng một trình duyệt không đầu (`chromium_headless_shell`, đã cài ở `~/Library/Caches/ms-playwright`, khoảng 198 MB, bản cho Mac chip Apple). Linux cần bản Linux của trình duyệt này và các thư viện hệ thống đi kèm.
- Có venv riêng `~/lemo-opuscar/.venv` (khoảng 339 MB). Script trộn tiếng [mix_part.py](../../tools/render/mix_part.py) chạy bằng Python của venv này (dùng `numpy`, `scipy`, `soundfile`). Venv này chứa file nhị phân của Mac (`_cffi_backend...darwin.so`), không chép sang Linux được, phải tạo lại.
- Giấy phép (đọc `LICENSE`, không phải lời khuyên pháp lý): code dưới MIT; tài liệu dưới CC BY-NC 4.0 nhưng có quyền bổ sung cho phép dùng để làm phim, kể cả phim thương mại; "phim bạn làm là của bạn, kể cả thương mại, không cần ghi công". Phần chất liệu bên thứ ba (font, nhạc, ảnh) theo giấy phép riêng. Nên đọc lại trước khi kiếm tiền từ kênh.

## Bảng thành phần

| Thành phần | Dùng ở đâu | Trên máy bạn | Trên runner Linux (dự kiến) | Việc cần làm |
|---|---|---|---|---|
| Python 3.12 | mọi script | 3.12.11 / 3.12.13 | cài 3.12 | ghim phiên bản |
| `numpy`, `scipy`, `soundfile` | trộn tiếng (`mix_part.py`, `mix_module.py`) | trong `lemo-opuscar/.venv` | cài bằng pip; `soundfile` cần thư viện hệ thống `libsndfile` | viết `requirements.txt` ghim phiên bản |
| `ffmpeg`, `ffprobe` | gần như mọi bước render và ghép (31 chỗ gọi) | ffmpeg 9.1 (Mac) | bản của Linux có thể khác phiên bản | dùng bản tĩnh ghim phiên bản, thử các filter đang dùng (như `geq` trong `pillarbox.sh`) |
| Node 20+ | `lemo-opuscar` | v22.11.0 | cài Node 22 | ghim |
| `lemo-opuscar` | render khung hình, video | commit `439b98a` | clone và ghim đúng commit, `npm ci` | viết script cài, không dùng `setup.sh` cập nhật tự động |
| Trình duyệt không đầu (Playwright) | `still.mjs`, `video.mjs` | bản Mac chip Apple | `playwright install` bản Linux, kèm thư viện hệ thống (`install-deps`) | thử; ghi nhận render nhanh hay chậm |
| `mlx-whisper` | căn từ (`transcribe_words.py`, `align_longtake.py`) | trong `~/.venvs/align` (`mlx` 0.32.5, `mlx-whisper` 0.4.3) | **không chạy được** (chỉ cho chip Apple) | thay bằng `faster-whisper` (đã có trong yêu cầu giọng của `lemo-opuscar`, `ctranslate2` có trong venv của nó) |
| Vbee | `vbee_tts.py` | chỉ dùng thư viện chuẩn (`urllib`) | không cần cài thêm | cần `VBEE_TOKEN`, `VBEE_APP_ID` trong Secrets |
| `edge_tts` | chỉ khi `--engine edge` | tuỳ chọn | không cần | bỏ qua |
| Font | trang HTML khi render | `PatrickHand.ttf` nằm trong repo (`tools/render/assets`) và `lemo-opuscar/core/fonts` | phải có đủ font tiếng Việt và ký tự đặc biệt; runner không có sẵn như Mac | kiểm các font mà trang HTML gọi; font hệ thống thiếu thì dùng font đóng gói; so sánh hình ảnh Mac và Linux |
| Claude Code CLI | mọi bước dùng skill | đã cài | `claude-code-action` tự cài | không |
| `rclone` | đẩy và tải file R2 | chưa có | cài khi chạy | thêm vào bước cài |
| `git`, `curl` | cơ bản | có | có sẵn | không |

Các skill `bmad-*` dùng `jinja2`, `yaml`, `tiktoken`: không thuộc đường ống kênh, **không cần cài** trên runner.

Các script kiểm tra của skill kênh (như `check_evidence.py`, `check_outline.py`) chỉ dùng thư viện chuẩn, không cần cài thêm.

## Điểm rủi ro

1. **Hình ảnh Linux có thể khác Mac** (font, làm mượt chữ, trình duyệt). Cần thử: render cùng một chương trên hai nơi, so sánh khung hình.
2. **Căn từ bằng `faster-whisper` trên CPU** có thể chậm và kết quả mốc từ có thể khác `mlx-whisper`. Ảnh hưởng đến độ khớp nét mực với lời. Cần thử trên một chương: so tốc độ và so `words.json`.
3. **Render song song** (`--workers 4`) trên runner 2 lõi có thể chậm; có thể phải giảm số worker.
4. **Ghim phiên bản** (commit của `lemo-opuscar`, ffmpeg, Node, các gói Python) để kết quả không đổi giữa các tuần.
5. **Chép `lemo-opuscar` sang repo hay clone ngoài?** Nên clone ghim commit thay vì chép vào repo (dự án lớn, có giấy phép riêng). Cần xác nhận phần nào của thư viện thật sự được dùng, để cài gọn (clone sparse, bỏ phần không cần).
6. **Thu thập evidence (skill `channel-slate-evidence`)** dựa vào công cụ web của Claude, không phải thư viện cài sẵn. Chưa kiểm xem chúng có chạy được trong `claude-code-action` không (ví dụ tìm kiếm web, đọc PDF), và một số trang như Hodinkee chặn tải tự động. Cần thử khi chạy giai đoạn 1.

## Đã làm (2026-12-18)

Các file nằm ở [working-space/tools/ci/](../../tools/ci/):

| File | Nội dung |
|---|---|
| `lemo.pin` | Địa chỉ repo và **mã commit ghim** của `lemo-opuscar`: `439b98af08b04400f8fd8a8dd19cd773c0c96532`. Runner clone repo rồi checkout đúng commit này. |
| `requirements-render.txt` | Python cho trộn tiếng, ghim `numpy 2.5.5`, `scipy 1.18.1`, `soundfile 0.14.0`, `soxr 1.2.0`, `pillow 13.0.0`, `fonttools 4.69.1` (lấy đúng phiên bản trong venv của `lemo-opuscar` trên máy bạn). |
| `requirements-align-linux.txt` | Căn từ trên Linux: `faster-whisper 1.2.1`, `ctranslate2 4.9.3`, `numpy 2.5.5`. Chưa kiểm chứng. |
| `setup-env.sh` | Script cài và kiểm tra, các bước `system`, `lemo`, `align`, `rclone`, `check`. |

Kết quả đã chạy thử **trên Mac của bạn** (không phải Linux):
- `sh -n setup-env.sh`: cú pháp đúng.
- `sh setup-env.sh check`: đạt (git, node 22.11, ffmpeg 9.1, `lemo-opuscar` đúng commit ghim, `numpy/scipy/soundfile` import được, `mlx-whisper` có, trình duyệt Playwright mở và đóng được). Chỉ thiếu `rclone`.
- `sh setup-env.sh system lemo align rclone`: không đổi gì trên máy (đã kiểm: `git status` của `lemo-opuscar` sạch, `node_modules` và `.venv` giữ nguyên). Trên Mac script chỉ báo, không cài đè.

**Chưa chạy được trên Linux**, nên các nhánh `Linux` của script (apt, `playwright install --with-deps`, tạo venv, cài `faster-whisper`, cài `rclone`) chưa được thử. Chúng sẽ được thử lần đầu trên một workflow tạm trên GitHub Actions.

Chọn cách cài khác với script của chính `lemo-opuscar` (`setup.sh`) vì `setup.sh` cập nhật về `main` mới nhất mỗi lần chạy, không ghim phiên bản. Script của mình dùng `npm ci` (theo `package-lock.json`) và đúng commit ghim.

Cần chú ý:
- `git clone --depth 1 --filter=blob:none` rồi `fetch` đúng SHA: cách này phụ thuộc việc GitHub cho phép tải một commit theo mã. GitHub thường cho phép, nhưng chưa thử trên repo này.
- Phụ thuộc vào kho gốc: nếu tác giả xoá repo hoặc ghi đè lịch sử, commit ghim có thể không tải được nữa. Cách phòng: tạo một bản fork dưới tài khoản của bạn và ghim vào đó (cần bạn quyết định).
- Ngoài GitHub, bước cài còn tải gói npm, trình duyệt của Playwright và gói pip, nên cần mạng ra ngoài tới các kho đó.

## Kết quả chạy `env-test` lần 1 trên runner Linux (2026-12-18)

Chạy tay, commit `a25bd65`, **thành công**. Tổng thời gian 1 phút 47 giây (job 1 phút 37 giây), không dùng cache. Cài môi trường mất 59 giây. Mỗi lần chạy tốn khoảng 2 phút runner Linux.

| Mục | Kết quả |
|---|---|
| Hệ điều hành và công cụ | git 2.56.1, node 22.24.0, npm 10.9.9, Python 3.12.16 |
| `ffmpeg`, `ffprobe` | **8.0.1** (Ubuntu), trên máy Mac là 9.1. Có đủ `geq`, `libmp3lame`, `libx264`, `aac` |
| `lemo-opuscar` | đúng commit ghim `439b98a` |
| Trộn tiếng | `numpy 2.5.5`, `scipy 1.18.1`, `soundfile 0.14.0` import được |
| Căn từ | `faster-whisper 1.2.1` import được; tải và nạp model `large-v3-turbo` mất 24 giây |
| Trình duyệt Playwright | mở và đóng được |
| `rclone` | **v1.60.1** (bản cũ từ apt) |
| Font hệ thống | 361 font; trong 8 họ font tiếng Việt đầu tiên in ra chỉ thấy DejaVu và Free (chưa thấy Noto, do chỉ in 8 dòng đầu) |
| Máy | 2 lõi CPU, RAM 7 GB, đĩa trống 9,9 GB (đo sau khi cài) |

Điều chưa được chứng minh bởi lần chạy này:
- **Tốc độ và độ chính xác của căn từ** (mới chỉ nạp model, chưa phiên âm file nào).
- **Render ra hình đúng như Mac không** (chưa render gì; mới kiểm được trình duyệt mở được). Font mà các trang HTML thật sự dùng cần so sánh riêng.
- **Mức dùng đĩa khi render thật:** chỉ còn khoảng 9,9 GB trống sau khi cài, trong khi mỗi chương có video-parts vài trăm MB và cần tải thêm voice và evidence về.

Lưu ý:
- `rclone` 1.60.1 khá cũ (2022). Mình nhớ nó đã hỗ trợ Cloudflare R2 nhưng chưa chắc; nếu không thì cài bản mới từ trang chính thức của `rclone`.
- Cảnh báo "unauthenticated requests to the HF Hub": tải model từ Hugging Face không có token bị giới hạn tốc độ. Khi chạy hàng tuần nên đặt `HF_TOKEN` (miễn phí) vào Secrets, hoặc lưu model vào cache của Actions hoặc R2.
- `ffmpeg` Linux (8.0.1) khác Mac (9.1): hình và âm thanh render ra có thể lệch rất nhỏ. Cần so sánh khi render thật.

## Kết quả `align-test` lần 3 trên Linux (2026-12-18): đạt

Căn từ PS-02 chương 02 (37 câu, 163,3 giây âm thanh) bằng `faster-whisper 1.2.1` trên runner 2 lõi, so với `words.json` làm bằng `mlx-whisper` trên Mac. Phiên bản: `av 18.1.1`, `ctranslate2 4.9.3`, `numpy 2.5.5`, `onnxruntime 1.32.0`, `tokenizers 0.23.3`.

| Mục | Kết quả |
|---|---|
| Thời gian | 486 giây cho 163,3 giây âm thanh, tức khoảng 3 giây chạy cho mỗi giây âm thanh |
| Số câu | 37 và 37, trùng |
| Số từ | Mac 571, Linux 570; khớp chữ 555 từ (97,2%) |
| Lệch thời điểm bắt đầu từ | trung bình 0,003 giây, trung vị 0 |
| Lệch thời điểm kết thúc từ | trung bình 0,001 giây, p95 0,02 giây, lớn nhất 0,08 giây |
| Câu lệch nhiều nhất | `s_011` (4 từ so với 5 từ, khớp 2 từ, lệch thời điểm lớn nhất 0,2 giây) |

Đánh giá: **đạt**.
- `apply_alignment.py` lấy thời điểm nét mực = thời điểm của từ khoá đầu tiên trừ 0,3 giây (`PAD`). Độ lệch thời điểm (lớn nhất 0,2 giây, thường vài phần nghìn giây) nhỏ hơn đáng kể so với khoảng đệm này. Các từ nghe khác chữ (khoảng 3%) được nội suy giữa hai từ khớp gần nhất, và công cụ đã có báo cáo `interp` cho trường hợp đó.
- Về thời gian: tốc độ khoảng 3 giây mỗi giây âm thanh. Với PS-02 (ba chương, tổng khoảng 8 phút âm thanh) mất khoảng 25 phút. Chấp nhận được khi chạy buổi tối.
- Giới hạn của phép thử: chỉ một chương, giọng đọc từng câu (đường `transcribe_words.py`), và so sánh với kết quả Mac chứ không phải đáp án chuẩn. Đường `align_longtake.py` (giọng đọc một lượt của ElevenLabs) chưa thử, nhưng luồng tự động dùng Vbee từng câu nên ít ảnh hưởng.
- Lần chạy 2 lỗi do `av` không ghim; sau khi ghim `av==18.1.1` thì chạy được.

## Kết quả `render-test` trên Linux (2026-12-18): đạt về chất lượng, chậm hơn Mac khoảng 9 lần

Render đoạn 1 của PS-02 chương 01 (49,7 giây video, 1.080x1.920, 30 khung hình/giây) trên runner Linux 2 lõi, RAM 7 GB. So với bản render trên Mac của cùng dữ liệu (Mac chạy trong thư mục tạm, không đụng file của chủ kênh).

| Mục | Mac (11 lõi) | Linux (2 lõi) |
|---|---|---|
| Cài môi trường | | 53 giây |
| Xuất 3 ảnh kiểm tra | 2 giây | 2 giây |
| Render cả đoạn (hình, tiếng, ghép) | 30 giây | **264 giây** (gấp khoảng 8,8 lần) |
| Số khung hình / thời lượng | 1.491 / 49,70 giây | 1.491 / 49,70 giây |
| Âm lượng | -14,0 LUFS, đỉnh -5,2 dBFS | -14,0 LUFS, đỉnh -5,2 dBFS |
| Dung lượng video đoạn | 10,6 MB | 11,3 MB |
| Tổng thời gian job | | 5 phút 34 giây (cả lượt 5 phút 42 giây) |

So sánh hình:
- Ảnh kiểm tra (3 ảnh): độ lệch trung bình khoảng 1/255; chỉ 0,4–0,7% điểm ảnh lệch hơn 16 mức và 0,07–0,27% lệch hơn 48 mức. Ảnh lệch khuếch đại cho thấy sai khác chỉ nằm ở **viền chữ** (làm mượt cạnh chữ khác nhau giữa hai trình duyệt), bố cục, font, ảnh evidence và nét mực đều đúng chỗ. Xem trực quan ảnh Linux: chữ tiếng Việt viết tay, tài liệu, nét gạch, mũi tên đúng.
- Khung hình lấy từ video (giây 8, 25, 45): độ lệch trung bình 1,2–2,2/255. Khung ở giây 8 lệch nhiều hơn (2,3% điểm ảnh lệch hơn 16), có thể do chuyển động camera hay nét mực lệch một khung; chưa xem kỹ.
- Âm thanh: RMS của phần khác biệt chỉ bằng khoảng 0,45% RMS tín hiệu (khoảng -47 dB). Gần như giống hệt.

Kết luận: **chất lượng chấp nhận được**, runner Linux dùng được cho render. Cái giá là thời gian:
- Khoảng 5,3 giây render cho mỗi giây video. PS-02 có khoảng 8 phút video (3 chương), render mất khoảng 44 phút, cộng căn từ khoảng 25 phút, cộng cài và các bước khác: giai đoạn video khoảng 1 đến 1,5 giờ. Nằm dưới giới hạn 6 giờ mỗi job; tiền runner khoảng $0,006 mỗi phút (khoảng $0,5 mỗi tuần), nằm trong khoản miễn phí hàng tháng.
- Có thể rút ngắn bằng cách chia các đoạn (seg) thành nhiều job chạy song song, nhưng chưa cần.

Chưa thử:
- Các phần render khác: video giới thiệu và kết (`build_module`, `build_side`), thumbnail (`build_thumbnail.py`), ghép video dài và short (`channel-publish-*`, dùng ffmpeg, cả bộ lọc `geq` của `pillarbox.sh`). Sẽ thử trong giai đoạn 3 của luồng.
- Một đoạn dài hơn, hoặc nhiều đoạn liên tiếp (chạy lâu có gặp vấn đề bộ nhớ hay đĩa không; runner chỉ còn khoảng 9,9 GB trống).

## Việc cần làm tiếp

- [x] Tạo file yêu cầu cài đặt ghim phiên bản.
- [x] Viết script cài môi trường (ghim commit `lemo-opuscar`).
- [ ] Quyết định phương án dự phòng cho `lemo-opuscar` (giữ nguyên, fork, bản nén ở R2, hay repo riêng): giải thích và khuyến nghị ở [../lemo-opuscar-fork.md](../lemo-opuscar-fork.md). Chủ kênh sẽ tìm hiểu rồi quyết định sau.
- [ ] Dùng cache của Actions (khoảng 10 GB mỗi repo, tính riêng với artifact) cho `node_modules`, trình duyệt Playwright và venv, khoá theo hash của `lemo.pin` và các file yêu cầu, để mỗi lượt không phải cài lại từ đầu.
- [x] Workflow tạm [.github/workflows/env-test.yml](../../../.github/workflows/env-test.yml) (2026-12-18, **đã chạy thành công**, kết quả ở mục trên): chạy `setup-env.sh` trên `ubuntu-latest`, ghi thời gian cài, kết quả `check`, kiểm filter ffmpeg (`geq`, `libmp3lame`, `libx264`), font tiếng Việt và nạp thử model `faster-whisper`. Không gọi Claude, không dùng R2, không ghi vào repo. Chạy tay trên tab Actions của GitHub (máy này không có `gh`).
- [x] Adapter căn từ: [whisper_backend.py](../../tools/align/whisper_backend.py), nối vào `transcribe_words.py` và `align_longtake.py` (2026-12-18). Mac dùng `mlx-whisper` như cũ; kiểm trên Mac với một câu của PS-02: kết quả giống hệt gọi `mlx_whisper` trực tiếp. Nhánh Linux (`faster-whisper`) chưa chạy.
- [ ] Thử nghiệm so sánh Mac và Linux: render một chương, căn từ một chương trên Linux, so khung hình và `words.json`, ghi thời gian. Cần đưa các file media đầu vào (voice) lên nơi runner tải được, nên làm sau khi có R2.
- [ ] Đọc lại giấy phép `lemo-opuscar` kỹ trước khi kiếm tiền từ kênh, ghi nhận phần cần ghi công (nếu có).
