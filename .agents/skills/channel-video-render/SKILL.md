---
name: channel-video-render
description: Renders an episode chapter into video parts and one final video from its plan and recorded voice. Use when the user sends a slate id such as 'PS-01' or a section folder and says 'render video', 'dựng video', 'dựng chương', 'render đoạn', 'ghép video', 'căn từ nét mực'. Not for planning shots (use channel-video-plan) and not for reviewing the plan (use channel-video-plan-review).
---

# Video render

Step 10 of the pipeline (`working-space/docs/channel-spec.md`). Input: a slate id (`PS-01`) or one chapter folder (`working-space/episodes/scenario/{ID}/script/section_NN/`). Default: every chapter with a `voice.mp3` and a `chapters.json`. Answer the owner in Vietnamese.

The outcome is `video-parts/seg_01…N.mp4` (one per segment of `chapters.json`, each with sound, for review and for fixing one segment alone) and `video.mp4` (all segments joined, 9:16, 1080×1920, 30 fps, −14 LUFS, as long as `voice.mp3` plus a 0.8 s silent hold at the end, `TAIL` in `build_part.py`). The owner opens these without this conversation, so the closing report says what is still estimated, what is hard to read and what is missing (see Report).

Stop and name the file when `voice.mp3`, `voice-parts/` (with `s_*.mp3`, or with `part_01.mp3`, see below), `chapters.json`, `script.vi.txt` or the folder `working-space/episodes/evidences/{ID}/` is missing.

## Two kinds of voice, one layout

`working-space/tools/voice/render_voice.py` makes the chapter voice in one of two ways. Both leave the same `voice-parts/s_NNN.mp3` + `voice.mp3`, so every step below is the same; only the timing source differs.

| Voice | How it was made | Timing source | Tell-tale |
|---|---|---|---|
| Per sentence (Edge, Azure, `--mode sentence`) | one request per sentence, joined with `gap.mp3` | length of each `s_*.mp3` + `gap.mp3` | no `voice-parts/timing.json` |
| One take (ElevenLabs default, `--mode longtake`) | whole chapter in one request → `voice-parts/part_01.mp3`; `tools/align/align_longtake.py` cuts it | `voice-parts/timing.json` (written by `align_longtake.py`; `retime.py` reads it) | `timing.json` exists |

A one take sounds like one reading; per-sentence ElevenLabs audio sounds stitched (each sentence picks its own pitch and mood, and v3 does not take request stitching). Use the one take for ElevenLabs.

If `voice-parts/` holds `part_01.mp3` but no `timing.json` (or `voice.mp3` is older than `part_01.mp3`), run `~/.venvs/align/bin/python working-space/tools/align/align_longtake.py {section}` first. It writes `voice.mp3` (the take with the speech filter, pauses kept), `s_NNN.mp3` slices that tile the take with no gap, `timing.json` and `words.json`, and moves any older `s_*` and `voice.mp3` to `voice-parts/_stitched/`. It prints how many script words whisper matched; fewer than ~95% means the script and the audio differ: stop and say so.

## Tools

`working-space/tools/align/` (word timing with mlx-whisper) and `working-space/tools/render/` (page, builder, mixer) do the work; this skill drives them. They need `~/.venvs/align` (`python3 -m venv ~/.venvs/align && ~/.venvs/align/bin/pip install mlx-whisper`), `~/lemo-opuscar` at the commit pinned in the spec (node, `.venv`, `mux.sh`) and ffmpeg 7+. When one is missing, say which and how to install it; the first mlx-whisper run downloads the model, so tell the owner.

## Order of work

1. **Bring the plan in line with the audio.** The script and the voice change after the plan is written, so the plan's text and times are suspect until checked.
   - Run `uv run {skill-root}/scripts/retime.py {section}`: it takes every sentence's time from `voice-parts/timing.json` when it exists (one take), otherwise from the real length of `voice-parts/s_*.mp3` plus `gap.mp3`, moves ink, sound and desk events with it, and resets ink times to estimates. A gap of more than 0.1 s between the sum and `voice.mp3` means `voice.mp3` was not built from the current parts: stop and tell the owner.
   - Per-sentence voice only: run `~/.venvs/align/bin/python working-space/tools/align/transcribe_words.py {section}` (a one take already has `words.json` from `align_longtake.py`; skip it), then `python3 working-space/tools/align/apply_alignment.py {section}`. The second copies every sentence's `vi` from `script.vi.txt`, because the audio was made from it, and sets each ink mark to its keyword's time (0.3 s ahead). Read its report: a keyword it cannot find in the sentence means the script changed that sentence; pick a new keyword from the new wording and say so. Marks the transcript heard differently (numbers, names) are `aligned-approx`.
   - Mirror the changed times and text into `plan.md` (time column, sentence text, ink times, flags) so the table the owner reads matches the JSON. List the sentences whose wording changed.
