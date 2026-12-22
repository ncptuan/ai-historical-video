---
name: channel-video-plan
description: Turns an episode's approved script, trace, evidence and recorded voice into a shot plan (chapters.json plus a table the owner can read) that says, sentence by sentence, which picture is on the desk, what the ink picks, and when. Use when the user sends a slate id such as 'PS-01' (optionally one chapter) and says 'lập kế hoạch dựng', 'chia cảnh', 'làm chapters.json', 'kế hoạch nét mực', 'storyboard'. Renders nothing. Not for writing or fixing the script (use channel-script-write and channel-script-apply-review) and not for rendering the video.
---

# Video plan

Step 8 of the pipeline (`working-space/docs/channel-spec.md`, section 4). It reads the script and the pictures and decides what the viewer **sees** while each sentence is **heard**. It renders nothing and changes no script text. The owner reads and approves the plan before any render step.

Input: a slate id (`PS-01`), optionally one chapter (`section_01`). Default: every chapter that has a `voice.mp3`; for chapters without audio, write the plan without timing and say so. Plan text in Vietnamese; JSON keys in English. Answer the owner in Vietnamese.

## Read first

1. `working-space/rules/channel-rules.md`: R2 (no invention), R4 (evidence labels), R5, **R6** (three layers, ink, camera, desk density, sound), R8 (voice), R9 (source line), R10 (technical), R11.1 (the planner is not the reviewer of the same chapter), R12.7 (watch photos).
2. `working-space/docs/channel-spec.md` sections 6 (`chapters.json`) and 7 (review checklist).
3. For each chapter, in `working-space/episodes/scenario/{ID}/script/section_NN/`: `script.vi.txt`, `script-trace.md`, `voice-parts/` (`s_NNN.mp3`, `gap.mp3`; for an ElevenLabs one take: `s_NNN.mp3` slices, `timing.json`, `part_01.mp3`, no `gap.mp3`).
4. `working-space/episodes/evidences/{ID}/evidence.md`, and the image files beside it (open the ones you plan to pick on: you must know where the picked words are).
5. `outline.md` (the beat and the emotion of each chapter) and each chapter's `evaluation/review.md` / `evaluation/script-check.md` if present: a sentence they flag as unproven stays plain, with no mark that asserts it.

Stop and name what is missing if there is no script, no trace, or no `evidence.md`. A missing `voice-parts/` is not a stop: plan without timing.

## Unit of work: the sentence

The voice is cut per sentence by `tools/voice/render_voice.py` (`split_sentences`, file `s_001.mp3`…). The plan uses **the same sentences in the same order**:

1. Split `script.vi.txt` with the splitter in `render_voice.py` (import it or copy its regex; do not guess). Strip the `Narrator: [tag]` prefix first, as the renderer does.
2. Number the sentences `NN-k` (chapter, k = running index = the `s_` number). The `[tag]` of the line carries to each of its sentences.
3. The trace table counts its own `dòng.câu`; map each sentence to its trace row by line and position. If the numbers of sentences, trace rows and `s_*.mp3` disagree, **do not guess**: list the mismatch, align by text where it is unambiguous, and put the rest in `Cần người xem`.
4. Timing: `ffprobe` the duration of each `s_NNN.mp3`; `gap.mp3` sits between sentences. `start` of a sentence = sum of earlier durations and gaps. Check the sum against `voice.mp3` (tolerance 0.3 s) and report the difference.

## What the plan decides, per sentence

Everything below follows the rules; where a rule and a taste clash, the rule wins.

**Picture (R4, R9, R12.7)**
- `evidence`: ids from the trace row for that sentence. Use only ids that exist in `evidence.md`. Never an image the trace does not give unless it is a watch photo from the trace's `ảnh đồng hồ` column.
- `purpose` follows the evidence row: `chữ` images are picked on their `câu cần pick`; `ảnh` images are never used as reading material.
- `đúng vật?` decides the label: `cùng mẫu` and `minh hoạ` get a hand label on the picture (`cùng mẫu, không phải chiếc trong vụ này` / `minh hoạ`) at the moment it lands. R12.7: the label lives on the picture only; the spoken line does not say "ảnh minh hoạ" / "cùng mẫu" (it sounds like reading a caption). Flag only a sentence that talks as if the picture were the real object.
- Every picture shows `ref: <source>` from the `ref` column. A row with a source that is unknown, or `đọc được ở 9:16 = chưa kiểm` for a picture used as text, is flagged `rủi ro`, not hidden.
- A sentence with no evidence gets **no new picture**: it stays on the picture already on the desk, or on the empty desk. Do not fill silence with a picture that merely looks right (R2). Many consecutive sentences with nothing to show is a finding for the owner, not something to patch.

