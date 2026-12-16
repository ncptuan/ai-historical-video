---
name: channel-publish-pack
description: "Builds an episode's publish pack: titles, description, thumbnails. Use when the user sends a slate id such as 'PS-01' and says 'chuẩn bị đăng', 'làm thumbnail', 'viết title và mô tả', 'gói đăng', 'publish pack'. Not for rendering video (use channel-video-render)."
---

# Publish pack

Input: a slate id (`PS-01`). Answer the owner in Vietnamese. The outcome is `working-space/publish/media/{ID}/`, which the owner opens and posts from without this conversation. When another episode's pack already sits in `working-space/publish/media/`, it is the reference: match its shape and quality. Scripts are called as `uv run .agents/skills/channel-publish-pack/scripts/<name>.py {ID}`; `build_thumbnail.py` needs `~/lemo-opuscar` (node) and ffmpeg.

```
long/                 title.txt, description.txt, thumbnail.jpg      YouTube, the whole episode
short/chuong_NN/      title.txt, caption.txt, thumbnail.jpg          TikTok, Reels, one per chapter
thumbnails.json       the thumbnail layout (input of build_thumbnail.py)
README.md             what is still open before posting
```

Chapters are the `script/section_NN/` folders under `working-space/episodes/scenario/{ID}/`; the count is whatever the episode has. Stop and name the file when a chapter has no `video.mp4`, or `working-space/episodes/evidences/{ID}/` is missing: the marks and the pictures come from them.

## What to read

Each chapter's `script.vi.txt` (what the video says, and the only thing titles and thumbnails may claim), `outline.md` (chapter names, the through-line), `working-space/channel_planning/deep-research/{ID}.md` (sources with URLs, and the labels `theo hãng`, `tranh cãi`, `chưa kiểm chứng`), `working-space/episodes/evidences/{ID}/evidence.md` (author, licence and risk of each picture). The pictures the video shows are the ids in the `evidence` fields of each chapter's `chapters.json` (`e35@2` is `e35`; keys that match no `eNN` file are drawings, not pictures).

## Rules that carry consequences

- Titles, captions and thumbnail text say no more than the script does (R2 in `working-space/rules/channel-rules.md`). A number that holds only under a condition carries the condition on the picture itself, in small ink ("hàng đồng hồ nhựa, TB 1985–90, ước tính của Donzé"). A disputed claim keeps its "theo X" or phrases itself as a question. Hook with the real tension of the chapter, never a claim the script walks back.
- Title: 30–50 characters (`len()`), says what the video is about. The long title covers the whole episode and its through-line; each chapter title covers that chapter alone. A short has no description: TikTok takes the title as the caption, so `caption.txt` is the title plus six hashtags, nothing else.
- Description, 3000–4000 characters counted as Python `len()` over the whole file, hashtags included (YouTube allows 5000, the owner asked for this range). The required parts add up past 4000 unless each stays short, so keep the summaries to two or three sentences and the credits to one paragraph. Parts: a hook paragraph; chapter marks, one per line as `M:SS Chương N. Tên` and no other line starting with a time; a summary per chapter; a "⚠️ giới hạn của video này" block listing only what the scripts actually say that rests on one source, is missing or is disputed (not every uncertain claim in the research); questions for the viewer taken from the script's own questions; sources with URLs; picture credits; hashtags. It keeps the script's attributions ("theo SRF", "theo mình") and adds no fact the script did not say. No buying or investing advice (R1.4).
- Chapter marks come from `scripts/chapter_marks.py {ID}`, measured on the real `video.mp4` files plus the intro; paste its `mark` values. Chapter 1 is `0:00` because YouTube starts chapters there; the later marks include the intro's length, which is why chapter 2 does not equal chapter 1's duration. The outro is not counted. Marks go stale when a video changes, so the README says to rerun it after the final join.
- Thumbnail pictures come only from `evidences/{ID}/`, low risk first. Use only pictures whose risk is `thấp` in `evidence.md`. Credit every CC BY / CC BY-SA picture of the video and the thumbnails by author in the description; when `evidence.md` gives no author, say so in the README. A picture labelled `minh hoạ` stays an illustration: no caption claims it is the thing itself, and the thumbnail's small line says so when the picture could be mistaken for the event or the model in question.
- Without a channel name there is no name or logo on any thumbnail; the README lists it as open.

## Thumbnails

Write `thumbnails.json` (schema in `build_thumbnail.py --help`), then run `build_thumbnail.py {ID}`, and look at every output before reporting. Same paper, ink and handwriting font as the videos.

- Long: 1280×720, a taped photo on the left, the question or claim large on the right, one red number or phrase ringed or underlined, a small attribution line. Text does not wrap: a handwriting character is about 0.5 × its font size wide, so split long lines into separate `text` layers and check the width.
- Short: 1080×1920, "Chương N/M" in small red top-left, the title in large ink with one red word, a taped photo, one red line below it, plus a small ink line for any condition or attribution the rules above require. One red word is the aim; a whole phrase is fine when the title does not split. Keep everything that matters between y 180 and 1500, away from the right edge, because the app interface covers the rest.
- Fix by looking: text running under a photo, a ring touching another text, a line too wide for the page. A thumbnail that still collides is not done.

## Check, then report

Run `check_pack.py {ID}`; it exits 1 and lists the problems when a length, size, file or mark is off. Fix them and rerun until it exits 0. Close with the list of titles, what is still open (marks stale after video changes, channel name, anything in the pack that rests on a single source), and the path.
