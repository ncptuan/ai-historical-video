#!/usr/bin/env python3
"""Cổng "giai đoạn 1 đã sẵn sàng sang giai đoạn 2 (gen audio) chưa?". Chạy cuối workflow, không dùng Claude.

  check_stage1_ready.py <ID> --status status.json --steps "a b c" [--out FILE]

Kiểm (mỗi mục ✅ đạt, ❌ chặn, ⚠ cảnh báo):
  1. mọi bước của phạm vi chạy đã xong trong status.json
  2. không còn owner-review.md chưa áp dụng
  3. research qua check_research.py; evidence qua check_evidence.py
  4. mỗi chương: review.md vòng cuối có Tổng >= 8 và Hỏng hiểu mở = 0 (ngưỡng của skill viewer-review)
  5. mỗi chương: script-check.md vòng cuối có verdict "đủ điều kiện G1"
  6. kịch bản đọc được cho gen audio (check_voice_ready.py: không lỗi cứng) và mọi tên riêng có phiên âm (bảng chung + scenario/<ID>/pronounce.json)
  7. gaps.md: số khoảng trống còn mở (cảnh báo, không chặn)
Thoát 0 sẵn sàng, 1 chưa. Ghi báo cáo vào --out.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def table_rows(text):
    """Các bảng markdown: danh sách (header, [hàng]) với ô đã tách."""
    tables, cur = [], None
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cur is None:
                cur = {"head": cells, "rows": [], "sep": False}
            elif not cur["sep"] and all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                cur["sep"] = True
            else:
                cur["rows"].append(cells)
        else:
            if cur:
                tables.append(cur)
            cur = None
    if cur:
        tables.append(cur)
    return tables


def last_round(text, must_have):
    for t in table_rows(text):
        if all(c in t["head"] for c in must_have) and t["rows"]:
            row = t["rows"][-1]
            return {h: (row[i] if i < len(row) else "") for i, h in enumerate(t["head"])}
    return None


def num(s):
    m = re.search(r"\d+(?:[.,]\d+)?", s or "")
    return float(m.group(0).replace(",", ".")) if m else None


def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip().splitlines()[-1:] or [""]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--status", required=True)
    ap.add_argument("--steps", required=True)
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="")
    a = ap.parse_args(argv)
    ep, root = a.episode, a.root
    scen = os.path.join(root, "working-space/episodes/scenario", ep)
    items = []   # (mức, nội dung); mức: ok | block | warn

    def add(level, text):
        items.append((level, text))

    st = json.load(open(a.status, encoding="utf-8"))
    done = st["stages"]["1"]["steps"]
    todo = [s for s in a.steps.split() if not done.get(s, {}).get("done")]
    add("block" if todo else "ok", "các bước đã xong" if not todo else "bước chưa xong: " + ", ".join(todo))

    pend = os.path.join(scen, "owner-review.md")
    add("block" if os.path.exists(pend) else "ok", "owner-review.md đã được áp dụng" if not os.path.exists(pend) else "còn owner-review.md chưa áp dụng")

    rs = os.path.join(root, f"working-space/channel_planning/deep-research/{ep}.md")
    if os.path.exists(rs):
        rc, last = run([sys.executable, os.path.join(root, ".agents/skills/channel-slate-research/scripts/check_research.py"), rs], root)
        add("ok" if rc == 0 else "block", f"research: {last[0][:120]}")
    else:
        add("block", f"thiếu {rs}")
    ev = os.path.join(root, f"working-space/episodes/evidences/{ep}/evidence.md")
    if os.path.exists(ev):
        rc, last = run([sys.executable, os.path.join(root, ".agents/skills/channel-slate-evidence/scripts/check_evidence.py"), ev], root)
        add("ok" if rc == 0 else "block", f"evidence: {last[0][:120]}")
    else:
        add("block", f"thiếu {ev}")

    secs = sorted(glob.glob(os.path.join(scen, "script", "section_*")))
    if not secs:
        add("block", "không có chương nào (script/section_*)")
    for sd in secs:
        n = os.path.basename(sd)
        rp = os.path.join(sd, "evaluation/review.md")
        if not os.path.exists(rp):
            add("block", f"{n}: thiếu evaluation/review.md")
        else:
            r = last_round(open(rp, encoding="utf-8").read(), ["Tổng", "Hỏng hiểu mở"])
            if not r:
                add("block", f"{n}: review.md không đọc được bảng lịch sử")
            else:
                tot, bad = num(r.get("Tổng")), num(r.get("Hỏng hiểu mở"))
                good = tot is not None and bad is not None and tot >= 8 and bad == 0
                add("ok" if good else "block", f"{n} review người xem: Tổng {r.get('Tổng')}, Hỏng hiểu mở {r.get('Hỏng hiểu mở')}, Cứng mở {r.get('Cứng mở')}" + ("" if good else " (cần Tổng >= 8 và Hỏng hiểu mở = 0)"))
        cp = os.path.join(sd, "evaluation/script-check.md")
        if not os.path.exists(cp):
            add("block", f"{n}: thiếu evaluation/script-check.md")
        else:
            r = last_round(open(cp, encoding="utf-8").read(), ["Verdict", "Bịa"])
            v = (r or {}).get("Verdict", "")
            good = bool(r) and "đủ điều kiện g1" in v.lower()
            add("ok" if good else "block", f"{n} kiểm trung thực: verdict \"{v or 'không đọc được'}\"" + ("" if good else " (cần \"đủ điều kiện G1\")"))

    sys.path.insert(0, HERE)
    import check_voice_ready as cvr
    errs, warns, _ = cvr.check(root, ep)
    names = [w for w in warns if "bảng phiên âm" in w]
    add("ok" if not errs else "block", f"kịch bản cho gen audio: {len(errs)} lỗi cứng" + ("" if not errs else " (xem voice-ready.md)"))
    if names:
        add("block", f"phiên âm: {len(names)} tên chưa có trong bảng (bước `pronounce` phải thêm): " + "; ".join(n.split('"')[1] for n in names[:8]) + (" ..." if len(names) > 8 else ""))
    else:
        add("ok", "phiên âm: mọi tên riêng trong kịch bản đã có trong bảng")
    other = len(warns) - len(names)
    if other:
        add("warn", f"{other} cảnh báo khác về kịch bản (câu dài...), xem voice-ready.md")

    gp = os.path.join(scen, "gaps.md")
    if os.path.exists(gp):
        text = open(gp, encoding="utf-8").read()
        rows = [t for tb in table_rows(text) for t in tb["rows"]]
        closed = sum(1 for r in rows if any("đã đóng" in c.lower() for c in r))
        add("warn", f"gaps.md: {len(rows) - closed} dòng khoảng trống (chưa đánh dấu 'đã đóng'), chủ kênh nên đọc")

    blocked = [t for l, t in items if l == "block"]
    icon = {"ok": "✅", "block": "❌", "warn": "⚠️"}
    md = [f"# Sẵn sàng sang giai đoạn 2 (gen audio): {ep}", "",
          f"**Kết luận: {'CHƯA SẴN SÀNG' if blocked else 'SẴN SÀNG'}**" + (f" ({len(blocked)} mục chặn)" if blocked else ""), ""]
    md += [f"- {icon[l]} {t}" for l, t in items]
    if blocked:
        md += ["", "Cách xử lý: ghi ý kiến vào `owner-review.md` (mục evidence hoặc script) rồi chạy lại workflow Stage 1 review."]
    out = "\n".join(md)
    if a.out:
        os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(out + "\n")
    print(out)
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