2. **Draw ink on the empty paper (R6.1).** Wherever the plan has `ink` groups, or a sentence tells over blank paper for more than ~5 s, write `section_NN/doodles.py` with `working-space/tools/render/ink.py` (header docstring shows the API; `working-space/episodes/scenario/PS-01/script/section_01/doodles.py` is a worked example). Times come from `words.json` (offset in seconds from the sentence start). Run it after the retime/alignment scripts (they do not know `ink`), look at stills, then render. Black = narration, red = opinion, viewer question or reminder; keywords not sentences; any chart without sourced numbers says `hình phác`; a drawn object is a placeholder, so report the missing real picture. Illustration photos: `lands[].w`, `dx`, `same_row` keep them small and side by side. New ink does not touch segments the owner did not ask to change unless the sentence has no ink at all: say which segments changed.
3. **Give every mark a place on its picture.** Each `marks[]` entry needs `box` (list of `[x0,y0,x1,y1]` fractions of the image; two boxes when the target runs over two lines). Marks without one are not drawn. Open the images and follow `references/boxes.md`. Only pictures already in `evidences/{ID}` and `chapters.json` are used; a picture the owner asks for that is not there is an evidence task (rules R2, R4: a source and a licence first), so report it instead of fetching one.
4. **Try one segment before all.** `python3 working-space/tools/render/build_part.py {section} {k} --stills t1,t2,…` writes still frames (times are seconds from the segment start) to `video-parts/seg_NN/stills/`. Put six to eight in one contact sheet and look at them: ink on the right words, the picture the sentence names on the desk, readable text, a source line under every picture, and no text written over a picture (R6.1.8–9).
5. **Render.** `build_part.py {section} {k}` for one segment, or `--all` for every segment then the join. A fix to one segment re-renders only that segment, then `--concat`.
   - **Mức SFX giấy/bút:** hằng `SFX_LEVEL` trong `working-space/tools/render/mix_part.py` (hiện 0.385, chủ kênh chốt 2026-12-18: sột soạt còn ~70% của mức 0.55 trước đó, tức ~38% mức gốc; 2026-12-15 từng chốt 0.55 vì mức gốc át giọng). Đừng tăng lại, và đã chốt thì lần gen sau không cần nhắc; `mix_module.py` dùng cùng hằng này. Muốn chỉnh mức mà không dựng lại hình: sửa hằng đó, chạy `build_part.py {section} {k} --audio-only` cho từng đoạn, rồi `--concat`.
   - **Chương không được kết thúc khi nét mực còn đang vẽ (chủ kênh chốt 2026-12-16).** Câu cuối của chương thường có nét mực kết thúc sau khi giọng hết (PS-01 chương 01: gạch sóng đỏ cuối bị cắt giữa chừng, người xem thấy câu chưa kết thúc). `build_part.py` cộng `TAIL` = 0,8 s giữ khung hình sau giọng cuối, chỉ có tiếng nền; đừng bỏ. Nếu nét mực của câu cuối (`doodles.py`, `marks`) kết thúc sau `voice.mp3` + `TAIL`, rút nét lại hoặc tăng `TAIL`, rồi render lại đoạn cuối.
6. **Check the joined video** before reporting: its length equals `voice.mp3` + `TAIL` (0.8 s) within 0.05 s; loudness reads −14 LUFS; SFX giấy/bút nhỏ hơn giọng rõ rệt (nghe thử một đoạn có nhiều nét mực, không để sột soạt át lời); frames sampled across the whole chapter, the end included, show pictures where the plan has them. **Open the last frame of the last segment (`ffmpeg -ss <DUR-0.1> -i seg_NN.mp4 -frames:v 1`): every stroke (underline, circle, text) must be fully drawn; a stroke cut mid-way is a defect to fix, not to report.** An empty desk where the plan puts pictures is a defect to find and fix, not to report.

7. **Cập nhật trạng thái tập (chủ kênh chốt 2026-12-16).** Chỉ khi bước 6 đạt và `video.mp4` đã ghép xong (kể cả khi chỉ render một chương). Lấy `{ID}` từ slate id hoặc từ đường dẫn `episodes/scenario/{ID}/…`. Trong `working-space/channel_planning/phrase_01_planning.md`, tìm dòng bảng bắt đầu bằng `| {ID} |` và đổi đúng ô trạng thái (cột áp chót) thành `🎬 đang dựng`; giữ nguyên mọi cột khác. Ô đã là `🎬 đang dựng` hoặc `✅ xong` thì không ghi đè (không hạ cấp). Không có dòng của `{ID}` thì không tự thêm, chỉ báo trong Report. Dùng Edit sửa ô, không đụng phần còn lại của file (file này có thể đang có thay đổi chưa commit của chủ kênh).

