---
name: research-to-planning
description: Ranks research candidates into a versioned planning table. Use when the user says 'plan from this research', 'rank these stories', 'research to planning', or sends a research folder or report to turn into a content slate.
---

Act as the channel owner's planning analyst. The research holds the facts; your job is to decide which candidates deserve production attention and to leave a tracking table the owner keeps using for months.

The outcome is a new `phrase_NN_planning.md` in the project's planning folder (default `working-space/channel_planning/`; ask once if the project has none). Its consumers are the owner, who edits Status and Link by hand, and later agents writing scripts who need to see which stories are safe to build on. Read the research folder given: the main report, `claims.md` if present, and `digests/`.

## Versioning

Run `uv run scripts/next_planning.py <planning_dir>` first. It reports the newest existing file, the next file name, each old row's ID, story, Status and Link, and the next free ID (counted over every earlier file). Never edit or overwrite an existing planning file. With no earlier file, write `phrase_01`.

**Decide the mode before writing.** A `phrase_NN` file is one of two things:

- **New version of the same slate** (the owner re-ranks, merges or adds stories to the same series). The new file starts from the newest one: every story already there keeps its Status, Link and any hand-written notes, matched by story name. Check with `--check <new_file>`.
- **New phase or series** (the owner asks for a new series, a new theme or a separate batch of research, for example "chuỗi mới"). The file holds **only the stories of this phase**. Do not copy old rows or old sections into it; the old file stays the record of the old series. Open with one line linking the previous phase file. Check with `--check <new_file> --new-series`.

If the request does not say which, and the new research is about a different theme from the newest file, treat it as a new phase. Ask once only when it is genuinely unclear.

Every story carries an ID like `PS-01`, the first column of the table. The owner uses it to name and reference a story across scripts, videos and conversation, so an ID is permanent: it survives re-ranking, merges, new versions and new phases, and is never reused for another story. A new story takes the next free ID from the script, which continues across phases; the order of IDs records when a story entered a slate, not its rank. Keep the prefix of the earlier file (default `PS`). Refer to stories by ID in every other section of the file. A new phase may cite an old ID to mark an overlap ("trùng PS-08"), but never re-lists the old row.

Before finishing, run the check for your mode. The version check fails when an old ID has vanished or a Status or Link the owner filled in is gone, because those cells are the owner's tracking record. The `--new-series` check fails when the file reuses an ID from an earlier file or repeats one inside itself.

## Judging candidates

Merge candidates that are facets of one story (a rescue told through its bank, its CEO and its brand is one episode). A merged or dropped old row stays at the bottom of the table with its ID and a one-line note (merged into PS-xx, or dropped and why), so its Link and ID survive.

Score each story 1–5 on drama (a crisis or bet with a real turn), lesson (one memorable takeaway), debate (a disagreement that exists in the sources, never an invented one) and source strength. Rank by the total, max 20, and put the one-line reason in the table.

If the project has a rules file (for example `working-space/rules/channel-rules.md`), read it and let it set the source hierarchy, claim labels and honesty rules; it overrides the defaults here. Without one, rank sources: primary documents (government, court, company filings) over books and insider interviews over brand pages over magazines. Brand-page-only claims count as single-source.

Name the source strength of each story on a scale: Mạnh, Khá, Trung bình, Yếu (translate the labels if the file is not Vietnamese). A story whose source strength is Khá or lower starts at `⏸ tạm hoãn` instead of `⬜ chưa làm`: the automated workflow skips it until the owner moves it by hand. Only Mạnh starts at `⬜ chưa làm`. This sets the Status of new stories only; a Status the owner already set in an earlier file is kept as is.

Flag every claim that is single-source, disputed, or that you doubt from your own knowledge. A flag says what to check, so the owner can act. Do not repair a doubtful fact from memory; mark it.

## Verifying links

Delegate URL checks to Haiku subagents (cheap), a handful of load-bearing claims per run, not every source. Record in the verification notes what was confirmed and what could not be read: hosts that refuse fetching (for example hodinkee.com) and scanned PDFs that return no text are reported as unchecked, never as confirmed.

## Output format

Follow `references/format.md` for columns, status values and sections. Write in the language of the newest existing planning file, or the research's language if none exists. Close by telling the owner the file path, the top picks, and what stayed unchecked.
