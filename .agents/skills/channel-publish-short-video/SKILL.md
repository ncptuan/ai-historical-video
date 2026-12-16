---
name: channel-publish-short-video
description: "Joins intro, chapter video and outtro into each short (TikTok, Reels, Shorts) of an episode. Use when the user sends a slate id such as 'PS-01' and says 'ghép video short', 'ghép intro outtro', 'xuất short', 'dựng bản đăng'. Not for the long YouTube video, not for rendering chapter videos (use channel-video-render) and not for titles or thumbnails (use channel-publish-pack)."
---

# Publish short video

Input: a slate id (`PS-01`). Answer the owner in Vietnamese. The owner runs this only when the episode is final, so it does not warn about chapters still being edited. Outcome: `working-space/publish/media/{ID}/short/chuong_NN/video.mp4` for every chapter, each one intro, chapter video, outtro (9:16, 1080×1920, 30 fps). Nothing else is exported: no per-chapter intro files.

`script/section_NN/` maps to `short/chuong_NN/`. Stop and name the file when a chapter lacks `video.mp4` or the channel file is missing. Needs `~/lemo-opuscar` (node, `.venv`) and ffmpeg, like `working-space/tools/render/module/build_module.py`.

## Steps

1. **Channel name.** `working-space/publish/module/channel_infomation.json` holds `name` (now `Dart Media`). `build_module.py` appends " Watch" itself, so `name` never contains "Watch" (else the screen reads "Watch Watch").
2. **Taglines.** The intro shows a two-line tagline under the channel name, one per chapter. If `working-space/publish/media/{ID}/taglines.json` exists, keep it. If not, write it from what the chapter already has: `short/chuong_NN/title.txt` and the text on that chapter's thumbnail in `publish/media/{ID}/thumbnails.json`. Format `{"chuong_01": "Dòng 1|Dòng 2"}`, `|` breaks the line.
   - Line 1: the hook (the title's question or claim); line 2: the key detail or number. Say no more than the title and thumbnail do (the honesty rules of `working-space/rules/channel-rules.md` apply: keep "theo X" or the question form for disputed claims).
   - Each line at most about 28 characters so it fits the screen (the page wraps nothing). Short, not a sentence.
3. **Join.** Run `uv run .agents/skills/channel-publish-short-video/scripts/join_short.py {ID}`. It renders the outtro once and an intro per chapter, joins with ffmpeg, checks length (intro + chapter + outtro) and size, and restores `publish/module/intro/intro.mp4` afterwards. `outtro.mp4` is re-rendered with the same name, which is harmless. It takes about a minute per chapter.
4. **Look.** Open one frame of the intro of a chapter (`ffmpeg -ss 3.9 -i video.mp4 -frames:v 1`): tagline fits, no clipping. Fix `taglines.json` and rerun when it does not.

## Report

Table of chapter, duration, tagline; the path; anything that failed or was estimated. List the taglines you wrote so the owner can change them.
