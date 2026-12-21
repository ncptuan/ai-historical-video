#!/usr/bin/env python3
"""Kiểm tra kịch bản đã sẵn sàng để gen audio (giai đoạn 2) và ghi báo cáo.

  check_voice_ready.py <ID> [--out FILE]

Đọc working-space/episodes/scenario/<ID>/script/section_*/script.vi.txt. KHÔNG sửa kịch bản.
Lỗi cứng (thoát 1): thiếu file/rỗng, dòng không đúng dạng `Narrator: [tag] câu`, còn dấu TODO/???/XXX, chữ số Ả Rập trong lời đọc.
Cảnh báo (thoát 0): tên riêng/từ nước ngoài chưa có trong working-space/tools/voice/pronounce.json (TTS có thể đọc sai), câu quá dài (> 300 ký tự).
"""
import argparse
import glob
import json
import os
import re
import sys

LINE = re.compile(r"^Narrator:\s*\[([a-z ]{1,30})\]\s*(\S.*)$")
MARK = re.compile(r"\b(TODO|XXX|FIXME)\b|\?\?\?|\[\?\]")
TAG = re.compile(r"\[[^\]\n]{1,40}\]\s*")
# từ viết hoa giữa câu, chỉ gồm chữ Latin không dấu (tên nước ngoài, viết tắt) hoặc có dấu lạ của tiếng Đức/Pháp
FOREIGN = re.compile(r"\b(?:[A-Z][a-z]*[A-Z]*[a-z]*|[A-Z]{2,})\b|\b\w*[äöüßéèêçñ]\w*\b")
VI_DIAC = re.compile(r"[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)


def load_pron(root, ep):
    """Bảng chung cộng bảng riêng của tập (scenario/<ID>/pronounce.json), giống render_voice.py."""
    with open(os.path.join(root, "working-space/tools/voice/pronounce.json"), encoding="utf-8") as f:
        table = json.load(f)
    pe = os.path.join(root, "working-space/episodes/scenario", ep, "pronounce.json")
    if os.path.exists(pe):
        with open(pe, encoding="utf-8") as f:
            table.update(json.load(f))
    return table


def covered(word, pron):
    w = word.lower()
    return any(w in k.lower() for k in pron)


def check(root, ep):
    base = os.path.join(root, "working-space/episodes/scenario", ep, "script")
    files = sorted(glob.glob(os.path.join(base, "section_*", "script.vi.txt")))
    errs, warns, rows = [], [], []
    if not files:
        return [f"không có script.vi.txt nào trong {base}"], [], []
    pron = load_pron(root, ep)
    for f in files:
        sec = os.path.basename(os.path.dirname(f))
        text = open(f, encoding="utf-8").read()
        lines = [l for l in text.splitlines() if l.strip()]
        if not lines:
            errs.append(f"{sec}: file rỗng")
            continue
        chars = 0
        for i, l in enumerate(lines, 1):
            m = LINE.match(l)
            if not m:
                errs.append(f"{sec} dòng {i}: không đúng dạng `Narrator: [tag] câu`: {l[:60]}")
                continue
            body = m.group(2)
            chars += len(body)
            if MARK.search(l):
                errs.append(f"{sec} dòng {i}: còn dấu chưa xong (TODO/???)")
            if re.search(r"\d", body):
                errs.append(f"{sec} dòng {i}: có chữ số Ả Rập (kịch bản đọc cần viết bằng chữ): {re.search(r'.{0,15}\d.{0,15}', body).group(0)}")
            for sent in re.split(r"(?<=[.!?])\s+", body):
                if len(sent) > 300:
                    warns.append(f"{sec} dòng {i}: có câu dài {len(sent)} ký tự (> 300), Vbee sẽ cắt tại dấu câu")
            cleaned = TAG.sub("", body)
            for mm in re.finditer(r"\w[\w'’-]*", cleaned):
                w = mm.group(0)
                before = cleaned[:mm.start()].rstrip()
                if not w[0].isupper() or not before or before[-1] in ".!?:\"“”":
                    continue   # đầu câu: viết hoa vì ngữ pháp, không phải tên riêng
                if VI_DIAC.search(w) and not re.search(r"[äöüßçñ]", w):
                    continue   # tiếng Việt viết hoa có dấu
                if not covered(w, pron):
                    warns.append(f"{sec}: \"{w}\" chưa có trong bảng phiên âm (pronounce.json)")
        rows.append((sec, len(lines), chars))
    warns = list(dict.fromkeys(warns))
    return errs, warns, rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--root", default=".")
    ap.add_argument("--out", default="")
    a = ap.parse_args(argv)
    errs, warns, rows = check(a.root, a.episode)
    md = [f"# Sẵn sàng gen audio: {a.episode}", "",
          f"Kết quả: **{'CHƯA SẴN SÀNG' if errs else 'sẵn sàng'}** ({len(errs)} lỗi cứng, {len(warns)} cảnh báo). Kiểm tự động, không sửa kịch bản.", ""]
    if rows:
        md += ["| chương | dòng | ký tự |", "|---|---|---|"] + [f"| {s} | {n} | {c} |" for s, n, c in rows] + [""]
    if errs:
        md += ["## Lỗi cứng (phải sửa trước khi gen audio)"] + [f"- {e}" for e in errs] + [""]
    if warns:
        md += ["## Cảnh báo (nên xem; thêm vào working-space/tools/voice/pronounce.json nếu TTS có thể đọc sai)"] + [f"- {w}" for w in warns] + [""]
    out = "\n".join(md)
    if a.out:
        os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(out + "\n")
    print(out)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
