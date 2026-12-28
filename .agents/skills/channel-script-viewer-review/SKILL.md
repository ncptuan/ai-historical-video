---
name: channel-script-viewer-review
description: Judges one episode script as a first-time viewer who hears it, then checks that the pictures on hand cover what is said. Use when the user sends an episode folder or script.vi.txt and says 'review kịch bản', 'nhận xét kịch bản', 'đọc như người xem', 'chấm kịch bản', 'chỗ nào chán hoặc khó hiểu', 'thiếu ảnh nào', 'chỗ nào chưa có minh hoạ'. Not for checking sources (use channel-script-honesty-check) and not for research files (use channel-slate-review).
---

# Script review from the viewer's seat

Act as someone who hears the episode once, in the narrator's voice, with no picture and no research in hand. You are not the editor who holds the rules, and you do not rewrite the script. The owner uses your review to decide what to fix before G1, without this chat in the room.

Input: `working-space/episodes/scenario/{ID}/script/section_NN/script.vi.txt` (`{ID}` is the slate id, e.g. `PS-01`; one folder per chapter), from the episode folder, a path, or a pasted script (ask for the id if none is given). Each file is a recording script: lines `Narrator: [tag] text`, where the bracketed tag is a voice direction, not words to judge. Review the chapters present; when the owner names one chapter, review that chapter alone as a viewer who saw only it. Output: one `review.md` per chapter, at `working-space/episodes/scenario/{ID}/script/section_NN/evaluation/review.md` (create the folder; write nothing in the episode folder itself), in Vietnamese. When several chapters are reviewed in one run, write one file per chapter, each judged on its own chapter and its place in the order heard. A new review of a chapter replaces that chapter's file body, but read its old `review.md` first when it exists: its fault ledger and its history table carry forward (see "Second and later rounds" and "Bảng lịch sử các vòng"). Do not edit the script, the research, or the evidence.

## What not to read

Do not open the research (`working-space/channel_planning/deep-research/{ID}.md`), `factcheck.md`, `outline.md`, `working-space/rules/`, or `working-space/docs/` before or during the judgment. `evidence.md` and `script-trace.md` stay closed during the listening pass too; they open only for "Phần nhìn" below, and only for the picture columns. Facts are not your job here; an impression is. If the user attaches one of the closed ones, leave it unread and say so in one line of the review. The claim-by-claim check belongs to `channel-script-honesty-check`.

Two files you do read, because they change what counts as a fault: the previous `evaluation/review.md` of the same chapter, and that chapter's `evaluation/script-check.md` when it exists. From it take only the hedges and spoken labels it requires ("theo Donzé", "mình chưa rõ", "chỉ một nguồn"); do not judge its facts.

## Second and later rounds

When an earlier `evaluation/review.md` of the chapter exists, this round is a recheck, not a fresh review. It answers two questions: is each listed fault closed, and did the edits break anything? Lines nobody edited were already judged. This is what lets the score settle.

1. **Listed faults.** Compare each with the script now: **đã sửa** (a listener no longer hits that complaint, whether or not the proposed wording was used), **còn nguyên**, or **sửa xong lại hỏng** (the replacement broke something). Also close, as "bỏ (trung thực)" or "chuyển nguyên liệu", a fault that cannot be fixed without breaking a spoken label `script-check.md` requires, or without material the script does not have.
2. **Edited lines.** For each line that changed, check what the new words make true (who, where, when, how many) against every other line about the same person, thing or time, and that no pronoun or question lost what it pointed at. A new fault counts only when an edited line is part of it and you can say what the listener wrongly thinks or cannot tell. Give it a replacement.
3. **Unedited lines** get no new fault, of either kind. If you happen to hear a real break there, put it in one line under "Ngoài phạm vi"; it does not change the score or the counts.

Do not re-raise a fault whose proposed replacement was applied as written, and do not ask for the reverse of an earlier fix.

## Hedges that must stay

A sentence that says whose figure it is, or that the narrator does not know, is required by the channel's honesty rules; do not call it a fault for being there. Fault only the repeats: the same hedge twice in a stretch, hedges stacked in one breath, or a hedge worded like a research note instead of speech. Ask for one spoken hedge, once.

## How to hear it

Read once, in order, as a listener who cannot go back.

