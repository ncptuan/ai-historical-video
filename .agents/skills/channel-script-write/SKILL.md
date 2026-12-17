---
name: channel-script-write
description: Writes the spoken script of every chapter an episode's outline plans, in one run, as files ready to be recorded. Use when the user sends a slate id such as 'PS-01' and says 'viết kịch bản', 'viết lời', 'viết hết các chương', 'viết script thu âm'. Needs the outline and readiness table from channel-script-planning. Not for planning (use channel-script-planning), not for judging a script (use channel-script-viewer-review and channel-script-honesty-check), and not for applying review fixes (use channel-script-apply-review).
---

# Script write

One run writes **every chapter** the outline plans, not one at a time. The output is a set of files that can be taken straight to the voice: one recording script and one trace per chapter.

Input: a slate id (`PS-01`). Outputs go in `working-space/episodes/scenario/{ID}/script/section_NN/`, one folder per chapter (`section_01` is chapter 01). Text in Vietnamese. Answer the owner in Vietnamese.

## Read first

`working-space/rules/channel-rules.md`: R2, R3, R4, R5, R6, R7, R9 and above all **R12** (story beats, chapter shape, writing for the ear, names and numbers, how each label is spoken, watch photos). When this file seems to clash with R12, R12 wins and you tell the owner.

Then, all of it, because a run writes every chapter:
- `outline.md` of the episode: the chapter plan, the owner's decisions ("Quyết định đã chốt", the stance taken "theo mình"), and the **readiness table** at the end.
- `working-space/channel_planning/deep-research/{ID}.md`, including `Bổ sung lúc viết kịch bản`: the only source of facts.
- `working-space/episodes/evidences/{ID}/evidence.md`: which pictures exist, and the `đúng vật?` column.
- `factcheck.md` if it exists. A claim marked bỏ or sửa there is not used as written.

Stop and name what is missing if there is no `outline.md`, no readiness table, or no research file: planning has not run (`channel-script-planning`).

## Which chapters are written

Take the readiness table. Write every chapter marked `sẵn sàng` and `sẵn sàng, có giới hạn` (leave out or label the sentences the table names). A chapter marked `chưa sẵn sàng` is **not written**; name it and what would close it in the reply. The chapters are written in order and as one story: the closing question of a chapter is the opening of the next, and a promise made in one (the outline names them) is paid in the chapter that owns it.

## The recording file: `section_NN/script.vi.txt`

This file is what goes to the voice. It holds nothing else: no title, no heading, no blank line, no number, no stage direction, no comment. One line, one turn of the speaker:

```
Narrator: [tag] Lời đọc của một hơi: một đến ba câu ngắn.
```

- **Speaker**: `Narrator`, the one fixed voice of the channel (R8). Rename it in one place once the owner picks a voice.
- **Tag**: one emotion tag in square brackets after the colon, from this set: `clear`, `warmly`, `gentle`, `soft`, `quiet`, `steady`, `serious`, `sad`, `smiling`, `tired`, `unsure`, `relieved`, `curious`, `tense`, `firm`, `wry`. The tag follows the story, not the paragraph: change it where the feeling turns (a loss, a doubt, a dry joke), and keep it for runs of plain facts (`steady`, `clear`). Never two tags on a line. A tag colours the voice; it never adds a fact.
- **Line**: a breath group, usually 15–40 words. A new line where the voice should pause or the feeling changes. No line is a list.
- **Words for the ear** (R12): short sentences, one idea each, "mình" and "bạn". Numbers and years are written as they are spoken, in words, and rounded the way the claim allows. A name that a Vietnamese reader will stumble on keeps its original spelling in the file; list it in the trace under "Tên cần nghe lại". Also add its respelling to `working-space/tools/voice/pronounce.json` (see "The pronunciation table").
- **No double quotes `"` inside the spoken text** (voice rule, found in PS-01 section 02): the voice engine mispronounces words next to them (it read "vụ hợp nhất là" as "hợp nhất LÀY"). Write a quoted phrase as plain speech, and attribute it in words ("chính phủ gọi vụ hợp nhất này có lẽ là lối thoát duy nhất") instead of marking it. Use a colon or a comma, never `"…"`. Check `script.vi.txt` for `"` before the voice is made.
- **No** report voice ("cụ thể là", "đáng chú ý", "có thể thấy rằng"), **no** words that point at a picture ("như bạn thấy", "nhìn vào", "trên hình", "ở đây"), **no** "chương trước". The script must stand on the voice alone (R6); the pictures are decided later.

## Writing

For each chapter, follow the outline's block and R12:

