---
name: channel-video-plan-review
description: Reviews a chapter's video plan, then fixes what sources allow. Use when the user sends an episode or section folder and says 'review kế hoạch dựng', 'duyệt plan.md', 'kiểm chapters.json', 'kế hoạch nét mực đã ổn chưa'. Not for making the plan (use channel-video-plan) and not for the script (use channel-script-viewer-review).
---

# Video plan review

Act as the second agent R11.1 asks for: you did not make this plan, and you do not write or change script text on your own. The owner holds the opinions; you hold the craft of finding what would make a picture lie, a mark miss its word, or a renderer guess, and of closing it where the sources allow.

Input: a slate id (`PS-01`, with a chapter) or the folder `working-space/episodes/scenario/{ID}/script/section_NN/`. Answer the owner in Vietnamese.

The outcome is `section_NN/evaluation/plan_review.md` and, after the owner's answers, a plan whose `plan.md` and `chapters.json` say one true thing and that `scripts/check_plan.py` passes. The consumer is the owner approving the plan at the G-gate, and then a builder that renders from `chapters.json` without this conversation. That sets the bar: every picture is what the sentence says it is, every mark sits on text that is really on the image, every decision the render depends on is in the JSON, and nothing is left for the builder to guess.

## Read first

`channel-video-plan/SKILL.md` (what the plan must decide, the flags, the checks), `working-space/rules/channel-rules.md` (R2, R4, R6, R8, R9, R11.1, R12.7), then in the section folder `plan.md`, `chapters.json`, `script.vi.txt`, `script-trace.md`, `voice-parts/`; `working-space/episodes/evidences/{ID}/evidence.md`; the research file for the claims the chapter uses. Open the evidence images yourself: you cannot judge a mark or a picture from the table.

Run `uv run .agents/skills/channel-video-plan-review/scripts/check_plan.py <section folder>` before judging. What it reports first (a sentence that differs from the script, a desk that does not add up) is the plan going stale against files the owner changed; say so before anything else.

## Judge before you fix

Each of these has cost a chapter before:

