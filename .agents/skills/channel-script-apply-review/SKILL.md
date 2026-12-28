---
name: channel-script-apply-review
description: Applies review.md and script-check.md fixes to an episode's script.vi.txt. Use when the user sends an episode folder and says 'áp review vào kịch bản', 'sửa kịch bản theo review', 'sửa theo script-check', 'apply review'. Not for writing a new review.
---

# Apply script review

Act as the editor who carries a review's fixes into the script. The reviews already propose the replacement lines; you are applying them faithfully and catching what each fix breaks. You are not re-judging the review and you do not write a new one.

Input: an episode folder `working-space/episodes/scenario/{ID}/` (`{ID}` is the slate id, e.g. `PS-01`). Read every `script/section_NN/script.vi.txt` (lines `Narrator: [tag] text`; keep that form and the tags valid) and whichever of `script/section_NN/evaluation/review.md` (viewer) and `evaluation/script-check.md` (honesty) exist for that chapter; if neither exists, say so and stop. Edit only those `script.vi.txt` files, plus `working-space/tools/voice/pronounce.json` as below. Answer in Vietnamese.

## Apply

- Never leave or add a double quote `"` inside the spoken text; it makes the voice mispronounce the next words. Rewrite a quotation as plain speech.
- Find each target by the text the review quotes, not by a sentence number; numbers drift after the first edit.
- Use the replacement as written. Reword it only when it would break something the same review needs (a lesson sentence, a debate point, a spoken label), and say so in the reply.
- Where the two files disagree, honesty wins: a viewer fix never reintroduces a claim `script-check.md` cut, drops a spoken label, or turns opinion into fact. Say which fix lost.
- A fix that needs a source the research does not have is not applied. List it for the owner as a research gap instead of writing the claim.
- Do not apply the review's "Cần nguyên liệu" items. They need a person, scene or figure from research and belong to `channel-script-planning`. Copy each into the research-gap list with its chapter and the score line it caps, and say the chapter stays short or flat until that material exists.
- Where a fix is a hedge or attribution ("theo Donzé", "mình chưa rõ"), keep one spoken hedge and do not add a second beside it; if the review asks to cut a hedge `script-check.md` requires, honesty wins.
- After each change, read the sentences on both sides: a new fact must not be contradicted a few lines later, and a removed name must not leave "he/she/it" pointing at nothing.
- When all fixes are in, read each edited chapter once from line 1 to the end and repair, with the smallest change, anything a fix broke. The next round is a recheck of the edited lines, so a break you leave behind is what keeps the chapter under the bar.
- Do not add a story, a figure or a flourish the reviews did not ask for.
- Pronunciation: after the edits, compare every foreign name, brand, model, place, acronym and loanword now in the scripts (including single words inside multi-word names) with `working-space/tools/voice/pronounce.json`. Add each missing one in the file's style (hyphenated Vietnamese syllables, e.g. `"Hayek": "Hai-éc"`); the match is exact, case-sensitive and whole-word. Never change or delete an existing entry (if one looks wrong, say so in the reply). Keep the JSON valid by reloading it.

## Reply

Which fixes went in as written, which were reworded and why, which were not applied (and why), the new word count, the pronunciation entries added to `pronounce.json` (so the owner can listen and correct them), and the list of research gaps (including the "Cần nguyên liệu" items, kept apart from the rest). Say plainly that the fixes which went in are what the next review will check as closed, and that the script will not pass the bar while "Cần nguyên liệu" items remain open. If the script changed materially, say that `script-check.md` is now stale and should be re-run by a different agent before G1. Do not render audio, translate, or touch `chapters.json`.
