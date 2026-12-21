#!/usr/bin/env python3
"""Danh sách bước của giai đoạn 1 theo phạm vi chạy.

  steps_for_scope.py full names     -> các bước của chạy đầy đủ (bỏ bước chỉ dùng ở review)
  steps_for_scope.py review names   -> các bước của chế độ review (evidence và kịch bản), theo thứ tự
  steps_for_scope.py review groups  -> như trên, nhóm theo nhánh, ngăn cách bằng '|' (dây chuyền làm lại chỉ chạy trong một nhánh)
  steps_for_scope.py review skipped -> các bước của chạy đầy đủ KHÔNG thuộc review (được coi là đã xong)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def compute(scope, what):
    with open(os.path.join(HERE, "stages.json"), encoding="utf-8") as f:
        steps = json.load(f)["1"]["steps"]
    if scope == "full":
        names = [s["name"] for s in steps if not s.get("review_only")]
        return " ".join(names)
    rev = [s for s in steps if s.get("review_track")]
    if what == "names":
        return " ".join(s["name"] for s in rev)
    if what == "skipped":
        return " ".join(s["name"] for s in steps if not s.get("review_track") and not s.get("review_only"))
    groups = []
    for t in dict.fromkeys(s["review_track"] for s in rev):
        groups.append(" ".join(s["name"] for s in rev if s["review_track"] == t))
    return "|".join(groups)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("full", "review") or sys.argv[2] not in ("names", "groups", "skipped"):
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    print(compute(sys.argv[1], sys.argv[2]))
