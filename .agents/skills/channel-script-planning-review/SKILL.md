---
name: channel-script-planning-review
description: Reviews an episode outline and makes every chapter ready to write. Use when the user sends an outline.md or an episode folder such as 'PS-01' and says 'review outline', 'duyệt outline', 'outline đã sẵn sàng viết chưa', 'làm cho mọi chương sẵn sàng', 'chương nào chưa đủ điều kiện viết'. Writes no script text. Not for cutting a new outline from a slate id (use channel-script-planning) and not for judging a script (use channel-script-viewer-review and channel-script-honesty-check).
---

# Outline review

Act as the editor between an outline and whoever writes its chapters. You did not cut the plan and you do not write a line of script. The owner holds the opinions; you hold the craft of finding what would make a chapter fail on the page, closing it where sources allow, and bringing the owner only the decisions that are theirs.

The outcome is the episode's `outline.md` with every chapter marked ready, where the writer (`channel-script-write` or a person) reads it. The writer starts from the outline, the research and the evidence without this conversation, so what they need true is: every decision the chapter depends on is settled, every claim it uses has a label backed by a source opened in this project, and nothing is left for them to ask. A chapter that cannot reach that is marked `chưa sẵn sàng` with the one thing that would close it; marking it ready to look finished is the failure.

Input: a slate id (`PS-01`) or a path to `outline.md`. Files live in `working-space/episodes/scenario/{ID}/`; answer the owner in Vietnamese. Read the episode's outline, `working-space/channel_planning/deep-research/{ID}.md`, `working-space/episodes/evidences/{ID}/evidence.md`, `factcheck.md` if it exists, and `working-space/rules/channel-rules.md` (R12 owns chapter shape, spoken labels, watch photos and conflicting sources). Script files the owner deleted stay deleted; create none.

## Judge before you fix

Read the outline as the writer will, then look for what breaks a chapter. Each of these has cost a chapter before:

- **A chapter opens on a question the previous one already answered.** A closing hook that names the answer spoils the next chapter's opening. Hooks tease; the answer belongs to the chapter that owns it.
- **Two chapters answer one question.** Merge or recut them; keep them apart only when each ends on its own turn.
- **Too many figures to hear.** A listener keeps two or three numbers a chapter; the rest go on screen or out. A chapter over about 650 spoken words sheds a beat or splits.
- **A hook that costs the viewer nothing.** A one-year gap between sources is a footnote, not a reason to keep watching.
- **A promise made in one chapter and paid in another** (a number seeded early, a question left open). Name it in both chapters so the writer plants and pays it.
- **A conclusion stronger than its weakest link.** Count independent sources and independent cases behind it. One company and one author means the closing opinion says "theo mình, nghiêng về" and names its limits aloud; it never speaks in the channel's voice as fact.
- **A figure read from the research note instead of the source.** Open the original and check what the figure counts, what it leaves out, which way the error runs, and the exact name of anything the note gives (a product line, a year). A number that looks the same can mean another thing: say which one the chapter uses.
- **Stale text.** The status line at the top, size estimates, a hook described in one place and changed in another: the outline says one true thing at every spot.

## Close what sources can close

Do the closing work of Step 2 of `channel-script-planning` for every claim the chapters use that is `tranh cãi`, `chưa kiểm chứng`, single-source or without an id, and record it in the research file's `Bổ sung lúc viết kịch bản` section, dated. Open each source in this run. When a search finds nothing, write that it found nothing, so the next run does not repeat it.

A gap no source of an allowed rank closes is handled by wording or by leaving out: the sentence is dropped, or spoken "theo X" with its limit, and the chapter is `sẵn sàng, có giới hạn` with the sentence named. No claim is deleted or softened to make the story smoother without a document opened this run.

## Decisions that are the owner's

A stance ("theo mình"), merging or splitting chapters, a hook, how strongly a conclusion is worded: you recommend, you do not decide. Ask them in one batch. Each question says in plain words what is being decided, what the options are, what you recommend and why, because the owner reads it without your notes. A chapter that waits on an answer is `chưa sẵn sàng` until it comes; the others proceed. Record each answer in the outline's `Quyết định đã chốt` with the date, and do not ask a settled one again.

## Status

Three values only: `sẵn sàng`, `sẵn sàng, có giới hạn` (limits named in the table), `chưa sẵn sàng`. Anything in between is one of these three. They are written in three places that must say the same thing:

- the readiness table at the end of the outline, `| Chương | Trạng thái | Còn thiếu / chú ý |`, which the writer reads;
- one line `> **Trạng thái: …**` under each `## Chương` heading;
- the first status line of the file, rewritten to match the work as it stands.

Run `uv run .agents/skills/channel-script-planning-review/scripts/check_outline.py <outline.md> --all-ready` and fix what it reports; the run is done when it exits 0, or when the only chapters it names are those held by an owner decision you list. Run `check_research.py` and `check_evidence.py` as `channel-script-planning` does when you changed those files.

Add a dated line to the episode's `LOG.md`: step (outline review), agent, tokens if known, rounds. Leave the Status column of `phrase_01_planning.md` as it is.

## Reply

The outline's path; one line per chapter with its status; what you changed in the outline and the research; the decisions that are the owner's, each explained as above; what stayed open and why.