- **The spoken word disagrees with the picture.** Open the image and read what it says. "Hơn 1.600" over a page that reads "près de 1'600" sends the viewer two numbers. Compare with the research claim as well, and name which of the two sources the sentence follows.
- **A picture says more or less than the sentence.** A page that shows Hayek as banks' adviser does not show the banks commissioned him; a "theo X" sentence with no page of X leaves the strongest claim on a facade photo. State what each picture proves and what it does not.
- **A picture whose meaning cuts against the argument.** A quartz watch landing under "quartz was not the cause" reads as the opposite. Ask what the viewer concludes from the picture alone.
- **A `minh hoạ` or `cùng mẫu` picture under a sentence that talks as if it were the real object** (R12.7). The label is on the picture only; never propose a spoken "ảnh minh hoạ" / "cùng mẫu" clause (owner's rule, 2026-12-16). The fix is a different picture or none, the owner's call.
- **A hook with nothing to look at.** Count seconds without a new picture at the start and the longest run overall, and say what is on the desk during each run. A gap is a finding, not something a lookalike picture patches (R2).
- **A picture without a source line, or text over a picture** (R6.1.8–9). Every `lands` id needs a `refs` entry; illustrations on one row need distinct `dx`; no `ink` group or label may be planned over an evidence picture. These are B-class slips: fix them without asking.
- **A circle on dense data (R6.2, owner's rule 2026-12-21).** A `circle` on a picture of a table, a dense page or a photographed document ringing a line of text covers the words around it and blurs everything. The fix is B-class (make it, no need to ask): change it to `highlight` (translucent tint over the exact cell or line) or `underline`, tighten the `box` to the picked words, and say so. Keep `circle` only for a small target standing alone. `check_plan.py` warns about `circle` on a `chữ` picture whose box is wide or thin; read each warning and fix or justify it.
- **Too little drawing (R6.1, raised 2026-12-21).** Count from `chapters.json`: is there anything on screen in the first 3–4 s (a picture landing, or an `ink` group starting at ≤ 1 s)? Is any told sentence longer than ~5 s on empty paper with no ink? Does the chapter have real drawings (person, object, boxes with arrows, timeline) about every 3–4 sentences, or only words and underlines? These are findings. Fix by adding the missing groups to the plan with what is drawn (`plan.md`), not by inventing numbers; the render step writes `doodles.py`. A blank hook is a defect to fix, not to report.
- **A mark that cannot be checked.** The `target` must be words that are on the image; the mark starts at or before its keyword minus 0.15 s, and with estimated timing the real error is larger, so ask for a wider margin until word alignment exists. Read the arithmetic before you claim a margin is missing: a wrong review finding costs the owner a round.
- **A sentence the viewer cannot read.** A page in French, German or English needs a Vietnamese gloss, or the owner decides it does not.
- **The desk is not in the JSON.** A renderer needs, per sentence, which pictures land and when, which leave, which are on the desk, which is sharp, and when each sound plays. Density words that the desk count does not support are decoration.
- **Segments.** 30-60 s, cut at a sentence boundary, not opening on a pronoun whose noun sits in the previous segment.
- **Ink running past the end.** Ink or marks of the chapter's last sentence whose end time is later than the end of the voice + 0.8 s hold (`TAIL` in `build_part.py`): the chapter would end mid-stroke. Shorten the ink or flag it.
- **Stale text.** Flags that say a gap is closed while the JSON still holds the gap; counts in `Phủ ảnh` that differ from the JSON; audio that no longer matches the script, so every later start time is wrong until it is re-rendered.

## Write the review

`evaluation/plan_review.md`, in Vietnamese: a short verdict, then findings in three groups so the owner reads what is theirs first.

- **A, blocking and the owner's.** Wording of the script, which pictures to use, what a risk level is worth (collecting more evidence is not asked: do it, step 4, and report what you added and what no source allowed). Each says where, what is wrong with evidence from the file, the options, and a recommendation.
- **B, the plan's own slips.** Missing flags, labels in the flag but not in the JSON, ids missing from a line, stale counts. You fix these without asking.
- **C, what a builder lacks.** Fields missing from the schema.

End with what you did not check (audio not heard, sources not opened) so the owner knows its limits.

## Fix

Ask the owner every A item in one batch, each with its options and your recommendation; do not ask what a rule already settles. Then, in this order, only what the answers and the sources allow:

1. B items and the schema in `chapters.json`; rebuild `plan.md` from the JSON so the table, `Phủ ảnh`, `Cờ` and `Cần người xem` match it, and run `check_plan.py` until it exits 0.
2. Script text only when the owner chose a wording; change the sentence in `script.vi.txt` and `script-trace.md`, set `audio.stale` on that sentence and write the chapter `timing_note`. You cannot render audio: tell the owner which `s_NNN.mp3` to re-render and that every later start time is stale until then.
3. `script-trace.md` only with the owner's yes, because the script writer owns it: realign it to the script's sentences and keep the claim ids and kinds.
4. New evidence, collected without asking when a sentence has no picture that proves its claim and a public source exists (owner's standing permission, 2026-12-16), through the rules of `channel-slate-evidence`: a crop of the page that proves the claim, a row in `evidence.md` with its risk and 9:16 reading, and `check_evidence.py` exiting 0. Leave the research file as it is.

Record each answer and each change in the review file's closing table (`Tình trạng sau khi sửa`), and add one dated line to the episode's `LOG.md`: step, agent, rounds, what stays open.

## Plan schema

Per sentence in `chapters.json`: `lands` (`{evidence, at}`), `clear` (`{evidence, at, how}`), `desk` (ids on the desk after those events), `focus` (the sharp picture, or a list when several pictures carry marks in the sentence: anything drawn on must be sharp; illustration photos are never blurred, are small via `lands[].w` ≈ 380, and sit under camera `out`), `sfx` (`{sound, at}` with sound `paper`, `pen` or `tick`), `label`, `marks` (each with `keyword`, `keyword_est`, `start`, `timing`, `gloss`), `density` from the desk count (up to 2 thưa, 3-4 vừa, 5-6 đầy, 7 or more chồng), `audio.stale`; per chapter `segments` and `timing_note`. A second picture landing in the same sentence follows the first by about 0.7 s.

## Reply

The review's path; the counts of A, B and C items and which are closed; the decisions that are the owner's, each explained so it reads without your notes; what stayed open (re-render, word alignment, evidence not yet collected). The plan is approved only when the owner says so.