**Ink (R6)**
- `marks`: `circle`, `underline`, `highlight`, `link` (joins two pictures). One idea, one mark; the mark picks a part of the picture and never rewrites it.
- **Dense pictures get a light mark, never a circle (R6.2, owner's rule 2026-12-21).** When the picture holds a lot of information (a table, a dense page of text, a photographed document; any picture whose evidence row says `chữ` with several lines), do not plan `circle`: a ring covers the neighbouring words and blurs the whole table. Plan `highlight` (a translucent tint over exactly the cell or line to pick, as tall as its `box`, so the words stay readable; the default for a cell in a table or a phrase inside a paragraph; two cells take two boxes) or `underline`. Keep the `box` tight on the picked words only. `circle` is for a small target that stands alone (one number, one name, one detail of an object photo) where the ring touches no other text.
- `target`: the exact words, number or region on the image (open the image; write what is really there, not what the sentence says). If it cannot be found on the image, there is no mark and the row says why.
- `ink`: `black` for `fact`, `red` for `opinion`. An `opinion` sentence must be spoken with "theo mình" (check the text); if not, flag it.
- `keyword`: the spoken word the mark belongs to. The mark starts at `keyword_time − 0.15 s` or earlier, never later (R6). Without word timing, use the sentence start plus a proportional estimate and set `timing: "estimated"`; word timing needs a later step (ASR or TTS alignment) and the plan says so.
- `transition` sentences carry no mark.

**Ink on paper (R6.1, raised 2026-12-21: draw a lot)**: drawing is the channel's strength and the viewer should be surprised by how much is drawn. Plan hand-drawn ink generously, not only where a picture is missing:
- **The first 3–4 seconds of a chapter are never blank paper.** Plan something to look at (a drawn figure or object that sets the scene, a handwritten question, a picture landing) at second 0, and say what it is in `plan.md`.
- **Minimum density per chapter:** a drawn group for about every 3–4 told sentences; every sentence longer than ~5 s with no picture to pick gets ink; several real drawings per chapter (person, factory, document, coin, gear, magnifier, scales, clock, question mark, bolt, boxes with arrows, a timeline), not only words and underlines; relations (who did what to whom, A then B, A heavier than B) drawn as boxes + arrows, scales, timelines instead of only spoken. Vary the kinds across the chapter.
- The library `working-space/tools/render/ink.py` lists the shapes. In the plan write the idea per sentence (e.g. `người + tờ quyết định → ô COMCO`), the render step turns it into `doodles.py`.
- A drawn figure illustrates an idea of the sentence; it never implies a detail the claims do not have (number, look, place), and a diagram with no sourced numbers says `hình phác`.
Keep to R6.1: no stretch of ~5 s of telling over blank paper; black for narration, red for the narrator's opinion, a viewer question or a reminder; keywords and relations only (A → B, A ≠ B, a year on a timeline), never the whole sentence; a diagram with no sourced numbers is labelled `hình phác`; a drawn watch or object is only a placeholder for a real picture, so list it as `thiếu ảnh` too. Plan the groups in `plan.md` (table: sentence, what is drawn, colour). Authoring is done by the render step with `doodles.py` (see `channel-video-render`); the plan only decides *what* is drawn. Small illustration pictures (watches) get `w` ≤ ~440 and sit side by side (`lands[].w/dx/same_row`) so one never hides the other.

**Desk and camera (R6)**
- `density` per sentence: `thưa`, `vừa`, `đầy`, `chồng`, `gọn`. Follow the story's emotion from `outline.md` and the tag (calm opening → sparse; crisis → piled up; recovery → tidy). Pictures that sink behind are blurred, but never one that is being drawn on in that sentence, and never an illustration photo (`minh hoạ`): `focus` is one id or a list of every picture with a mark in the sentence. Illustration photos get `lands[].w` ≈ 380 (small, whole in frame), and the sentences that show them use camera `out`; keep one camera mode across a run of sentences (no `in`/`out` flicker every 3 s). Owner's rule, 2026-12-16.
- `camera`: `in` (detail, fact), `out` (scale, consequence), `hold`, `ink` (frame the hand-drawn group). A zoom serves what is being said.
- **A picture that lands twice** gets a second id on its second landing: `e30@2` everywhere that sentence names it (`evidence`, `desk`, `lands`, `clear`, `focus`, `labels`, `marks.evidence`, `marks.to`). One id for two landings makes the renderer overwrite the first position.
- **`in` and ink do not mix.** `in` frames only the marks, so ink written in the same sentence falls outside the frame. A sentence with marks and ink takes `camera: ink` and `frame: ["<picture>", "<ink group>"]`; use `in` only when the sentence has marks and no ink. Do not plan `out` once more than ~6 pictures sit on the desk (the zoom-out makes text unreadable on a phone): plan `ink` with a `frame` instead.
- **Tall pictures** (portrait posters, ~1000 px on the desk) must leave the desk once the story is done with them, before any sentence that needs a picture above them and ink below them in one frame. Plan the `clear`.
- **`refs` is required, not optional** (R6.1.8): every id in `lands` gets `refs[id] = "ref: Tác giả, năm, giấy phép"` from the `ref` column of `evidence.md` (short form for illustrations). Two illustrations on one row get `dx` (≈ ±215). Plan no viewer-facing text (`ink` groups, labels) on top of an evidence picture (R6.1.9).
- **Always write the keys** `lands`, `clear`, `focus`, `refs`, `marks` on every sentence (empty list or `null` when unused); a missing key is not the same as an empty one for the renderer.
- Segments of 30–60 s are the render unit (R10.2): cut at a sentence boundary and fill `segments`.

**Sound (R6)**: `sfx` per event: `paper` when a picture lands, `pen` for each mark, `tick` only at the key moment. SFX stay under the voice. Name them; do not mix anything.

## Files you write

Each chapter's two files go **inside that chapter's own folder**, `working-space/episodes/scenario/{ID}/script/section_NN/`, next to its `script.vi.txt`, so the plan is plainly that chapter's. Never a shared `video/` folder, never one file for several chapters. Planning several chapters = repeat per folder.

1. `script/section_NN/chapters.json`, as in `channel-spec.md` section 6 but holding **one** chapter (`chapters` has a single element), extended per line:

```json
{
  "id": "01-4",
  "vi": "…", "tag": "serious",
  "claims": ["c06"], "kind": "fact",
  "audio": { "file": "voice-parts/s_004.mp3", "start": 12.41, "dur": 5.2 },
  "evidence": ["e32b"],
  "label": null,
  "marks": [
    { "evidence": "e32b", "type": "circle", "target": "76 388", "ink": "black",
      "keyword": "chín mươi nghìn", "at": "keyword", "timing": "estimated" }
  ],
  "density": "vừa", "camera": "in",
  "sfx": ["paper", "pen"],
  "flags": []
}
```
   Chapter objects also carry `title`, `est_seconds` and `segments` (`[{ "from": "01-1", "to": "01-9", "start": 0, "dur": 41.3 }]`). The file must parse as JSON.

2. `script/section_NN/plan.md`, the table the owner reads, for that one chapter:
   - A header with the chapter's beat and emotion curve in two lines.
   - A table: `câu | thời điểm | lời (rút gọn) | ảnh | nét mực (đen/đỏ, chỗ pick) | bàn / camera | cờ`.
   - **Phủ ảnh**: how many sentences have a picture, how many have none, the longest run without one.
   - **Cờ**: every flag, one line each.
   - **Cần người xem**: mismatches, missing ids, risky pictures, questions only the owner can answer.

3. A line in `working-space/episodes/scenario/{ID}/LOG.md`: date, step (video plan), agent, tokens if known, chapters planned (one line per run, name the `section_NN` folders written).

Touch no script, trace, evidence or planning file.

## Flags (never silent)

`thiếu ảnh` (a fact sentence with no picture), `ảnh không có trong evidence.md`, `ý kiến thiếu "theo mình"`, `chữ không tìm thấy trên ảnh`, `ảnh chưa kiểm 9:16`, `rủi ro bản quyền cao`, `lệch số câu`, `ước lượng thời điểm`, `bàn quá thưa / quá dày kéo dài`. A flag names the sentence and what would close it.

## Checks you can run before you finish

- Both files sit in the `section_NN` folder of the chapter they describe, and `chapters[0].id` equals `NN`.
- `chapters.json` parses; every `evidence` and `marks.evidence` id exists in `evidence.md`; every `claims` id exists in the trace.
- Every `opinion` mark is `red`, every `fact` mark is `black`; every `transition` has no marks.
- Sentence count equals `s_*.mp3` count (or the mismatch is listed); start times are increasing; the total is within 0.3 s of `voice.mp3`.
- No mark starts after its `keyword`; no picture lands on a sentence that is not its own or the next one's lead-in (a picture may land up to 1 sentence early, never late).
- Segments are 30–60 s, cut at sentence boundaries.
- No sentence text was changed: `vi` equals the script sentence exactly.

## Reply

For each chapter: sentences, duration, pictures used, sentences without a picture, mark count (black / red), flags by kind. Then the questions that need the owner (G-gate: the plan is **not** approved until the owner says so) and what is open: word timing (needed before the render step). There is no English script any more (owner, 2026-12-17). Another agent reviews the plan (R11.1); say so. Do not paste the plan.
