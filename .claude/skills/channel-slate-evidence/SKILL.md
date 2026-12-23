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

## Before you finish

Run `uv run "<directory of this file>/scripts/check_evidence.py" <evidence.md>`. It checks the columns, the purpose, the risk, the pick sentence on a `chữ` row, and that each file sits beside the markdown. The run is finished when the script exits 0. Then tell the owner the path, which claims have no picture, and which sources did not open.

Images are not tracked by git (the repo is public). After a local run, upload them with `sh working-space/tools/ci/assets.sh push {ID}`; on a fresh clone, fetch them with `assets.sh pull {ID}`. In the automated workflow the stage scripts do both.
