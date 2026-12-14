#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Check that an episode outline states every chapter's readiness consistently.

The agent runs this before it reports an outline review done:

  uv run check_outline.py <outline.md> [--research R.md] [--evidence E.md] [--all-ready]

Checks: the readiness table (header with Chương and Trạng thái, placed after
the last chapter section) has a row per
`## Chương N` heading; every status is one of the three allowed values; each
chapter's `> **Trạng thái: ...**` line matches its table row; claim ids (c01,
c17b) and evidence ids (e05, e32b) named in the outline exist in the research
and evidence files. Research and evidence default to the episode's paths under
working-space/. --all-ready also fails on `chưa sẵn sàng`.

Exit 0 when clean, 1 with one error per line, 2 when a file is unreadable.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

STATUSES = {"sẵn sàng", "sẵn sàng, có giới hạn", "chưa sẵn sàng"}
CHAPTER = re.compile(r"^##\s+Chương\s+(\d+)\b", re.MULTILINE)
LINE_STATUS = re.compile(r"^>\s*\*\*Trạng thái:\s*(.+?)\*\*", re.MULTILINE)
CLAIM_ID = re.compile(r"\bc\d{2}[a-z]?\b")
EVIDENCE_ID = re.compile(r"\be\d{2}[a-z]?\b")


def norm(value: str) -> str:
    return " ".join(value.lower().replace("*", "").split()).rstrip(".")


def cells(line: str) -> list[str]:
    text = line.strip()
    if not text.startswith("|"):
        return []
    return [part.strip() for part in text.strip("|").split("|")]


def is_rule(row: list[str]) -> bool:
    return bool(row) and all(p.replace(":", "").strip("-") == "" and "-" in p for p in row)


def last_readiness_table(lines: list[str]) -> tuple[list[tuple[str, str]], int] | None:
    found = None
    for index, line in enumerate(lines):
        header = [norm(c) for c in cells(line)]
        if len(header) >= 2 and header[0] == "chương" and header[1] == "trạng thái":
            rows = []
            for follow in lines[index + 1 :]:
                row = cells(follow)
                if not row:
                    break
                if not is_rule(row) and len(row) >= 2:
                    rows.append((row[0], row[1]))
            found = (rows, index)
    return found


def chapter_number(text: str) -> str | None:
    match = re.search(r"\d+", text)
    return match.group(0) if match else None


def default_paths(outline: Path) -> tuple[Path, Path]:
    episode = outline.resolve().parent
    root = episode.parent.parent.parent
    return (
        root / "channel_planning" / "deep-research" / f"{episode.name}.md",
        root / "episodes" / "evidences" / episode.name / "evidence.md",
    )


def claim_ids(research: str) -> set[str]:
    return {m.group(1) for m in re.finditer(r"^\|\s*(c\d{2}[a-z]?)\s*\|", research, re.MULTILINE)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check an outline's chapter readiness.")
    parser.add_argument("outline", type=Path)
    parser.add_argument("--research", type=Path)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--all-ready", action="store_true")
    try:
        args = parser.parse_args(argv[1:])
    except SystemExit as exit_status:
        return int(exit_status.code or 0)

    research_path, evidence_path = default_paths(args.outline)
    research_path = args.research or research_path
    evidence_path = args.evidence or evidence_path
    try:
        text = args.outline.read_text(encoding="utf-8")
    except OSError as error:
        print(f"unreadable: {error.strerror or error}")
        return 2

    errors: list[str] = []
    chapters = CHAPTER.findall(text)
    if not chapters:
        errors.append("no `## Chương N` headings")

    all_lines = text.splitlines()
    found_table = last_readiness_table(all_lines)
    status_of: dict[str, str] = {}
    if found_table is None:
        errors.append("no readiness table: header needs Chương and Trạng thái")
    else:
        table, table_line = found_table
        last_chapter_line = max(
            (i for i, l in enumerate(all_lines) if CHAPTER.match(l)), default=-1
        )
        if table_line < last_chapter_line:
            errors.append("readiness table must come after the last chapter section (the writer reads it at the end)")
        for name, status in table:
            number = chapter_number(name)
            value = norm(status)
            if number is None:
                errors.append(f"table row {name!r}: no chapter number")
                continue
            status_of[number] = value
            if value not in STATUSES:
                errors.append(f"chapter {number}: status {status!r} is not one of {sorted(STATUSES)}")
            elif value == "chưa sẵn sàng" and args.all_ready:
                errors.append(f"chapter {number}: chưa sẵn sàng")
        for number in chapters:
            if number not in status_of:
                errors.append(f"chapter {number}: no row in the readiness table")

    sections = re.split(r"(?m)^##\s+Chương\s+", text)[1:]
    for section in sections:
        number = chapter_number(section.split("\n", 1)[0])
        match = LINE_STATUS.search(section.split("\n## ", 1)[0])
        if number is None:
            continue
        if not match:
            errors.append(f"chapter {number}: no `> **Trạng thái: ...**` line under its heading")
        elif number in status_of and norm(match.group(1)) != status_of[number]:
            errors.append(
                f"chapter {number}: heading line says {norm(match.group(1))!r}, table says {status_of[number]!r}"
            )

    if "gần sẵn sàng" in text.lower():
        errors.append("`gần sẵn sàng` is not a status")

    try:
        known = claim_ids(research_path.read_text(encoding="utf-8"))
        for claim in sorted(set(CLAIM_ID.findall(text)) - known):
            errors.append(f"claim {claim} is in the outline but not in {research_path.name}")
    except OSError as error:
        errors.append(f"research unreadable ({research_path}): {error.strerror or error}")
    try:
        evidence = evidence_path.read_text(encoding="utf-8")
        for item in sorted(set(EVIDENCE_ID.findall(text))):
            if not re.search(rf"\b{item}\b", evidence):
                errors.append(f"evidence {item} is in the outline but not in {evidence_path.name}")
    except OSError as error:
        errors.append(f"evidence unreadable ({evidence_path}): {error.strerror or error}")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok: {len(chapters)} chapters, statuses consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
