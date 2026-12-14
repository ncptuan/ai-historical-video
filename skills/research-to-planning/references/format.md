# Planning file format

Title: `# Phase NN – Planning: <series or topic>`, then a source line linking the research and any rules file, then the date. State that this is a slate to choose from, and that the owner picks the episode.

## Status and Link

Status values, in order: `⬜ chưa làm` → `🔎 đang research` → `✍️ có kịch bản` → `🎬 đang dựng` → `✅ xong`. New stories start at `⬜ chưa làm`. Link starts empty; the owner fills it with internal paths to research files, scripts and videos.

## Sections, in order

1. Scoring criteria (the four, 1–5 each, max 20).
2. The tracking table, ranked by score.
3. Priority groups, listing stories by ID: A (strong primary sources, ready to tell), B (compelling, needs one more independent source), C (single-source, hold).
4. Missing stories the research did not cover.
5. Verification notes with the date: what was confirmed, what could not be read and why.
6. Changes since the previous file (new, merged, dropped stories), when one exists.

## Table columns

`ID | # | Điểm | Câu chuyện | Thời kỳ | Cú ngoặt / bài học | Điểm tranh luận | Nguồn | Status | Link`

ID is `PS-NN` (two digits, or more past 99), always the first column, never renumbered with rank. `#` is the current rank. Keep Status and Link as the last two columns so the owner's edits stay easy to find. Name the source strength concretely ("Mạnh: thông điệp Hội đồng Liên bang 1983", not "good"). When the language is not Vietnamese, translate headers and keep the status emojis.

A real example: `working-space/channel_planning/phrase_01_planning.md` in the project where this skill was built.
