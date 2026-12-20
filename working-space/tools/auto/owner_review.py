#!/usr/bin/env python3
"""Đọc file review của chủ kênh (owner-review.md) và cho biết bước nào phải làm lại, với chỉ dẫn gì.

Định dạng: mỗi mục là một tiêu đề `## <tên bước>` rồi chữ tự do. Tên bước: research, research-review, evidence,
evidence-review, outline, outline-review, write, viewer-review, honesty-check, apply-review. Mục `## chung` áp cho mọi bước chạy lại.
Mục trống (chỉ có chú thích <!-- -->) bị bỏ qua. Tên mục lạ -> lỗi (mã 2), để không bỏ sót ý của chủ kênh.

  owner_review.py plan FILE --steps "a b c"   in JSON: {"first": bước sớm nhất, "redo": [các bước từ đó trở đi], "notes": {bước: chỉ dẫn}}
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


def parse(text, steps):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    sections, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^#{2,3}\s+(\S+)\s*$", line)
        if m:
            cur = m.group(1).strip().lower()
            sections.setdefault(cur, [])
        elif cur is not None:
            sections[cur].append(line)
    out = {k: "\n".join(v).strip() for k, v in sections.items()}
    unknown = [k for k, v in out.items() if v and k not in steps and k not in GENERAL]
    if unknown:
        raise ValueError("mục không phải tên bước: " + ", ".join(unknown) + ". Tên hợp lệ: " + ", ".join(steps) + ", chung")
    return {k: v for k, v in out.items() if v}


def plan(text, steps):
    sec = parse(text, steps)
    general = next((sec[g] for g in GENERAL if g in sec), "")
    mentioned = [s for s in steps if s in sec]
    if not mentioned:
        return None
    first = steps.index(mentioned[0])
    redo = steps[first:]
    notes = {}
    for s in redo:
        own = sec.get(s, "")
        parts = [p for p in (own or CASCADE_NOTE, general) if p]
        notes[s] = "\n\n".join(parts)
    return {"first": steps[first], "redo": redo, "notes": notes}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "note"])
    ap.add_argument("file")
    ap.add_argument("step", nargs="?")
    ap.add_argument("--steps", required=True)
    a = ap.parse_args(argv)
    steps = a.steps.split()
    try:
        with open(a.file, encoding="utf-8") as f:
            p = plan(f.read(), steps)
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
