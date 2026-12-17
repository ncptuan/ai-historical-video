---
name: channel-publish-long-video
description: "Builds an episode's 16:9 YouTube long video from its chapter videos, intro and outtro. Use when the user sends a slate id such as 'PS-01' and says 'xuất video dài', 'ghép video long', 'dựng bản YouTube'. Not for shorts (use channel-publish-short-video)."
---

# Publish long video

Input: a slate id (`PS-01`) or `working-space/episodes/scenario/PS-01`. Answer the owner in Vietnamese. Outcome: `working-space/publish/media/{ID}/long/video.mp4`, 1920×1080, 30 fps, yuv420p: intro, every chapter in order, outtro, ready to upload to YouTube. The owner runs this when the episode is final, so it does not warn about chapters still being edited.

The chapter videos stay vertical (9:16). The script sets each one as a paper card in the middle of the landscape frame (grid fading into plain paper, a pale glow either side) and fills the two margins with hand-drawn pictures that draw themselves in the first ~15 s of the chapter. The geometry lives in one place, `working-space/tools/render/pillarbox.sh`; change it there, never in a one-off command.

## Before running: the margin pictures

`working-space/episodes/scenario/{ID}/side_scenes.py` holds the pictures, three per chapter, as `SCENES = {'01': ch1, ...}` built with `working-space/tools/render/module/side_lib.py`. PS-01's file is the worked example. The script stops when the file or a chapter is missing, because the owner wants pictures rather than empty margins. When it is missing, write it from each chapter's `script.vi.txt`:

- Draw only what the chapter says, with only numbers and names the chapter says, so the honesty rules in `working-space/rules/channel-rules.md` hold (a disputed claim keeps its "theo X" or question form). Black ink is fact, red is emphasis. Labels stay short.
- Coordinates are in the 1920×1080 frame: left margin x 60–600, right margin x 1320–1860. `side_lib` shrinks everything to 66% around each margin's centre.
- Look before the full run: `uv run working-space/tools/render/module/build_side.py {ID} NN --stills 30` writes a frame; nothing may overlap or touch the middle strip (x 656–1264).

List the pictures you wrote in the report so the owner can change them. `--plain-sides` builds with empty margins, only when the owner asks for it.

## Run

```bash
uv run "{skill-root}/scripts/build_long.py" {ID}
```

It takes about 5 minutes: it renders a fresh intro and outtro (channel name from `publish/module/channel_infomation.json`, tagline from `long/title.txt`), the margin clips, the cards, joins them and checks the result. Taking the intro and outtro from `publish/module/*.mp4` would show an old tagline or none, so the script never does, and it puts those shared files back as they were when it finishes.

## Read the result

The script prints JSON: `output`, `duration`, `channel_name`, `tagline`, `chapters` (start time and length of each), `description_warnings`, `check_sheet`.

- **Look at `check_sheet`** (one image: intro, a frame from each chapter, outtro) before reporting. The intro shows `{name} Watch` and the tagline, none of it clipped; the cards are centred; margin pictures sit clear of the card. A clipped tagline is fixed with `long/tagline.txt` (`Dòng 1|Dòng 2`, each line ≤ 28 characters), then run again.
- **`description_warnings`** means the chapter times in `long/description.txt` no longer match the video. Report the lines; the owner or `channel-publish-pack` rewrites the description.
- Report the path, duration, the tagline used and the chapter table.

## When it fails

A non-zero exit prints one line on stderr. Report that line and fix what it names, then run again: a missing `section_NN/video.mp4` (render it with `channel-video-render`), a missing `title.txt` or channel file, a title too long for the tagline, `side_scenes.py` missing a chapter. Needs `~/lemo-opuscar` (node) and ffmpeg, like `channel-publish-short-video`.

## After it succeeds

Only when the script exited 0 and you have looked at `check_sheet`: in `working-space/channel_planning/phrase_01_planning.md`, find the table row whose ID column is exactly this slate id and set its **Status** cell to `✅ xong`. Touch only that cell: leave Link and every other row as they are. When no row has the id, say so in the report and add nothing. When the script failed, change nothing. Add "đã đổi {ID} sang ✅ xong" to the report.
