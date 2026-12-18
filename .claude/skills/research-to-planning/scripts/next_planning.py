#!/usr/bin/env python3
"""Run by the agent. Versioning helper for phrase_NN_planning.md files.

  next_planning.py DIR            -> JSON: latest file, next file path, next free ID, old rows (id, story, status, link)
  next_planning.py DIR --check F  -> exit 1 if an old ID, or a filled Status/Link, in the latest file is missing from F
  next_planning.py DIR --check F --new-series
                                  -> for an independent phase/series: F must NOT carry old rows. Exit 1 if F reuses
                                     any ID already used in any earlier file, or repeats an ID inside itself
"""
import json, re, sys
from pathlib import Path

PAT = re.compile(r"^phrase_(\d+)_planning\.md$")
DEFAULT_STATUS = "⬜"


def files(d):
    out = []
    for p in d.glob("phrase_*_planning.md"):
        m = PAT.match(p.name)
        if m:
            out.append((int(m.group(1)), p))
    return sorted(out)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def rows(path):
    """Return [{story,status,link}] from the first table that has Status and Link columns."""
    result, cols = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            if cols and result:
                break
            continue
        c = cells(line)
        low = [x.lower() for x in c]
        if cols is None:
            if "status" in low and "link" in low:
                cols = {
                    "id": low.index("id") if "id" in low else None,
                    "status": low.index("status"),
                    "link": low.index("link"),
                    "story": next((i for i, x in enumerate(low) if "câu chuyện" in x or "story" in x), 2),
                }
            continue
        if set("".join(c)) <= set("-: "):
            continue
        if len(c) <= max(v for v in cols.values() if v is not None):
            continue
        result.append({
            "id": c[cols["id"]] if cols["id"] is not None else "",
            "story": c[cols["story"]].replace("*", "").strip(),
            "status": c[cols["status"]],
            "link": c[cols["link"]],
        })
    return result


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    d = Path(args[0])
    if not d.is_dir():
        print(f"error: {d} is not a folder", file=sys.stderr)
        return 2
    existing = files(d)
    if "--check" in args:
        new = Path(args[args.index("--check") + 1])
        existing = [(n, p) for n, p in existing if p.resolve() != new.resolve()]
        if not existing or not new.is_file():
            print("error: need an earlier planning file and an existing --check file", file=sys.stderr)
            return 2
        if "--new-series" in args:
            used = {r["id"] for _, p in existing for r in rows(p) if r["id"]}
            ids = [r["id"] for r in rows(new) if r["id"]]
            clash = sorted({i for i in ids if i in used})
            dup = sorted({i for i in ids if ids.count(i) > 1})
            if clash or dup:
                print(json.dumps({"reused_ids": clash, "duplicate_ids": dup}, ensure_ascii=False, indent=2))
                return 1
            print(f"ok: {len(ids)} new IDs, none reused from earlier files")
            return 0
        text = new.read_text(encoding="utf-8")
        lost = []
        for r in rows(existing[-1][1]):
            filled = r["link"] or not r["status"].startswith(DEFAULT_STATUS)
            if r["id"]:
                gone = r["id"] not in text
            else:
                gone = filled and r["story"][:25] not in text.replace("*", "")
            if gone:
                lost.append(r)
        if lost:
            print(json.dumps({"missing_filled_rows": lost}, ensure_ascii=False, indent=2))
            return 1
        print("ok: every old ID and every filled Status or Link is present")
        return 0
    n = existing[-1][0] + 1 if existing else 1
    old = rows(existing[-1][1]) if existing else []
    nums, prefix = [], "PS"
    # next free ID counts every earlier file, so IDs are never reused across phases
    for _, p in existing:
        for r in rows(p):
            m = re.match(r"^([A-Za-z]+)-(\d+)$", r["id"])
            if m:
                prefix = m.group(1)
                nums.append(int(m.group(2)))
    print(json.dumps({
        "next_id": f"{prefix}-{max(nums, default=0) + 1:02d}",
        "latest": str(existing[-1][1]) if existing else None,
        "next": str(d / f"phrase_{n:02d}_planning.md"),
        "rows": old,
    }, ensure_ascii=False, indent=2))
    return 0


sys.exit(main())
