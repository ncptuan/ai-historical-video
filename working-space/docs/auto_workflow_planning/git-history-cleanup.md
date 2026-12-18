# Dọn sạch lịch sử git (xoá media khỏi các commit cũ)

Ngày lập: 2026-12-18. Trạng thái: **hướng dẫn, chưa chạy lệnh nào**. Các lệnh bên dưới chưa được thử trên repo này. Người chạy là chủ repo.

Thuộc kế hoạch [planning.md](planning.md), giai đoạn 1 (chuẩn bị repo). Không chặn việc xây workflow: workflow clone nông (`fetch-depth: 1`) thì lịch sử nặng ít ảnh hưởng. Làm để repo gọn, clone nhanh, và để file media không nằm trong git nữa.

## Tình trạng hiện tại (đo ngày 2026-12-18)

- Remote: `origin` = `git@github.com:ncptuan/ai-historical-video.git`. Chỉ có nhánh `main`, 68 commit.
- `.git` nặng khoảng 2,26 GiB, toàn bộ là object rời, chưa đóng gói (`size-pack: 0`). Nên kích thước thật sau khi đóng gói có thể nhỏ hơn con số này. Video nén ít, nên không kỳ vọng giảm nhiều.
- Dung lượng blob trong lịch sử theo thư mục:

| Thư mục | Dung lượng (tổng các phiên bản) |
|---|---|
| `working-space/episodes/scenario` | khoảng 2.159 MB |
| `working-space/publish/media` | khoảng 192 MB |
| `working-space/episodes/evidences` | khoảng 59 MB |
| `working-space/films/demo-so-tay-bang-chung` | khoảng 48 MB |
| `working-space/publish/module` | khoảng 29 MB |
| `working-space/films/hoang-sa-demo` | khoảng 25 MB |

- File lớn nhất: `publish/media/PS-01/long/video.mp4` (2 phiên bản, khoảng 94–96 MB), và nhiều phiên bản của `video-parts/all.video.mp4` (30–43 MB mỗi phiên bản).
- Lưu ý: cùng một file bị commit nhiều lần (ví dụ `all.video.mp4` của PS-01 section_01 có ít nhất 5 phiên bản), nên lịch sử to hơn nhiều so với thư mục hiện tại.
- Hiện có thay đổi chưa commit (xem mục "Trước khi làm").
- Máy chưa có `git-filter-repo` (chưa cài). Git là 2.39.5.

## Cái gì sẽ mất, cái gì giữ

Viết lại lịch sử là **không hoàn tác được trên remote** sau khi push ghi đè (trừ khi có bản sao lưu).

- Mất: mọi phiên bản cũ của các file media bị loại, ở mọi commit.
- Đổi: **mã (SHA) của mọi commit đều đổi**. Các chỗ trong docs, log hay ghi chú có ghi mã commit cũ (ví dụ `4e3b343`) sẽ không còn trỏ đúng. Nên tìm trước.
- Giữ: toàn bộ văn bản, plan, script, code, skill, ảnh evidence (nếu bạn không loại chúng).
- File media trên máy bạn: không bị mất nếu làm đúng thứ tự dưới đây (mục "Trước khi làm" và "Sau khi push").

## Quyết định cần chốt trước khi chạy

1. **Loại những đường dẫn nào khỏi lịch sử.** Đề xuất (khớp với `.gitignore` hiện tại):
   - `working-space/episodes/scenario/*/script/*/video-parts/*`
   - `working-space/episodes/scenario/*/script/*/voice.mp3`, `video.mp4`, `video-yt.mp4`, `side.mp4`
   - `working-space/publish/media/*`
   - `working-space/films/*`: thư mục đã xoá khỏi bản hiện tại (2026-12-18), nên loại luôn khỏi lịch sử để giải phóng khoảng 73 MB.
