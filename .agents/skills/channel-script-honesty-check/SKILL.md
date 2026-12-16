---
name: channel-script-honesty-check
description: Checks every sentence of an episode script against its research claims and the channel honesty rules. Use when the user sends an episode folder or script.vi.txt and says 'check nguồn kịch bản', 'kịch bản có bịa không', 'đối chiếu script với research', 'kiểm trung thực trước G1'. Not for a viewer's impression (use channel-script-viewer-review) and not for research files (use channel-slate-review).
---

# Script honesty check

The owner approves G1 on the strength of this file, so every sentence of the script has to be traceable, and everything that cannot be traced has to be named. You are not the author and you do not rewrite the script. A different agent than the one who wrote the script should run this.

Input: an episode folder `working-space/episodes/scenario/{ID}/` (or the path of one `script/section_NN/script.vi.txt`; `{ID}` is the slate id, e.g. `PS-01`). Each chapter is a folder `script/section_NN/` whose `script.vi.txt` is a recording script of lines `Narrator: [tag] text` (the tag is a voice direction, not a claim); check the chapters the owner names, otherwise all that are present, and number sentences as `line.sentence` per chapter. Output: one `script-check.md` per chapter, at `working-space/episodes/scenario/{ID}/script/section_NN/evaluation/script-check.md` (create the folder; write nothing in the episode folder itself), in Vietnamese. A new check of a chapter replaces that chapter's file. Do not edit the script, research, or evidence.

## Read first

`working-space/rules/channel-rules.md` (R2 honesty, R3 labels and how each label must be spoken, R5 debate points, R6 two channels, R7 humor), then the research `working-space/channel_planning/deep-research/{ID}.md` and `factcheck.md` in the episode folder if it exists (claims marked bỏ or sửa there are the ones the script must not use as written), `working-space/episodes/evidences/{ID}/evidence.md`, and each `script/section_NN/script.vi.txt`. `script/section_NN/script-trace.md` and `outline.md` are the author's own account: read them only to see what the author meant, never as proof that a sentence is traced. If the research or the script is missing, name the missing file and stop.

## Check each sentence

Split the script into sentences and number them in the file. For each, record:

- **Claim ids** it rests on (`c01`…). A sentence of fact with no id is untraced. A sentence that is pure transition or opinion needs none, but opinion must be spoken as opinion.
- **Match.** Does the sentence say what the claim's quotation supports, no more? Look for a number, date, name or causal word ("vì", "nên", "chính vì") that the source does not carry. Open the claim's source only when the quotation looks too thin for the sentence; a source you cannot open is recorded as not opened and does not raise anything.
- **Label spoken.** `theo hãng`, `chưa kiểm chứng`, `tranh cãi`, `truyền thuyết` must be said aloud, and `chưa kiểm chứng` before the claim, not after (R3). A `tranh cãi` claim told as settled is a fault. Source conflict is told to the viewer as a conflict.
- **Invention.** Dialogue, thoughts, feelings, weather, "he must have felt" with no source. A reenactment must be spoken as an illustration, not as a record (R2.3).
- **Opinion.** Judgments and "what if" need "theo mình" (R2.2, R5). Humor at someone who lost out, or presented as fact, is a fault (R7).
- **Ears only.** No "như hình", "ở đây", "nhìn vào" (R6).

Then the whole script: at least one debate point of type 3–5 (R5); a type 1–2 point only if the research has it; no purchase advice or affiliate hint (R1.4); every `dùng làm chữ` evidence line that the script leans on has a readable-on-phone mark in `evidence.md` (R4.4); any evidence of high copyright risk (R9) is listed for the owner, not judged.

## The file

One file per chapter, each laid out as follows. Top: counts (sentences, traced, untraced, mislabeled, invented) and the verdict: **đủ điều kiện G1** only when no fault is open, otherwise **chưa**. Then a table, one row per sentence that has any fault (clean sentences stay out of the table, but their count is in the top line): number, quoted sentence, fault type, the claim and its quotation, and the smallest fix that keeps the story (cut, relabel, add "theo hãng", or the missing claim to research). Claims in `research.md` that the script never uses go in one short list; that is information, not a fault. Last: decisions that are the owner's (a choice between two valid directions, never a fact).

In the chat, give each path, its verdict, and the counts.
