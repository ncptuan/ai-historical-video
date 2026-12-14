#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Check a slate research file's claims table.

The agent runs this on the research file before it reports the run done:

  uv run check_research.py <research.md>

Exit 0 when the claims table has the channel columns, every row's label is
in the channel set, and every source cell has text. Exit 1 with one error
per line otherwise. Exit 2 when the path is missing or unreadable.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

LABELS = {
    "chắc chắn",
    "theo hãng",
    "tranh cãi",
    "truyền thuyết",
    "chưa kiểm chứng",
    "ý kiến",
}

REQUIRED = ("id", "claim", "nhãn", "nguồn", "trích dẫn gốc")
EMPTY = {"", "-", "—", "n/a", "na"}


def cells(line: str) -> list[str]:
    text = line.strip()
    if not text.startswith("|"):
        return []
    return [part.strip() for part in text.strip("|").split("|")]


def is_rule(row: list[str]) -> bool:
    if not row:
        return False
    return all(part.replace(":", "").strip("-") == "" and "-" in part for part in row)


def norm(value: str) -> str:
    return " ".join(value.lower().split())


def find_claims(lines: list[str]) -> tuple[list[str], list[list[str]]] | None:
    """The claims table is the one whose header names both a label and a quotation."""
    index = 0
    while index < len(lines):
        header = cells(lines[index])
        folded = [norm(cell) for cell in header]
        if "nhãn" in folded and any("trích" in cell for cell in folded):
            rows: list[list[str]] = []
            cursor = index + 1
            while cursor < len(lines):
                row = cells(lines[cursor])
                if not row:
                    break
                if not is_rule(row):
                    rows.append(row)
                cursor += 1
            return header, rows
        index += 1
    return None


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check a slate research file's claims table.")
    parser.add_argument("research_file", type=Path)
    try:
        args = parser.parse_args(argv[1:])
    except SystemExit as exit_status:
        return int(exit_status.code or 0)
    path = args.research_file
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        print(f"unreadable: {error.strerror or error}")
        return 2

    found = find_claims(lines)
    if found is None:
        print("no claims table: header needs nhãn and trích dẫn")
        return 1
    header, rows = found
    folded = [norm(cell) for cell in header]
    errors: list[str] = []
    missing = [name for name in REQUIRED if name not in folded]
    if missing:
        errors.append("missing columns: " + ", ".join(missing))
    positions = {name: folded.index(name) for name in REQUIRED if name in folded}

    for number, row in enumerate(rows, start=1):
        def take(name: str) -> str:
            slot = positions.get(name)
            if slot is None or slot >= len(row):
                return ""
            return row[slot].strip()

        claim_id = take("id") or f"row {number}"
        if "id" in positions and not take("id"):
            errors.append(f"{claim_id}: id is empty")
        if "claim" in positions and not take("claim"):
            errors.append(f"{claim_id}: claim is empty")
        if "nhãn" in positions:
            label = take("nhãn")
            if label not in LABELS:
                errors.append(f"{claim_id}: label {label!r} is outside the channel set")
        if "nguồn" in positions and norm(take("nguồn")) in EMPTY:
            errors.append(f"{claim_id}: source is empty")

    if not rows:
        errors.append("claims table has no rows")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok: {len(rows)} claims")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