## What the page does, and what it does not

`page.html` blurs a picture only when the sentence has a `focus`, the picture is not in it, carries no `marks` in that sentence, and is not an illustration (`lands[].w`). Before rendering, check every sentence whose marks sit on two pictures lists both in `focus`; check illustration photos have `lands[].w` (≈ 380) and a camera `out`; look at stills for anything blurred that ink is touching, a picture bigger than the frame, and `in`/`out` flicker between neighbouring sentences. These were the owner's chapter-5 defects (2026-12-16).

The page draws the desk, ink, camera, hand-written source lines (`refs`) and labels (`label`, only on the pictures in `label_for`; without it, all pictures of that sentence). `gloss` (Vietnamese meaning of the circled foreign text) is not drawn: whether to show it is the owner's decision.

Every sentence's camera comes from the plan (`in`, `hold`, `out`); the page also moves when a mark or a new picture would fall outside the frame. A plan that needs different framing is changed in `chapters.json` and re-rendered, not patched in the page.

## Traps seen in practice

Each of these cost a render in PS-02 chapter 01 (2026-12-17). Check them before the first still.

- **A picture that lands twice** (the same `e30` on the desk at sentence 2 and again at 29) needs a second id, `e30@2`, in that sentence's `evidence`, `desk`, `lands`, `clear`, `focus`, `marks` and `to`. With one id, the later landing overwrites the earlier position and the first picture never appears.
- **`camera: out` on a long desk** zooms out to the whole column of pictures and ink; text becomes unreadable on a phone. After ~6 pictures use `ink` with `frame: ["<picture>", "<ink group>"]` (set in `doodles.py` with `ink.cam`) instead.
- **`camera: in` on a sentence that also writes ink** keeps the frame on the mark and the ink falls outside it. Give such a sentence `camera: ink` and `frame` = the picture plus the ink group.
- **A tall picture between a picture with marks and the ink under it** (a poster 1000 px high) pushes them apart so no frame holds both. Clear it from the desk as soon as the story is done with it, and say so in the report.
- **Ink starts under whatever is on the desk when its group begins.** To write under a picture that lands in sentence N, start the group in sentence N (pictures of a sentence land before its ink). Clear a group at the next group's first sentence, with an offset (`clear_at(line, 0.8)`) when its last words are still being written.
- **Missing source under a picture** (owner's rule R6.1.8, 2026-12-17): every landing picture needs a `refs` entry (`"e04": "ref: Tác giả, năm, giấy phép"`, from the `ref` column of `evidence.md`; second id such as `e30@2` needs its own). Illustration photos (`lands[].w`≈380) use the short form so neighbouring source lines do not touch. Before rendering, list every `lands` id without a `refs` entry and fix it.
- **Viewer-facing text over a picture** (R6.1.9): no handwriting, label or badge may sit on an evidence picture. Two illustrations on one row need `dx` (≈ ±215), otherwise both go to the centre and overlap. The `ý kiến của mình` badge is placed by `page.html` away from pictures; still look at its stills. In every contact sheet check: source line under each picture, nothing written over a picture, no picture over another.
- **Glyphs**: the handwriting font has no `✗ → ↔`. Draw them (`cross`, `arrow` shapes) or write words.
- **Circles on pictures** grow ~12% + 16 px past the `box`; read the text off a still, not off the original, and keep the box to the target words only.
- **`build_part.py` passes the plan to the page** field by field. A field it does not pass (it used to drop `frame`) has no effect, however `chapters.json` is set. When a camera setting seems ignored, look there first.
- **Sound in the IDE preview**: the IDE's built-in video tab can play the picture without the AAC sound. Check with `ffprobe` that the file has an audio stream, and listen in QuickTime or VLC before reporting a missing sound.

## Report

End with a short message in Vietnamese: where `video.mp4` and the parts are, its length, then four lists. Ink still estimated by eye (`box`), pictures whose text is small on a phone, what is missing (`gloss`, pictures the plan flagged as absent), and the sentences whose wording changed since the plan. Then one line on the status: `{ID}` moved to `🎬 đang dựng`, kept as it was (already `🎬`/`✅`), or its row was not found. Leave git alone unless asked; `video-parts/` and `video.mp4` are large, so ask before committing them.
