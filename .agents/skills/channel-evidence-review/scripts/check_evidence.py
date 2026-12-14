#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Check an episode evidence.md table.

The agent runs this on the evidence file before it reports the run done:

  uv run check_evidence.py <evidence.md>

Exit 0 when every evidence table has the channel columns, each purpose is
ảnh or chữ, a chữ row has a pick sentence, the risk is one of the three
levels, and each file sits beside the markdown. Exit 1 with one error per
line otherwise. Exit 2 when the path is missing or unreadable.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REQUIRED = (
    "id",
    "file",
    "loại",
    "mục đích",
    "câu cần pick",
    "ref",
    "rủi ro",
    "đọc được ở 9:16",
    "claim",
    "ghi chú",
)
PURPOSES = {"ảnh", "chữ", "dùng làm ảnh", "dùng làm chữ"}
TEXT_PURPOSES = {"chữ", "dùng làm chữ"}
RISKS = {"thấp", "trung bình", "cao"}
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


def tables(lines: list[str]) -> list[tuple[list[str], list[list[str]]]]:
    """Every markdown table whose header names a purpose column."""
    found: list[tuple[list[str], list[list[str]]]] = []
    index = 0
    while index < len(lines):
        header = cells(lines[index])
        folded = [norm(cell) for cell in header]
        if "mục đích" in folded:
            rows: list[list[str]] = []
            cursor = index + 1
            while cursor < len(lines):
                row = cells(lines[cursor])
                if not row:
                    break
                if not is_rule(row):
                    rows.append(row)
                cursor += 1
            found.append((header, rows))
            index = cursor
            continue
        index += 1
    return found


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check an episode evidence.md table.")
    parser.add_argument("evidence_file", type=Path)
    try:
        args = parser.parse_args(argv[1:])
    except SystemExit as exit_status:
        return int(exit_status.code or 0)
    path = args.evidence_file
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        print(f"unreadable: {error.strerror or error}")
        return 2

    found = tables(lines)
    if not found:
        print("no evidence table: header needs mục đích")
        return 1

    errors: list[str] = []
    seen: set[str] = set()
    count = 0
    folder = path.parent
    for header, rows in found:
        folded = [norm(cell) for cell in header]
        missing = [name for name in REQUIRED if name not in folded]
        if missing:
            errors.append("missing columns: " + ", ".join(missing))
            continue
        positions = {name: folded.index(name) for name in REQUIRED}

        def take(row: list[str], name: str) -> str:
            slot = positions[name]
            if slot >= len(row):
                return ""
            return row[slot].strip()

        for number, row in enumerate(rows, start=1):
            count += 1
            row_id = take(row, "id") or f"row {number}"
            if norm(take(row, "id")) in EMPTY:
                errors.append(f"{row_id}: id is empty")
            elif row_id in seen:
                errors.append(f"{row_id}: id is repeated")
            else:
                seen.add(row_id)

            purpose = take(row, "mục đích")
            if purpose not in PURPOSES:
                errors.append(f"{row_id}: purpose {purpose!r} is not ảnh or chữ")
            if purpose in TEXT_PURPOSES and norm(take(row, "câu cần pick")) in EMPTY:
                errors.append(f"{row_id}: a chữ row needs a pick sentence")

            if norm(take(row, "loại")) in EMPTY:
                errors.append(f"{row_id}: loại is empty")
            if norm(take(row, "ref")) in EMPTY:
                errors.append(f"{row_id}: ref is empty")
            if take(row, "rủi ro") not in RISKS:
                errors.append(f"{row_id}: risk {take(row, 'rủi ro')!r} is outside thấp / trung bình / cao")

            readable = norm(take(row, "đọc được ở 9:16"))
            if readable.startswith("có") or readable.startswith("chưa kiểm"):
                pass
            elif readable == "không cần" and purpose not in TEXT_PURPOSES:
                pass
            else:
                errors.append(f"{row_id}: đọc được ở 9:16 is {take(row, 'đọc được ở 9:16')!r}")

            filename = take(row, "file")
            if norm(filename) in EMPTY:
                errors.append(f"{row_id}: file is empty")
            elif not (folder / filename).is_file():
                errors.append(f"{row_id}: file not beside the markdown: {filename}")

        if not rows:
            errors.append("evidence table has no rows")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok: {count} images")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
