# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright>=1.45"]
# ///
"""Chụp một đoạn trang web thành ảnh PNG để làm evidence loại `chữ`.

Cách dùng:
  uv run working-space/tools/evidence/web_shot.py URL OUT.png --find "câu cần cắt" [--pad 60] [--width 1100]
  uv run working-space/tools/evidence/web_shot.py URL OUT.png            # chụp màn hình đầu trang

Dùng Chrome có sẵn trên máy (macOS và ubuntu-latest đều có), không tải trình duyệt.
--find: một đoạn chữ nằm liền trong trang (ngắn, 4–12 từ, chép đúng từng ký tự).
Ảnh cắt quanh đoạn đó cùng phần đoạn văn chứa nó. In ra: đoạn tìm thấy, kích thước ảnh.
Thoát 0 nếu chụp được; 1 nếu không mở được trang; 3 nếu không thấy câu.
Xem lại ảnh bằng Read trước khi ghi `đọc được ở 9:16` là `có`.
"""
import argparse
import re
import sys

from playwright.sync_api import TimeoutError as PWTimeout
from playwright.sync_api import sync_playwright

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def launch(p):
    errs = []
    for attempt in range(2):
        for kw in ({"channel": "chrome"}, {"channel": "chromium"}, {}):
            try:
                return p.chromium.launch(headless=True, **kw)
            except Exception as e:
                errs.append(f"{kw or 'bundled'}: {str(e).splitlines()[0]}")
        if attempt == 0:
            # không có Chrome sẵn: tải bản Chromium của Playwright rồi thử lại
            import subprocess
            subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"],
                           stdout=sys.stderr, stderr=sys.stderr, timeout=300)
    raise RuntimeError("không mở được trình duyệt: " + " | ".join(errs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("out")
    ap.add_argument("--find", default="")
    ap.add_argument("--pad", type=int, default=60)
    ap.add_argument("--width", type=int, default=1100)
    ap.add_argument("--scale", type=float, default=2.0)
    ap.add_argument("--timeout", type=int, default=30)
    a = ap.parse_args()

    with sync_playwright() as p:
        b = launch(p)
        ctx = b.new_context(viewport={"width": a.width, "height": 1400}, device_scale_factor=a.scale, user_agent=UA)
        page = ctx.new_page()
        try:
            r = page.goto(a.url, wait_until="domcontentloaded", timeout=a.timeout * 1000)
            page.wait_for_timeout(1500)
        except PWTimeout:
            print("NOT OPENED: timeout", file=sys.stderr)
            return 1
        except Exception as e:
            print("NOT OPENED:", str(e).splitlines()[0], file=sys.stderr)
            return 1
        status = r.status if r else 0
        print(f"status={status} url={page.url}")
        if status >= 400:
            print(f"NOT OPENED: HTTP {status}", file=sys.stderr)
            return 1
        if not a.find:
            page.screenshot(path=a.out)
            print(f"saved={a.out} mode=viewport")
            return 0
        want = norm(a.find)
        cands = page.get_by_text(re.compile(re.escape(want).replace(r"\ ", r"\s+"), re.I))
        try:
            cands.first.wait_for(state="attached", timeout=5000)
        except PWTimeout:
            print("NOT FOUND: câu không có trong trang (hoặc bị xuống dòng/đổi ký tự). Thử đoạn ngắn hơn.", file=sys.stderr)
            return 3
        loc = None
        for i in range(min(cands.count(), 30)):
            c = cands.nth(i)
            if c.is_visible():
                loc = c
                break
        if loc is None:
            print("NOT FOUND: có trong mã trang nhưng bị ẩn (menu, cookie, tab đóng).", file=sys.stderr)
            return 3
        loc.scroll_into_view_if_needed(timeout=5000)
        box = loc.bounding_box()
        # mở rộng lên phần tử cha gần nhất nếu ô quá nhỏ (một dòng) để thấy cả ngữ cảnh
        if box and box["height"] < 40:
            par = loc.locator("xpath=..")
            pb = par.bounding_box()
            if pb and pb["height"] < 700:
                box = pb
        if not box:
            print("NOT FOUND: không lấy được vị trí", file=sys.stderr)
            return 3
        full = page.evaluate("() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, window.scrollX, window.scrollY]")
        x = max(0, box["x"] + full[2] - a.pad)
        y = max(0, box["y"] + full[3] - a.pad)
        w = min(full[0] - x, box["width"] + 2 * a.pad)
        h = min(full[1] - y, box["height"] + 2 * a.pad)
        page.screenshot(path=a.out, full_page=True, clip={"x": x, "y": y, "width": w, "height": h})
        text = norm(loc.inner_text())[:200]
        print(f"saved={a.out} mode=crop size={int(w*a.scale)}x{int(h*a.scale)}")
        print(f"found: {text}")
        b.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