2. **Giữ lại**: ảnh evidence (59 MB, nhỏ, cần cho tập), và `working-space/publish/module` (intro, outtro, khoảng 29 MB) cho đến khi chúng được đưa lên R2 (thư mục `_shared/`). Xoá khỏi lịch sử sau, hoặc bỏ luôn nếu bạn muốn.
3. **Cách chọn file**: theo đường dẫn (an toàn, dễ kiểm tra, khuyến nghị) hay theo kích thước (`--strip-blobs-bigger-than 5M`: đơn giản nhưng có thể xoá cả file lớn bạn muốn giữ). Dùng cách theo đường dẫn.

## Trước khi làm

1. **Hoàn tất bước bỏ theo dõi media ở bản hiện tại.** Chạy `git rm --cached` cho các file media đang được theo dõi, hoàn thiện `.gitignore`, commit và push. Việc này cần làm trước vì: nếu sau này bạn cập nhật thư mục cũ bằng `git reset --hard` về lịch sử mới mà các file media vẫn còn được theo dõi ở commit cũ, git có thể xoá chúng khỏi máy bạn. Bỏ theo dõi trước thì file media chỉ còn là file không theo dõi và git không chạm vào.
2. **Xử lý thay đổi chưa commit.** Hiện có (ngày 2026-12-18): sửa file `working-space/channel_planning/phrase_01_planning.md`, sửa các file trong `working-space/publish/module/outtro/`, thư mục chưa theo dõi `working-space/publish/media/PS-02/` và `working-space/docs/auto_workflow_planning/`. Commit phần văn bản cần giữ. Các file media chưa theo dõi thì để nguyên, và chép sang chỗ khác (bước sao lưu).
3. **Sao lưu đầy đủ** (chỉ làm một lần, giữ đến khi chắc chắn ổn):
   ```bash
   cd ~/Documents/Work/github
   # Bản sao lưu toàn bộ lịch sử (kể cả media) từ remote
   git clone --mirror git@github.com:ncptuan/ai-historical-video.git ai-historical-video-backup.git
   # Sao chép toàn bộ thư mục làm việc hiện tại (có cả file media chưa theo dõi và file bị bỏ qua)
   cp -a ai-historical-video ai-historical-video-before-cleanup
   ```
4. **Tìm các chỗ ghi mã commit cũ** trong docs và log (tìm chuỗi hex 7 ký tự trong `*.md`), để biết cần sửa gì sau khi đổi lịch sử.
5. **Tắt bảo vệ nhánh `main` tạm thời** nếu đã bật (push ghi đè sẽ bị chặn). Bật lại sau khi xong. Vì vậy nên làm việc này **trước** khi bật branch protection ở giai đoạn 2 của kế hoạch.
6. **Cài công cụ**: `brew install git-filter-repo`.

## Bước 0 (nên làm đầu tiên, không rủi ro): đo kích thước thật

```bash
cd ~/Documents/Work/github/ai-historical-video
git gc
git count-objects -vH     # xem size-pack: đây là dung lượng thật khi clone
```
Nếu `size-pack` đã nhỏ hơn bạn nghĩ thì có thể hoãn việc dọn lịch sử. Nếu vẫn lớn (hơn 1 GB) thì làm tiếp.

## Các bước dọn

Làm trong **một bản clone mới tinh từ remote**, không làm trên thư mục đang làm việc. `git filter-repo` mặc định từ chối chạy trên bản không phải clone mới, đây là chốt an toàn.

```bash
cd ~/Documents/Work/github
git clone git@github.com:ncptuan/ai-historical-video.git ai-historical-video-clean
cd ai-historical-video-clean

# 1. Phân tích (chỉ đọc), xem file nào chiếm chỗ
git filter-repo --analyze
# kết quả ở .git/filter-repo/analysis/ (path-all-sizes.txt, blob-shas-and-paths.txt...)

# 2. Chạy loại bỏ theo danh sách đã chốt (ví dụ, sửa theo quyết định ở trên)
git filter-repo --invert-paths \
  --path-glob 'working-space/episodes/scenario/*/script/*/video-parts/*' \
  --path-glob 'working-space/episodes/scenario/*/script/*/voice.mp3' \
  --path-glob 'working-space/episodes/scenario/*/script/*/video.mp4' \
  --path-glob 'working-space/episodes/scenario/*/script/*/video-yt.mp4' \
  --path-glob 'working-space/episodes/scenario/*/script/*/side.mp4' \
  --path-glob 'working-space/publish/media/*'

# 3. Đóng gói lại và dọn
git reflog expire --expire=now --all
git gc --prune=now --aggressive
git count-objects -vH
```

