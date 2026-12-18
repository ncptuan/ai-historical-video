# Planning file format

Title: `# Phase NN – Planning: <series or topic>`, then a source line linking the research and any rules file, then the date. State that this is a slate to choose from, and that the owner picks the episode.

## Status and Link

Status values, in order: `⬜ chưa làm` → `🔎 đang research` → `✍️ có kịch bản` → `🎬 đang dựng` → `✅ xong`. `⏸ tạm hoãn` sits outside that sequence: the automated workflow skips the story until the owner moves it by hand. A new story starts at `⏸ tạm hoãn` when its source strength is Khá or lower (Khá, Trung bình, Yếu), and at `⬜ chưa làm` only when it is Mạnh. Put the status legend, including `⏸ tạm hoãn`, under the title. Link starts empty; the owner fills it with internal paths to research files, scripts and videos.

## Sections, in order

1. Scoring criteria (the four, 1–5 each, max 20).
2. The tracking table, ranked by score.
3. Priority groups, listing stories by ID: A (strong primary sources, ready to tell), B (compelling, needs one more independent source), C (single-source, hold).
4. Missing stories the research did not cover.
5. Verification notes with the date: what was confirmed, what could not be read and why.
6. Changes since the previous file (new, merged, dropped stories), when the file is a new version of the same slate. For a new phase or series, replace it with one line linking the previous phase file and list only cross-references by ID (overlaps).

## Table columns

`ID | # | Điểm | Câu chuyện | Thời kỳ | Cú ngoặt / bài học | Điểm tranh luận | Nguồn | Status | Link`

ID is `PS-NN` (two digits, or more past 99), always the first column, never renumbered with rank. `#` is the current rank. Keep Status and Link as the last two columns so the owner's edits stay easy to find. Name the source strength concretely ("Mạnh: thông điệp Hội đồng Liên bang 1983", not "good"). When the language is not Vietnamese, translate headers and keep the status emojis.

A real example: `working-space/channel_planning/phrase_01_planning.md` in the project where this skill was built.