1. **Every fact sentence rests on a claim** the outline assigns, spoken with the label R3 requires: `tranh cãi` is told as a dispute with both sides, `truyền thuyết` as a legend, `theo hãng` as the company's words, `chưa kiểm chứng` as unproven or left out, `ý kiến` as "theo mình". Where the table says a sentence is left out, leave it out and do not fill the hole with something that sounds right (R2).
2. **No invention**: no dialogue, thought, feeling, weather, room or gesture that a source does not give. Colour comes from facts and from the narrator's stance, not from scenery.
3. **The three answers of the outline** (what the chapter alone tells; what makes the viewer curious and where it is answered; the question left open) are in the text, without being announced.
4. **The chapter's debate question** is a real one tied to a decision or event in the chapter (R5), asked in the chapter, with the narrator's stance as the owner decided it. Do not add one the outline does not have.
5. **Size**: the outline's estimate. At about 150 words a minute, 3–5 minutes is roughly 450–750 words. Cut at the beat, not to fill the clock. Over 5 minutes means a beat that belongs to the next chapter; say so rather than quietly cutting a chapter's story.
6. **Numbers**: at most three new numbers in any 30–60 seconds, and every number sits beside a thing a person did.
7. **Watch photos**: the script does not mention them, but where a sentence is about a watch, the line it sits in names that watch plainly, so the editor can place the picture.

## The trace file: `section_NN/script-trace.md`

The author's account of its own sentences, for the reviewers and the editor. It is **not proof**: `channel-script-honesty-check` checks the script against the research itself.

```
# PS-01 — chương NN — <tên chương> — trace

> Lời khai của người viết, không phải bằng chứng. kind: fact / opinion / transition.

| dòng.câu | claim | kind | evidence | ảnh đồng hồ (đúng vật?) | ghi chú |
|---|---|---|---|---|---|
| 1.1 | c03 | fact | e20 | | |

## Tên cần nghe lại
- ...

## Kiểm máy
- số chữ: ...; số dòng: ...; ước tính phút: ...
```

`dòng.câu` is the line number of `script.vi.txt` and the sentence's place in it. One row per sentence. A `fact` row names its claims; an `opinion` row has `ý kiến` and the claim it comments on; `transition` rows name no claim. `ảnh đồng hồ` lists the watch rows (evidence ids) whose picture could sit on that sentence, with `đúng vật?`, and a sentence about a watch that has no row says so in `ghi chú`.

## The pronunciation table: `working-space/tools/voice/pronounce.json`

The voice tool respells names from this table before it reads the script (key = spelling in the script, value = how a Vietnamese narrator says it; match is exact, case-sensitive, whole word, longest key first). After writing all chapters:

1. Collect every foreign name, brand, model, place, acronym and loanword the scripts hold, including the ones listed under "Tên cần nghe lại" in each trace. Include single words inside multi-word names (`Lange`, `Walter`), since a key only matches the exact spelling in the file.
2. Read the file and add each one that is missing, in the file's style (hyphenated syllables, Vietnamese letters, e.g. `"Hayek": "Hai-éc"`). Never change or delete an existing entry; if one looks wrong for this episode, say so in the reply instead.
3. Keep valid JSON (reload it to check). Add only names that appear in the scripts just written.
4. Name the entries added in the reply, so the owner can listen and correct them.

## Checks you can run before you finish

Mechanical, on each `script.vi.txt`; fix and rerun until clean:
- Every line matches `^Narrator: \[(clear|warmly|gentle|soft|quiet|steady|serious|sad|smiling|tired|unsure|relieved|curious|tense|firm|wry)\] \S`; no empty line; no line starts with `#`.
- Word count and the minutes it makes at 150 words a minute, inside the outline's estimate.
- None of: `như bạn thấy`, `như hình`, `ở đây`, `nhìn vào`, `trên hình`, `cụ thể là`, `đáng chú ý`, `có thể thấy rằng`, `chương trước`.
- Every claim id in a trace exists in the research file.
- `pronounce.json` parses, and every name under "Tên cần nghe lại" has a key in it.

You do not review your own text. The owner's reading is the first review; then `channel-script-viewer-review` and `channel-script-honesty-check`, by another agent (R11.1). Say so in the reply.

## Earlier layout

If `{ID}/script.vi.txt` or `{ID}/script-trace.md` exists at the episode root, it comes from the old layout (all chapters in one file with `## Chương` headings). Use it only as a draft to learn from: the new files are written from the outline and the research, and you may keep a sentence that still stands. After the new files exist and pass the checks, remove the two root files and say so in the reply, so the reviewers do not read two versions.

## Planning table and log

Open `working-space/channel_planning/phrase_01_planning.md` and find the row whose ID is `{ID}`. When **every** chapter of the outline has been written, set its **Status** to `✍️ có kịch bản`. When some chapters were left out, leave the Status as it is and say which. Make sure **Link** holds `[kịch bản](../episodes/scenario/{ID}/)`. Touch no other cell and no other row. If no row has that ID, say so.

Add a line to `working-space/episodes/scenario/{ID}/LOG.md`: date, step (write), agent, tokens if known, the chapters written and the ones skipped.

## Reply

The pronunciation entries added to `pronounce.json`. The folders written, and for each chapter: words, minutes, and the debate question it asks (the question, not the script). The chapters skipped and why; the sentences left out or spoken with a limit; the names to hear again; what the root-layout removal did; and that the review comes from another agent. Do not paste or quote the script.