Ghi chú: trong `--path-glob` của `git-filter-repo`, dấu `*` có thể khớp cả dấu `/`. Vẫn nên kiểm tra kết quả ở bước dưới, không nên chỉ tin vào mẫu.

## Kiểm tra trước khi push

Chưa push gì cho đến khi các mục sau đều đạt:

- [ ] `git count-objects -vH` (sau `gc`): `size-pack` giảm rõ rệt (kỳ vọng xuống mức hàng chục MB; chưa kiểm chứng).
- [ ] `git log --oneline | wc -l` vẫn là 68 commit (hoặc ít hơn chỉ khi có commit chỉ chứa media bị loại, và git đã bỏ commit rỗng).
- [ ] So sánh nội dung không phải media giữa bản trước và bản sau:
  ```bash
  cd ~/Documents/Work/github
  git clone ai-historical-video-backup.git ai-historical-video-before   # bản trước khi lọc
  diff -rq ai-historical-video-before ai-historical-video-clean \
    --exclude=.git --exclude='*.mp4' --exclude='*.mp3' --exclude='*.wav'
  ```
  Kết quả chỉ nên có chênh lệch ở các đường dẫn bạn đã chủ ý loại. File văn bản, script, plan, skill, evidence phải giống hệt.
- [ ] `git ls-files | grep -E '\.(mp4|mp3|wav)$'` chỉ còn những file bạn đã quyết định giữ (ví dụ `publish/module`).
- [ ] Các công cụ chạy được trên bản clean (thử một lệnh nhẹ, ví dụ kiểm tra đường dẫn skill còn đủ).

## Push và hoàn tất

```bash
cd ~/Documents/Work/github/ai-historical-video-clean
git remote add origin git@github.com:ncptuan/ai-historical-video.git   # filter-repo xoá remote nên phải thêm lại
git push --force --all origin
git push --force --tags origin
```

Sau đó:
1. Đổi tên thư mục cũ và đưa bản clean về **đúng đường dẫn cũ** (`~/Documents/Work/github/ai-historical-video`). Đường dẫn phải giữ nguyên, nếu không Claude Code sẽ không tìm thấy lịch sử phiên và bộ nhớ của dự án (chúng được lưu theo tên đường dẫn).
2. Chép lại các file media và file không theo dõi từ bản `ai-historical-video-before-cleanup` sang bản clean (ví dụ `rsync -a` cho thư mục `working-space/`, không chép `.git`). Kiểm tra các file bị `.gitignore` bỏ qua cần thiết (cấu hình giọng đọc, khoá...).
3. Bật lại branch protection cho `main` nếu đã tắt.
4. Dọn phía GitHub: các object cũ có thể vẫn truy cập được bằng mã commit cũ đến khi GitHub chạy thu gom rác. Với repo private, không có fork, không có PR thì rủi ro thấp. Muốn chắc thì liên hệ hỗ trợ GitHub yêu cầu thu gom rác (chưa kiểm tra quy trình hiện hành).
5. Cập nhật docs và log có ghi mã commit cũ.

## Hoàn tác (nếu hỏng)

Nếu sau khi push phát hiện thiếu file hoặc sai, khôi phục từ bản sao lưu:
```bash
cd ~/Documents/Work/github/ai-historical-video-backup.git
git push --force --mirror git@github.com:ncptuan/ai-historical-video.git
```
Giữ bản sao lưu và thư mục `ai-historical-video-before-cleanup` ít nhất vài tuần, đến khi workflow đã chạy ổn.

## Thứ tự trong kế hoạch tổng

Làm sau khi `git rm --cached` và `.gitignore` đã commit (giai đoạn 1), **trước** khi bật branch protection và trước lần chạy workflow đầu tiên. Không cần làm trước thử nghiệm căn từ và render trên Linux.
