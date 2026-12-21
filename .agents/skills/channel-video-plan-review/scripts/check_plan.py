#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Check that a chapter's video plan is consistent with its script, trace, evidence and voice.

The agent runs this before it reports a plan review done:

  uv run check_plan.py <script/section_NN> [--evidence E.md]

Reads chapters.json, plan.md, script.vi.txt, script-trace.md and voice-parts/ in the folder;
evidence.md defaults to working-space/episodes/evidences/{ID}/evidence.md, found by walking up
from the folder. Checks: json shape and chapter id; every `vi` equals its script sentence
(same splitter as render_voice.py); sentence, trace-row and s_*.mp3 counts; evidence and claim
ids exist; ink matches kind (fact black, opinion red) and transitions carry no mark; desk,
lands and clear agree sentence to sentence; marks start inside their sentence and after their
picture lands; picture and mark ids are on the desk; minh hoạ and cùng mẫu pictures carry a
label; a picture whose evidence row says 9:16 unchecked carries a flag; opinion sentences say
"theo mình" or carry a flag; density follows the desk count; segments cover every sentence at
30-60 s; sfx are {sound, at} inside their sentence; plan.md has one row per sentence and its
counts match the json; changed audio (`stale`) is named in `timing_note`; total audio is
within 0.3 s of voice.mp3 when no audio is stale and ffprobe exists.

Warnings (lines starting "warn:", never change the exit code): a `circle` mark on a `chữ` picture whose box is wide
(>= 30% of the width) or thin (<= 5% of the height) is a ring around a line of text in a dense picture, which covers the
neighbouring words (R6.2, owner's rule 2026-12-21): use `highlight` or `underline` there.

Exit 0 when clean, 1 with one error per line, 2 when a file is unreadable.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

# render_voice.py swaps proper names for phonetic spelling before it splits, so "A. Lange" never breaks a sentence; mirror that here
SENTENCE_RE = re.compile(r"(?<=[.?!…])(?<!\bA\.)\s+")
TAG_RE = re.compile(r"^Narrator:\s*\[[^\]]*\]\s*")
SOUNDS = {"paper", "pen", "tick"}
LABELLED = {"minh hoạ", "cùng mẫu"}


def density_for(n: int) -> str:
    return "thưa" if n <= 2 else "vừa" if n <= 4 else "đầy" if n <= 6 else "chồng"


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"cannot read {path}: {exc}", file=sys.stderr)
        raise SystemExit(2)


def evidence_rows(text: str) -> dict[str, dict[str, str]]:
    rows: dict[str, dict[str, str]] = {}
    header: list[str] = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == "id":
            header = cells
        elif header and re.fullmatch(r"e\d+[a-z]?", cells[0]) and len(cells) >= len(header):
            rows[cells[0]] = dict(zip(header, cells))
    return rows


def find_evidence(folder: Path) -> Path | None:
    ep_id = folder.resolve().parts[-3] if len(folder.resolve().parts) >= 3 else ""
    for parent in folder.resolve().parents:
        cand = parent / "working-space" / "episodes" / "evidences" / ep_id / "evidence.md"
        if cand.exists():
            return cand
        cand = parent / "episodes" / "evidences" / ep_id / "evidence.md"
        if cand.exists():
            return cand
    return None


