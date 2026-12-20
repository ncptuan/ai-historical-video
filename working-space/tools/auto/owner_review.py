#!/usr/bin/env python3
"""Đọc file review của chủ kênh (owner-review.md) và cho biết bước nào phải làm lại, với chỉ dẫn gì.

Định dạng: mỗi mục là một tiêu đề `## <tên bước>` rồi chữ tự do. Tên bước: research, research-review, evidence,
evidence-review, outline, outline-review, write, viewer-review, honesty-check, apply-review. Mục `## chung` áp cho mọi bước chạy lại.
Mục trống (chỉ có chú thích <!-- -->) bị bỏ qua. Tên mục lạ -> lỗi (mã 2), để không bỏ sót ý của chủ kênh.

  owner_review.py plan FILE --steps "a b c"   in JSON: {"first": bước sớm nhất, "redo": [các bước từ đó trở đi], "notes": {bước: chỉ dẫn}}
  Tuỳ chọn: --groups "a b|c d" (dây chuyền chỉ chạy trong từng nhóm), --ignore "x y" (bỏ qua mục), --alias write=script
  owner_review.py note FILE STEP --steps "..."  in chỉ dẫn cho bước (kèm mục chung; bước chỉ chạy lại theo dây chuyền có câu mặc định)
Mã thoát: 0 có việc; 3 file không có mục nào có nội dung; 2 lỗi.
"""
import argparse
import json
import re
import sys

GENERAL = {"chung", "general"}
CASCADE_NOTE = ("Các bước trước đó vừa được sửa theo review của chủ kênh. Đọc phần đã đổi (git diff, decision-log.md) "
                "và cập nhật phần của bước này cho khớp với bản mới; giữ nguyên những gì không bị ảnh hưởng.")


def parse(text, steps, ignore=(), alias=None):
    alias = alias or {}
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    sections, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^#{2,3}\s+(\S+)\s*$", line)
        if m:
            cur = alias.get(m.group(1).strip().lower(), m.group(1).strip().lower())
            sections.setdefault(cur, [])
        elif cur is not None:
            sections[cur].append(line)
    out = {k: "\n".join(v).strip() for k, v in sections.items()}
    unknown = [k for k, v in out.items() if v and k not in steps and k not in GENERAL and k not in ignore]
    if unknown:
        raise ValueError("mục không phải tên bước: " + ", ".join(unknown) + ". Tên hợp lệ: " + ", ".join(steps) + ", chung")
    return {k: v for k, v in out.items() if v}


def plan(text, steps, groups=None, ignore=(), alias=None):
    sec = parse(text, steps, ignore, alias)
    general = next((sec[g] for g in GENERAL if g in sec), "")
    groups = groups or [steps]
    redo_set = set()
    for g in groups:
        ment = [s for s in g if s in sec]
        if ment:
            redo_set.update(g[g.index(ment[0]):])
    redo = [s for s in steps if s in redo_set]
    if not redo:
        return None
    notes = {}
    for s in redo:
        own = sec.get(s, "")
        parts = [p for p in (own or CASCADE_NOTE, general) if p]
        notes[s] = "\n\n".join(parts)
    ignored = [k for k in sec if k in ignore]
    return {"first": redo[0], "redo": redo, "notes": notes, "ignored": ignored}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "note"])
    ap.add_argument("file")
    ap.add_argument("step", nargs="?")
    ap.add_argument("--steps", required=True)
    ap.add_argument("--groups", default="", help="nhóm bước, ngăn cách bằng |, ví dụ 'a b|c d'")
    ap.add_argument("--ignore", default="", help="tên mục bị bỏ qua (đã xong, không áp dụng ở chế độ này)")
    ap.add_argument("--alias", default="", help="đổi tên mục, ví dụ write=script")
    a = ap.parse_args(argv)
    steps = a.steps.split()
    groups = [g.split() for g in a.groups.split("|")] if a.groups else None
    alias = dict(x.split("=", 1) for x in a.alias.split() if "=" in x)
    try:
        with open(a.file, encoding="utf-8") as f:
            p = plan(f.read(), steps, groups, a.ignore.split(), alias)
    except (OSError, ValueError) as e:
        print(str(e), file=sys.stderr)
        return 2
    if p is None:
        return 3
    if a.cmd == "plan":
        print(json.dumps(p, ensure_ascii=False))
    else:
        print(p["notes"].get(a.step, ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
