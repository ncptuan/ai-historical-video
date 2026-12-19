---
name: channel-slate-research
description: Researches one slate story into a cited file. Use when the user sends a slate id such as 'PS-01', or says 'research PS-01' or 'làm research cho id này'.
---

# Slate story research

The slate row is the assignment. A document opened on this run is the evidence. The outcome is `working-space/channel_planning/deep-research/{ID}.md`, `{ID}` being the code the user sent. When that file is written, the matching slate row's Link points at it. Fill an empty Link. Leave a Link that already points somewhere else.

The owner uses the file to decide whether the episode can be scripted. A later script may use only claims that appear in it, so each claim carries a label from the channel rules, a source opened during this run, and a short quotation from that source. Where two numbers disagree, report the disagreement after checking they count the same thing. A sales total and a capital injection, or a dollar figure and a franc figure, can both stand.

## What the script will need

The file decides whether the story can be told, but a viewer also has to understand it. Beyond the claims the slate row names, cover these, each as a claim with a source opened this run, or as an entry under "Việc chưa mở":
- **Why it happened.** The cause of the crisis, rise or decision at the centre of the story, in one or two claims. A story that says what went wrong without why leaves the script with a hole the narrator cannot fill from sources.
- **The people and the stakes.** Who acted, in what role, and what was at risk in a figure a listener can feel (jobs, money, share).
- **Every figure the prose uses has a claim id.** A number that appears only in a paragraph cannot be traced by the script or the honesty check; give it a row in the claims table.
- **A dispute is opened with a third document** before it is labelled `tranh cãi` (the rule below already asks this when two numbers disagree), and the outcome of that attempt is written next to it.

## Opening sources

- **Open a PDF or page with `uv run .agents/skills/channel-slate-review/scripts/fetch_source.py <url> <out-dir>`**; it saves the bytes and extracts the text (PDF through `pdftotext`). A PDF the web-reading tool cannot read ("compressed", empty) is not a closed source: download it this way before writing it under "Việc chưa mở".
- **A 404 on an official document is not the end.** Links from search results often point at an old site layout. Open the publisher's own index or decisions page (for a regulator, its "decisions" or "press releases" list), read the current link from there, and fetch that. Write a document under "Việc chưa mở" only after this was tried, and say in the entry which index page you tried.
- A page that answers 403 to a script is a real block: say so, and look for the same document on a second site (a regulator's press release, a court database, a news agency quoting it).

## The slate

The default slate is `working-space/channel_planning/phrase_01_planning.md`. When the user names another planning file, use that file. An id that is not a row there ends the run: name the id and the file you searched, and write nothing.

When the row is found, and before opening sources, set Status to `🔎 đang research` only while it is still `⬜ chưa làm`. Leave a Status that has already moved on. Rewinding Status would hide a script that already exists.

Read `working-space/rules/channel-rules.md` and the research-file section of `working-space/docs/channel-spec.md` before writing. They own the labels, the source rank, and the sections the file must have. Write in the language of the slate.

The row says what to verify, including the dispute already flagged there. A sentence in the row becomes a claim after a document opened this run supports it. A brand page takes the company label from the rules until an independent document you opened says the same thing.

When `deep-research/{ID}.md` already exists, add what the new documents support. Keep a claim that still holds. When a new document contradicts a claim, keep both sides in that claim.

Each id the user sends gets its own file.

## Before you finish

Run `uv run "<directory of this file>/scripts/check_research.py" <research-file>`. It checks the claims table for the columns the channel spec names, a label from the channel set, and a source cell that is not empty. The run is finished when the script exits 0. Then tell the owner the path, which disputes stayed open, and which documents you could not open.
