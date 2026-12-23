---
name: channel-slate-evidence
description: Collects photos and document crops for one episode from its research file. Use when the user says 'thu evidence', 'thu thập ảnh', or 'làm nguyên liệu ảnh' and points at a research file such as 'deep-research/PS-01.md'.
---

# Episode evidence

The research file is the assignment. The outcome is `working-space/episodes/evidences/{ID}/`: the images, and `evidence.md` beside them. `{ID}` is the code in the research file's name.

The owner and the later script pick shots from that table without this conversation. A row they cannot tie to a claim, or a photograph whose year could be read as the year of the event, is not usable.

## What the rules already say

Read `working-space/rules/channel-rules.md` (R4, R9) and the evidence section of `working-space/docs/channel-spec.md` before saving anything. They own which pictures may be kept, the two purposes, and the three risk levels. Write the table in the language of the research file.

The spec names another episode folder. This skill writes `working-space/episodes/evidences/{ID}/`.

## The table

One row per saved image. The columns are the spec's, plus `claim` and `ghi chú`:

`id`, `file`, `loại`, `mục đích`, `câu cần pick`, `ref`, `rủi ro`, `đọc được ở 9:16`, `claim`, `ghi chú`

`mục đích` is `ảnh` or `chữ`. A `chữ` row is a sentence someone will circle, so `câu cần pick` is that sentence and the glyphs in the file are large enough to read. Blurred writing is not a `chữ` row. An `ảnh` row is the picture; writing on it that cannot be read is not quoted.

`claim` names ids in the research file. When the picture proves none of them, leave `claim` empty and say in `ghi chú` what it does not prove. `ghi chú` records the year the photograph was taken whenever that year is not the year of the event. Without that year, a later script uses the picture as the event.

`ref` is the page the file came from and the licence that page states. A licence the page does not state is not written. `rủi ro` is `thấp`, `trung bình`, or `cao`. `đọc được ở 9:16` is `có` only after this run opened the saved image and read the pick; otherwise `chưa kiểm`. An `ảnh` row may say `không cần`.

A caption added by the person who uploaded the file is not a claim. A year or a model name counts when it is visible in the image, or in a document opened this run.

A frame that would make a later scene look like the event, or that hides the thing the row is for, is not saved. Name it, and why, under what was left out.

Prefer a page that states a free licence, and an official text. A copyrighted book is not stored in the folder. A short crop of the sentence the episode needs may be, at `trung bình`.

When a host starts refusing downloads, keep what is already saved and record what is still missing. Starting the search over drops the files the run already has.

When the folder already has images, add what this run found. Keep a row that still holds. Each id has its own folder.

Sources named in the research that did not open, and people or places in the claims that have no usable picture, are listed before the run ends. A missing list reads as if nothing was missing.

## Coverage

Go claim by claim through the research file before you stop. For each claim, one of two things must be true when the run ends: it has a row, or the list of what is missing says which source was tried and why it failed.

- A claim whose source is an official text (decision, ruling, filing, press page) gets a `chữ` row cropped from that text. Do not stop at one crop per document; a table, a figure or a dated sentence that a claim rests on is its own row.
- A claim whose source is a web page that opened gets a `chữ` row too: `uv run "<repo>/working-space/tools/evidence/web_shot.py" <url> <out.png> --find "<4–12 words copied exactly>"`. It crops that sentence with its paragraph. Open the PNG afterwards and read it. Exit 3 means the sentence is not on the page as written: copy a shorter piece. Exit 1 means the page did not open: say so in the missing list.
- A person, a place or an object the claims name gets a free-licence photo search (Wikimedia Commons first), unless the research says no such picture can exist.
- A source that timed out is tried again once, and by another route (an archive copy, the publisher's index page) before it goes in the missing list.
- A picture that would only decorate (no claim, no object the script names) is not worth a row. Few rows is fine when the missing list is honest and complete; few rows because the run gave up early is not.

## Watch photos (owner's rule, 2026-12-21; rules R12.7)

The channel needs attractive watch pictures, not only documents: they hold the viewer's eye, open chapters and break up pages of text. Collect them on purpose, in this run, not only when a claim names an object.

- **Target: at least 8–10 good, usable watch pictures per episode** (`ảnh` rows, beyond the document crops). Good means sharp, well lit, the dial or movement readable, no heavy watermark, at least ~1200 px on the long side. Aim for variety: the brand and models in the story, rivals and watches of the same period, close-ups of a dial or movement, a museum piece, an old workshop or factory photo. Several of them must work as an opening picture (strong, simple, nice to look at).
- **Where first:** Wikimedia Commons (search the brand, model, movement calibre, museum, with at least two keywords, and the category pages), then other sources whose page states a free licence (for example open-access museum collections such as Smithsonian Open Access, The Met, Rijksmuseum), then press photos. Brand press photos and advertising are `cao` risk (R9.2): use only when the page states a licence that allows it.
- **Each picture gets a full row:** `loại` (`ảnh hiện vật` or `ảnh sản phẩm`), `mục đích` `ảnh`, `ref` (author, year, licence exactly as the page states; a licence the page does not state is not written, and no source is invented), `rủi ro`, `claim` empty (a watch photo creates no claim), and in `ghi chú` the year it was taken and what it does not prove. Add the column `đúng vật?` (spec): `minh hoạ` by default; `cùng mẫu` only when the page names the same model or reference as the story; `đúng vật` only when the page says it is the very watch of the event. Open every saved image before you write `đọc được ở 9:16`.
- **Not enough pictures:** do not stop at the first few. Try other keywords and languages, other collections and the brand's museum or archive pages. If the target is still not met, say so in `gaps.md` with each route tried and the reason it failed (same format as the gap policy), and list it in the closing report.

## Before you finish

Run `uv run "<directory of this file>/scripts/check_evidence.py" <evidence.md>`. It checks the columns, the purpose, the risk, the pick sentence on a `chữ` row, and that each file sits beside the markdown. The run is finished when the script exits 0. Then tell the owner the path, which claims have no picture, and which sources did not open.

Images are not tracked by git (the repo is public). After a local run, upload them with `sh working-space/tools/ci/assets.sh push {ID}`; on a fresh clone, fetch them with `assets.sh pull {ID}`. In the automated workflow the stage scripts do both.