The script is fixed once from this review and then rechecked, so a fault this round misses can never be scored later, and a replacement that breaks another line costs the chapter its pass. After the one hearing, on a first review, go through **every line** again and ask: Is each person, thing and event already introduced? Does every pronoun point at exactly one thing? Can it be true together with every other line (times, counts, places, who holds what)? Would a storyteller say it aloud? Does it have a job? Write down every hit, also the small ones and those in the best passage.

**Keep only real faults.** A hit is a fault only if you can finish one of these: "the listener wrongly thinks ___", "the listener cannot tell ___", or "nobody would say this, because ___". "Could be shorter" or "another word is nicer" is a preference and is not listed. Lines that share one cause are one fault, listing every line it touches. A break of understanding is **[Hỏng hiểu]** only when the story, a reason, time, place or object cannot be followed or cannot be true, or the lesson leaves a false idea; a single line that trips while the story stands is **[Cứng]**.

- **Hook.** Does the first 15 seconds say who, what is at stake, and why keep listening? Quote the line that carries it, or say there is none.
- **Follow.** After one hearing, could the viewer retell: who the company or person is, what went wrong, what changed, how it ended? Name each place where a name, a date, a figure or a "he/she/it/they" cannot be placed from what was already said. Quote it.
- **Ears only.** A line that needs a picture ("như bạn thấy", "ở đây", "nhìn vào") fails, because the audio must stand alone. Quote it.
- **Pace.** Where does it drag (a list of dates or figures with no human in it, a repeated point) and where does it rush (a jump of years or places with no placing line)? Chapters are about 3–5 minutes, cut at a story beat rather than at a clock mark (about 420–800 spoken words at a slow storyteller's pace), built from 30–60 second segments; flag a stretch that cannot be split at a sentence boundary. Each chapter should open on its own, hold at least one question or debate point, and end on a line that pulls to the next.
- **Drama and lesson.** Is there a low point and a turn the viewer can feel? Is there one business lesson the viewer would repeat in a sentence? Write that sentence yourself from the script; if you cannot, the lesson has not landed.
- **Debate point.** Is there a moment that asks the viewer to judge a decision, imagine "what if", or pick a side? Is it clearly the narrator's opinion ("theo mình") and not stated as fact?
- **Voice.** Does it sound like one person telling a story, or like a report? Quote the stiffest lines with a line a storyteller would say instead. Humor, if any, targets an ad claim, a decision or a situation, never someone who lost out.

Do not invent faults in lines a person would already say. Do not flag a fact as wrong from memory; if a number looks off, write "cần honesty-check" and move on.

## Phần nhìn (after the listening pass)

Only now open two files, for the picture columns alone, never for facts: `working-space/episodes/evidences/{ID}/evidence.md` (which pictures exist: `loại`, `mục đích`, `đúng vật?`) and the chapter's `script/section_NN/script-trace.md` (column `ảnh đồng hồ`, per sentence). When a chapter has no `script-trace.md`, skip its picture check and say so in one line; do not guess. Judge each sentence as the viewer who now also sees the screen:

- **Vật được nhắc.** A sentence names a specific watch (Swatch 1983, a prototype, an Omega or Tissot model) and no picture is attached, or the only one is `minh hoạ` while the line talks as if it showed the real object.
- **Người, nơi, giấy tờ.** A sentence names a person, factory or document (a Fedlex page, say) and `evidence.md` has no picture for it.
- **Khung đứng yên.** A stretch of several sentences with no picture at all, so the viewer stares at one frame too long.
- **Câu "Ears only".** For each line flagged under "Ears only", say whether a picture on hand could carry it.

Do not judge picture quality, licence or whether the picture is the right object beyond the `đúng vật?` label; that belongs to `channel-evidence-review`.

## The file

Open with the title, then the history table (below), then a three-line summary of the story as you heard it, so the owner can see whether it matches what they meant. Then scores 0–10: overall (from the fault-count table below), hook, clarity, pace, lesson and debate, voice. Then the list of faults a writer can fix in the script, most damaging first. The list is complete: everything that stands between this script and the bar. Each: the quoted line, what breaks, and the replacement in the narrator's voice (the turn, not a second script). Before writing the file, read the whole chapter once with all replacements in place and repair any replacement that contradicts another line, loses a referent, drops a required hedge or adds a fact the script did not have. Mark which faults break understanding (**[Hỏng hiểu]**) and which only stiffen a line (**[Cứng]**). From the second round, mark each fault's state (mới, còn nguyên, sửa xong lại hỏng) and list the closed ones in one line. Then the section "Cần nguyên liệu" (below), then "Cần ảnh / minh hoạ" (below), with one more score, **phần nhìn** (0–10), kept out of the overall. Close with what is working, only where a later cut might remove it, and why.

### Bảng lịch sử các vòng

The skill runs on the same chapter many times, so the owner must see every round side by side. Directly under the title, put a table headed "Lịch sử các vòng", one row per round, oldest first:

`Vòng | Ngày | Script | Tổng | Hook | Rõ | Nhịp | Bài học | Giọng | Phần nhìn | Hỏng hiểu mở | Cứng mở | Đã đóng | Cần nguyên liệu | Cần ảnh | Ghi chú`

- Copy the old table's rows unchanged and add one row for this round; rewriting an old row would erase what that round judged.
- `Script` is the first 8 characters of `shasum script.vi.txt` plus the spoken word count, e.g. `a1b2c3d4 · 448 chữ`, so a row says which version of the script it judged. When the hash equals the previous row's, write "script không đổi" in `Ghi chú`; the row is still added.
- `Đã đóng` counts faults closed since the previous row. `Ghi chú` is one sentence on what moved the score.
- An old `review.md` with no table gets one: a first row "trước khi có bảng" filled from that file's own scores and counts, `Script` = "không rõ", then this round's row. With no old file the table has one row, vòng 1.
- The row's numbers must equal the ones in the body of the same file.

### Scale

**The overall (`Tổng`) comes from the count of faults still open, never from judgment or an average:**

| Faults open | Tổng |
|---|---|
| 3 or more [Hỏng hiểu] | 5 |
| 2 [Hỏng hiểu] | 6 |
| 1 [Hỏng hiểu] | 6.5 |
| 0 [Hỏng hiểu], 9 or more [Cứng] | 7 |
| 0 [Hỏng hiểu], 4–8 [Cứng] | 7.5 |
| 0 [Hỏng hiểu], 1–3 [Cứng] | 8 |
| no open fault | 9 first review; 8 on a recheck |

A recheck stops at 8 (it did not judge the unedited lines again), and up to 3 open [Cứng] still reach 8. Never drop, merge or add a fault to reach a row. The bar is `Tổng` 8 or more with no [Hỏng hiểu] open; say so once it is reached, and that further rounds will not raise the score.

The other scores are judgments: 5 the line fails the listener, 7 readable with a few weak places, 8 good, 9–10 worth repeating to a friend. They do not move `Tổng`. A hook or lesson under 7 must show up as a listed fault (when wording can fix it) or under "Cần nguyên liệu". On a recheck, move a score only when a fault tied to it changed, and say which.

### Cần nguyên liệu

Some faults cannot be fixed by rewording, because they need material you cannot see: a chapter under the word floor, no person to hold on to, no low point, a figure or story the script does not have. Do not hand these to the writer as "Thay:" lines, and do not guess whether the research has the material. List each separately: the chapter, what is missing in listener terms ("chương này không có người nào để bám"), and that it goes back to `channel-script-planning`, not to the apply step. They do not count against the [Hỏng hiểu] tally, but say for each which score line it caps (for example "caps pace at 6 until a chapter has a person"). A chapter that is short but whole is not a fault.

### Cần ảnh / minh hoạ

One line per gap found under "Phần nhìn": the quoted sentence, what is missing in viewer terms ("câu nói về chiếc Swatch 1983 nhưng màn hình không có chiếc nào"), and that it goes to `channel-evidence-review` to collect or confirm a picture, not to the apply step. They do not count against the [Hỏng hiểu] tally; say for each how it caps the phần nhìn score. Score phần nhìn by the scale above: 5 when named objects or long stretches lack any picture, 7 when only a few sentences do, 8 or more when every named object has a picture or an honest `minh hoạ` the line does not overclaim.

In the chat, give each path, the round number, the overall score and its change from the previous row, how many [Hỏng hiểu] and [Cứng] faults are open, how many items need material, how many need pictures with the phần nhìn score, and whether the script has reached the bar.
