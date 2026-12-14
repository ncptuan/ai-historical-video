#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""Download one source into an output folder and extract its text.

  uv run fetch_source.py <url> <out-dir>

Writes <out-dir>/source.<ext> and <out-dir>/source.txt, prints the HTTP status,
byte size and text length. Exit 0 when text was extracted, 1 when the page
blocked the fetch or had no text, 2 on bad arguments.
"""
from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    url, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            data, status, ctype = r.read(), r.status, r.headers.get("Content-Type", "")
    except Exception as e:  # blocked, timeout, DNS
        print(f"NOT OPENED: {e}")
        return 1
    is_pdf = data[:4] == b"%PDF" or "pdf" in ctype
    raw = out / ("source.pdf" if is_pdf else "source.html")
    raw.write_bytes(data)
    if is_pdf:
        if not shutil.which("pdftotext"):
            print("NOT OPENED: pdftotext missing")
            return 1
        subprocess.run(["pdftotext", "-layout", str(raw), str(out / "source.txt")], check=False)
        text = (out / "source.txt").read_text(errors="ignore") if (out / "source.txt").exists() else ""
    else:
        t = data.decode("utf-8", errors="ignore")
        t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
        (out / "source.txt").write_text(text)
    blocked = len(text) < 800 and re.search(r"enable JS|captcha|Access Denied|Just a moment", text, re.I)
    print(f"status={status} bytes={len(data)} text_chars={len(text)} file={raw}")
    if blocked or not text.strip():
        print("NOT OPENED: page returned no readable text (blocked or script-only)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