def ffprobe_seconds(path: Path) -> float | None:
    if not shutil.which("ffprobe") or not path.exists():
        return None
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(out.stdout.strip())
    except ValueError:
        return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--evidence")
    args = ap.parse_args()
    folder = Path(args.folder)
    errors: list[str] = []
    warnings: list[str] = []

    def err(msg: str) -> None:
        errors.append(msg)

    try:
        data = json.loads(read(folder / "chapters.json"))
    except json.JSONDecodeError as exc:
        print(f"chapters.json does not parse: {exc}", file=sys.stderr)
        return 2
    script = read(folder / "script.vi.txt")
    trace = read(folder / "script-trace.md")
    plan = read(folder / "plan.md")
    ev_path = Path(args.evidence) if args.evidence else find_evidence(folder)
    if not ev_path:
        print("evidence.md not found; pass --evidence", file=sys.stderr)
        return 2
    ev = evidence_rows(read(ev_path))

    chapters = data.get("chapters", [])
    if len(chapters) != 1:
        err(f"chapters.json holds {len(chapters)} chapters, expected 1")
        print("\n".join(errors))
        return 1
    ch = chapters[0]
    lines = ch.get("lines", [])
    nn = re.search(r"section_(\d+)", folder.resolve().name)
    if nn and ch.get("id") != nn.group(1):
        err(f"chapter id {ch.get('id')} does not match folder {folder.name}")

    # sentences from the script
    paras = [TAG_RE.sub("", p) for p in script.splitlines() if p.strip()]
    sentences = [s for p in paras for s in SENTENCE_RE.split(p) if s.strip()]
    if len(sentences) != len(lines):
        err(f"script has {len(sentences)} sentences, chapters.json has {len(lines)} lines")
    for i, (s, l) in enumerate(zip(sentences, lines)):
        if " ".join(s.split()) != " ".join(l.get("vi", "").split()):
            err(f"{l.get('id')}: vi differs from script sentence {i + 1}")

    # trace rows and mp3 count
    trace_rows = re.findall(r"^\|\s*\d+\.\d+\s*\|", trace, re.M)
    if len(trace_rows) != len(lines):
        err(f"script-trace.md has {len(trace_rows)} rows for {len(lines)} sentences")
    trace_claims = set(re.findall(r"\bc\d{2}[a-z]?\b", trace))
    mp3s = sorted((folder / "voice-parts").glob("s_*.mp3"))
    if mp3s and len(mp3s) != len(lines):
        err(f"voice-parts has {len(mp3s)} s_*.mp3 for {len(lines)} lines")

    prev_desk: list[str] = []
    prev_start = -1.0
    stale_ids: list[str] = []
    total_end = 0.0
    for l in lines:
        lid = l.get("id", "?")
        a = l.get("audio", {})
        start, dur = a.get("start", 0.0), a.get("dur", 0.0)
        end = start + dur
        total_end = max(total_end, end)
        if start <= prev_start:
            err(f"{lid}: start {start} is not after the previous sentence")
        prev_start = start
        if a.get("stale"):
            stale_ids.append(lid)
        kind = l.get("kind")
        for cid in l.get("claims", []):
            if cid not in trace_claims and cid not in trace:
                err(f"{lid}: claim {cid} not in script-trace.md")
        for eid in l.get("evidence", []):
            if eid.split("@")[0] not in ev:
                err(f"{lid}: evidence {eid} not in evidence.md")

        # desk bookkeeping
        clear_ids = [c["evidence"] for c in l.get("clear", [])]
        land_ids = [x["evidence"] for x in l.get("lands", [])]
        expect = [e for e in prev_desk if e not in clear_ids] + [e for e in land_ids if e not in prev_desk]
        for c in clear_ids:
            if c not in prev_desk:
                err(f"{lid}: clears {c} which is not on the desk")
        if l.get("desk") != expect:
            err(f"{lid}: desk {l.get('desk')} != previous desk minus clear plus lands {expect}")
        desk = l.get("desk", [])
        for eid in l.get("evidence", []):
            if eid not in desk:
                err(f"{lid}: evidence {eid} is not on the desk")
        for x in l.get("lands", []):
            if x["at"] < start - 1e-6 or x["at"] > end:
                err(f"{lid}: {x['evidence']} lands at {x['at']} outside the sentence")
            row = ev.get(x["evidence"].split("@")[0], {})
            if row.get("đúng vật?") in LABELLED and not l.get("label"):
                err(f"{lid}: {x['evidence']} is {row['đúng vật?']} but the line has no label")
            if row.get("đọc được ở 9:16") == "chưa kiểm" and not any("9:16" in f for f in l.get("flags", [])):
                err(f"{lid}: {x['evidence']} is unchecked at 9:16 and the line has no 9:16 flag")
        if desk and l.get("density") != density_for(len(desk)):
            err(f"{lid}: density {l.get('density')} but {len(desk)} on desk ({density_for(len(desk))})")
        if not desk and l.get("density") != "thưa":
            err(f"{lid}: empty desk must be thưa")
        for f in ([l["focus"]] if isinstance(l.get("focus"), str) else l.get("focus") or []):
            if f not in desk:
                err(f"{lid}: focus {f} is not on the desk")
        prev_desk = desk

        # marks
        marks = l.get("marks", [])
        if kind == "transition" and marks:
            err(f"{lid}: transition carries a mark")
        landed_at = {x["evidence"]: x["at"] for x in l.get("lands", [])}
        for m in marks:
            want = "red" if kind == "opinion" else "black"
            if kind != "transition" and m.get("ink") != want:
                err(f"{lid}: {kind} mark is {m.get('ink')}, expected {want}")
            if m.get("evidence") not in desk:
                err(f"{lid}: mark on {m.get('evidence')} which is not on the desk")
            if not (start - 1e-6 <= m.get("start", -1) <= end):
                err(f"{lid}: mark start {m.get('start')} outside the sentence")
            if m.get("evidence") in landed_at and m["start"] < landed_at[m["evidence"]]:
                err(f"{lid}: mark on {m['evidence']} starts before it lands")
            if m.get("keyword") and m["keyword"] not in l.get("vi", ""):
                err(f"{lid}: keyword '{m['keyword']}' is not in the sentence")
            if m.get("type") == "circle" and ev.get(m.get("evidence", "").split("@")[0], {}).get("mục đích") == "chữ":
                for b in m.get("box") or []:
                    if len(b) == 4 and (b[2] - b[0] >= 0.30 or b[3] - b[1] <= 0.05):
                        warnings.append(f"warn: {lid}: circle on text picture {m['evidence']} with a wide or thin box {b}: it will cover neighbouring words; use highlight or underline (R6.2)")
                        break
            if m.get("timing") == "estimated" and "keyword_est" in m and m["start"] > m["keyword_est"] - 0.15 + 1e-6:
                err(f"{lid}: estimated mark starts later than keyword_est - 0.15 s")
        if kind == "opinion" and "theo mình" not in l.get("vi", "").lower():
            if not any("theo mình" in f for f in l.get("flags", [])):
                err(f"{lid}: opinion without 'theo mình' and no flag")

        # sfx
        pens = 0
        for s in l.get("sfx", []):
            if not isinstance(s, dict) or s.get("sound") not in SOUNDS or "at" not in s:
                err(f"{lid}: sfx entry {s!r} is not {{sound, at}} with sound in {sorted(SOUNDS)}")
                continue
            if not (start - 1e-6 <= s["at"] <= end):
                err(f"{lid}: sfx {s['sound']} at {s['at']} outside the sentence")
            pens += s["sound"] == "pen"
        if pens != len(marks):
            err(f"{lid}: {pens} pen sounds for {len(marks)} marks")

    # segments
    segs = ch.get("segments", [])
    ids = [l["id"] for l in lines]
    covered: list[str] = []
    for sg in segs:
        if sg["from"] not in ids or sg["to"] not in ids:
            err(f"segment {sg['from']}..{sg['to']} names an unknown sentence")
            continue
        i, j = ids.index(sg["from"]), ids.index(sg["to"])
        covered += ids[i : j + 1]
        if not 30 <= sg["dur"] <= 60:
            err(f"segment {sg['from']}..{sg['to']} lasts {sg['dur']} s, outside 30-60")
        if abs(lines[i]["audio"]["start"] - sg["start"]) > 0.02:
            err(f"segment {sg['from']}..{sg['to']} start {sg['start']} != first sentence start")
    if covered != ids:
        err("segments do not cover every sentence once, in order")

    # stale audio
    note = ch.get("timing_note", "")
    if stale_ids and not note:
        err(f"audio stale on {', '.join(stale_ids)} but chapter has no timing_note")
    if not stale_ids:
        vo = ffprobe_seconds(folder / "voice.mp3")
        if vo is not None and abs(vo - total_end) > 0.3:
            err(f"sum of sentences ends at {total_end:.2f} s, voice.mp3 lasts {vo:.2f} s")

    # plan.md agrees with the json
    for lid in ids:
        if not re.search(rf"^\|\s*{re.escape(lid)}\s*\|", plan, re.M):
            err(f"plan.md has no table row for {lid}")
    m = re.search(r"Câu có ảnh mới rơi xuống:\s*\*\*(\d+)/(\d+)\*\*", plan)
    landed = sum(1 for l in lines if l.get("lands"))
    if not m or int(m.group(1)) != landed or int(m.group(2)) != len(lines):
        err(f"plan.md picture coverage does not read {landed}/{len(lines)}")
    mk = re.search(r"Nét mực:\s*(\d+)", plan)
    nmarks = sum(len(l.get("marks", [])) for l in lines)
    if not mk or int(mk.group(1)) != nmarks:
        err(f"plan.md mark count does not read {nmarks}")
    for l in lines:
        for f in l.get("flags", []):
            if f.strip() and f"**{l['id']}**: {f}" not in plan:
                err(f"{l['id']}: flag missing from plan.md Cờ: {f[:50]}")

    if warnings:
        print("\n".join(warnings))
    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok: {len(lines)} sentences, {nmarks} marks, {landed} landing sentences")
    return 0


if __name__ == "__main__":
    sys.exit(main())
