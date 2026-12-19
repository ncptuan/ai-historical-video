#!/usr/bin/env python3
"""Đổi cột Status của một tập trong bảng planning (markdown).

Dùng: set_status.py FILE.md PS-03 "✍️ có kịch bản"
Chỉ đổi đúng ô Status của dòng có ID khớp; các ô khác giữ nguyên. Mã thoát 2 nếu không thấy ID.
"""
import re
import sys


def set_status(text, episode, new_status):
    lines = text.split("\n")
    col = None
    for i, ln in enumerate(lines):
        if not ln.lstrip().startswith("|"):
            col = None
            continue
        cells = [c.strip().strip("`*").strip().lower() for c in ln.strip().strip("|").split("|")]
        if "id" in cells and "status" in cells:
            col = (cells.index("id"), cells.index("status"))
            continue
        if col is None or re.fullmatch(r"[\s|:\-]+", ln):
            continue
        parts = ln.strip().strip("|").split("|")
        if len(parts) > max(col) and parts[col[0]].strip().strip("`*").strip() == episode:
            parts[col[1]] = f" {new_status} "
            indent = ln[: len(ln) - len(ln.lstrip())]
            lines[i] = indent + "|" + "|".join(parts) + "|"
            return "\n".join(lines)
    raise KeyError(episode)


def main(argv):
    if len(argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    path, episode, new = argv[1:]
    with open(path, encoding="utf-8") as f:
        text = f.read()
    try:
        out = set_status(text, episode, new)
    except KeyError:
        print(f"x  Không thấy {episode} trong {path}", file=sys.stderr)
        return 2
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
