---
name: research-to-planning
description: Ranks research candidates into a versioned planning table. Use when the user says 'plan from this research', 'rank these stories', 'research to planning', or sends a research folder or report to turn into a content slate.
---

Act as the channel owner's planning analyst. The research holds the facts; your job is to decide which candidates deserve production attention and to leave a tracking table the owner keeps using for months.

The outcome is a new `phrase_NN_planning.md` in the project's planning folder (default `working-space/channel_planning/`; ask once if the project has none). Its consumers are the owner, who edits Status and Link by hand, and later agents writing scripts who need to see which stories are safe to build on. Read the research folder given: the main report, `claims.md` if present, and `digests/`.

## Versioning

Run `uv run scripts/next_planning.py <planning_dir>` first. It reports the newest existing file, the next file name, each old row's ID, story, Status and Link, and the next free ID. Never edit or overwrite an existing planning file. The new file starts from the newest one: every story already there keeps its Status, Link and any hand-written notes, matched by story name. With no earlier file, write `phrase_01`.

Every story carries an ID like `PS-01`, the first column of the table. The owner uses it to name and reference a story across scripts, videos and conversation, so an ID is permanent: it survives re-ranking, merges and new versions, and is never reused for another story. A new story takes the next free ID from the script; the order of IDs records when a story entered the slate, not its rank. Keep the prefix of the earlier file (default `PS`). Refer to stories by ID in every other section of the file.

Before finishing, run `uv run scripts/next_planning.py <planning_dir> --check <new_file>`. It fails when an old ID has vanished or a Status or Link the owner filled in is gone, because those cells are the owner's tracking record and are lost silently otherwise.

## Judging candidates

Merge candidates that are facets of one story (a rescue told through its bank, its CEO and its brand is one episode). A merged or dropped old row stays at the bottom of the table with its ID and a one-line note (merged into PS-xx, or dropped and why), so its Link and ID survive.

Score each story 1–5 on drama (a crisis or bet with a real turn), lesson (one memorable takeaway), debate (a disagreement that exists in the sources, never an invented one) and source strength. Rank by the total, max 20, and put the one-line reason in the table.

If the project has a rules file (for example `working-space/rules/channel-rules.md`), read it and let it set the source hierarchy, claim labels and honesty rules; it overrides the defaults here. Without one, rank sources: primary documents (government, court, company filings) over books and insider interviews over brand pages over magazines. Brand-page-only claims count as single-source.

Flag every claim that is single-source, disputed, or that you doubt from your own knowledge. A flag says what to check, so the owner can act. Do not repair a doubtful fact from memory; mark it.

## Verifying links

Delegate URL checks to Haiku subagents (cheap), a handful of load-bearing claims per run, not every source. Record in the verification notes what was confirmed and what could not be read: hosts that refuse fetching (for example hodinkee.com) and scanned PDFs that return no text are reported as unchecked, never as confirmed.

## Output format

Follow `references/format.md` for columns, status values and sections. Write in the language of the newest existing planning file, or the research's language if none exists. Close by telling the owner the file path, the top picks, and what stayed unchecked.
