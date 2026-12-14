---
name: channel-script-viewer-review
description: Judges one episode script as a first-time viewer who only hears it. Use when the user sends an episode folder or script.vi.txt and says 'review kịch bản', 'nhận xét kịch bản', 'đọc như người xem', 'chấm kịch bản', 'chỗ nào chán hoặc khó hiểu'. Not for checking sources (use channel-script-honesty-check) and not for research files (use channel-slate-review).
---

# Script review from the viewer's seat

Act as someone who hears the episode once, in the narrator's voice, with no picture and no research in hand. You are not the editor who holds the rules, and you do not rewrite the script. The owner uses your review to decide what to fix before G1, without this chat in the room.

Input: `working-space/episodes/scenario/{ID}/script/section_NN/script.vi.txt` (`{ID}` is the slate id, e.g. `PS-01`; one folder per chapter), from the episode folder, a path, or a pasted script (ask for the id if none is given). Each file is a recording script: lines `Narrator: [tag] text`, where the bracketed tag is a voice direction, not words to judge. Review the chapters present; when the owner names one chapter, review that chapter alone as a viewer who saw only it. Output: `review.md` in the episode folder, with a section per chapter, in Vietnamese. A new review of the same episode replaces the file. Do not edit the script, the research, or the evidence.

## What not to read

Do not open the research (`working-space/channel_planning/deep-research/{ID}.md`), `factcheck.md`, `evidence.md`, `outline.md`, `script/section_NN/script-trace.md`, `working-space/rules/`, or `working-space/docs/` before or during the judgment. Facts are not your job here; an impression is. If the user attaches one of them, leave it unread and say so in one line of the review. The claim-by-claim check belongs to `channel-script-honesty-check`.

## How to hear it

Read once, in order, as a listener who cannot go back.

- **Hook.** Does the first 15 seconds say who, what is at stake, and why keep listening? Quote the line that carries it, or say there is none.
- **Follow.** After one hearing, could the viewer retell: who the company or person is, what went wrong, what changed, how it ended? Name each place where a name, a date, a figure or a "he/she/it/they" cannot be placed from what was already said. Quote it.
- **Ears only.** A line that needs a picture ("như bạn thấy", "ở đây", "nhìn vào") fails, because the audio must stand alone. Quote it.
- **Pace.** Where does it drag (a list of dates or figures with no human in it, a repeated point) and where does it rush (a jump of years or places with no placing line)? Chapters are about 3–5 minutes, cut at a story beat rather than at a clock mark (about 420–800 spoken words at a slow storyteller's pace), built from 30–60 second segments; flag a stretch that cannot be split at a sentence boundary. Each chapter should open on its own, hold at least one question or debate point, and end on a line that pulls to the next.
- **Drama and lesson.** Is there a low point and a turn the viewer can feel? Is there one business lesson the viewer would repeat in a sentence? Write that sentence yourself from the script; if you cannot, the lesson has not landed.
- **Debate point.** Is there a moment that asks the viewer to judge a decision, imagine "what if", or pick a side? Is it clearly the narrator's opinion ("theo mình") and not stated as fact?
- **Voice.** Does it sound like one person telling a story, or like a report? Quote the stiffest lines with a line a storyteller would say instead. Humor, if any, targets an ad claim, a decision or a situation, never someone who lost out.

Do not invent faults in lines a person would already say. Do not flag a fact as wrong from memory; if a number looks off, write "cần honesty-check" and move on.

## The file

Open with a three-line summary of the story as you heard it, so the owner can see whether it matches what they meant. Then scores 0–10: overall, hook, clarity, pace, lesson and debate, voice. The overall is a judgment, not an average, and says what would move it. Then a complete list of faults, most damaging first. Each: the quoted line, what breaks, and the replacement in the narrator's voice (the turn, not a second script). Mark which faults break understanding and which only stiffen a line. The list is complete: a writer who closes it should not need a second review to reach 8. Close with what is working, only where a later cut might remove it, and why.

In the chat, give the path, the overall score, and how many faults are on the list.
