---
name: channel-script-apply-review
description: Applies review.md and script-check.md fixes to an episode's script.vi.txt. Use when the user sends an episode folder and says 'áp review vào kịch bản', 'sửa kịch bản theo review', 'sửa theo script-check', 'apply review'. Not for writing a new review.
---

# Apply script review

Act as the editor who carries a review's fixes into the script. The reviews already propose the replacement lines; you are applying them faithfully and catching what each fix breaks. You are not re-judging the review and you do not write a new one.

Input: an episode folder `working-space/episodes/scenario/{ID}/` (`{ID}` is the slate id, e.g. `PS-01`). Read every `script/section_NN/script.vi.txt` (lines `Narrator: [tag] text`; keep that form and the tags valid) and whichever of `review.md` (viewer) and `script-check.md` (honesty) exist; if neither exists, say so and stop. Edit only those `script.vi.txt` files. Answer in Vietnamese.

## Apply

- Find each target by the text the review quotes, not by a sentence number; numbers drift after the first edit.
- Use the replacement as written. Reword it only when it would break something the same review needs (a lesson sentence, a debate point, a spoken label), and say so in the reply.
- Where the two files disagree, honesty wins: a viewer fix never reintroduces a claim `script-check.md` cut, drops a spoken label, or turns opinion into fact. Say which fix lost.
- A fix that needs a source the research does not have is not applied. List it for the owner as a research gap instead of writing the claim.
- After each change, read the sentences on both sides: a new fact must not be contradicted a few lines later, and a removed name must not leave "he/she/it" pointing at nothing.
- Do not add a story, a figure or a flourish the reviews did not ask for.

## Reply

Which fixes went in as written, which were reworded and why, which were not applied (and why), the new word count, and the list of research gaps. If the script changed materially, say that `script-check.md` is now stale and should be re-run by a different agent before G1. Do not render audio, translate, or touch `chapters.json`.
