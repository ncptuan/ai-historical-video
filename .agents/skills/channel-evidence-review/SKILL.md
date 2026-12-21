---
name: channel-evidence-review
description: Reviews an episode's evidence folder against its reviewed research, then fills gaps. Use when the user sends a research file with its evidence folder and says 'review evidence', 'kiểm ảnh evidence PS-01', 'ảnh đã đủ chưa', or 'thiếu ảnh nào'. Not for the first collection of images (use channel-slate-evidence) and not for research files (use channel-slate-review).
---

# Evidence review

The user sends a research file (`working-space/channel_planning/deep-research/{ID}.md`) and its evidence folder (`working-space/episodes/evidences/{ID}/`). The research is already reviewed and is the fixed side of this comparison: do not rerun a research review. The outcome is an evidence folder and `evidence.md` that the owner and the later script can pick shots from without this conversation, plus a short report of what changed and what is still missing.

Read `working-space/rules/channel-rules.md` (R4, R6, R9) and the evidence section of `working-space/docs/channel-spec.md` first. They own the two purposes, the three risk levels and the visual language; the table format already in `evidence.md` stays as it is.

## Review what is there

Open each saved image and read `evidence.md` row by row. A row holds only when all of these are true:

- Its `claim` ids exist in the research file and say what the picture shows. Claims are renumbered and split during research review, so ids written earlier can point at the wrong claim. A picture of something a claim now covers gets that id; a picture that proves nothing leaves `claim` empty and says what it does not prove in `ghi chú`.
- The file name describes the file. A name that says one table while the image shows another misleads the later script.
- A `chữ` row's pick sentence is the exact line in the source, and the glyphs are large enough to read. Reopen the source (fetch with `scripts/fetch_source.py <url> <out-dir>` into a new folder under the scratchpad, never into the project) and compare the quotation. A source that will not open keeps its row, with the reason in `ghi chú` and `đọc được ở 9:16` as `chưa kiểm`.
- `ghi chú` gives the year the photograph was taken whenever that year is not the year of the event, and says when a year or model name comes only from the uploader's caption.
- `ref` names the page the file came from with the licence that page states, and `rủi ro` is one of the three levels (R9). A licence the page does not state is not written.

Fix rows in place. A picture that fails the bar for good (unreadable, hides the thing it is for, could pass for the event) stays in the folder and is named under what was left out, with its reason; deleting it is the owner's call.

## Find what is missing

List, from the research file, the claims, people and places that have no picture, and which of them a picture could actually prove. A claim that is a number or a sentence is better carried by a document crop than by a photograph, so say so rather than hunting for a photo. Report separately the evidence rows that tie to no claim.

Also count the good watch pictures (owner's rule 2026-12-21, R12.7): the episode needs at least 8–10 sharp, attractive, correctly licensed `ảnh` rows of watches (dial or movement close-ups, product or museum pieces, period photos), varied, and good enough to open a chapter. Fewer is a gap: fill it by the "Watch photos" section of `channel-slate-evidence`, or name each route tried in the missing list.

## Fill the gaps

Collect what is missing yourself, following R4 and R9; do not call another skill for it.

- Prefer a page that states a free licence, and official text. A copyrighted book is not stored; a short crop of the one sentence the episode needs may be, at `trung bình`.
- Wikimedia Commons answers 429 when asked quickly. Send requests with a plain research User-Agent, pause a few seconds between them, and retry. Read licence, date and size from the file's `imageinfo` metadata (`extmetadata`), not from its title.
- Skip an image too small for a 1080×1920 frame, and skip a frame that would make a later scene look like the event. Name both under what was left out.
- Open each saved image before its row is written; `đọc được ở 9:16` is `có` only after this run read the pick, otherwise `chưa kiểm`.
- When a host starts refusing downloads, keep what is saved and record what is still missing; starting the search over drops the files the run already has.

New rows take the next free id. Each image is one row with one purpose.

## Does the episode use all of it?

If the owner asks, answer from R6: the folder is a pool, not a sequence. A chapter runs 3–5 minutes (built from 30–60 second segments), each big idea gets one pick, and only the picture being picked is sharp while the rest of the table stays dim. Which pictures a script uses is chosen per script and per feeling (sparse at the start, dense in the crisis, tidy at recovery).

## Before you finish

Run `uv run "<directory of this file>/scripts/check_evidence.py" <evidence.md>`; exit 0 is required. Then tell the owner, briefly: what changed in the table, which claims still have no picture and why, which sources would not open, and the choices that are theirs (a picture of higher licence risk, a claim carried by a photograph or a crop), never a fact a document can settle.
