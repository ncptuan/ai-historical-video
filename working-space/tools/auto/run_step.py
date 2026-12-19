#!/usr/bin/env python3
"""Chạy MỘT bước AI của một giai đoạn.

  DRY_RUN=1: ghi file giả vào working-space/episodes/scenario/<ID>/auto-dryrun/<bước>.md và một dòng
             vào decision-log.md, không gọi Claude, không tốn token.
  Thật:      chưa nối (giai đoạn 4 của kế hoạch). Thoát mã 6 để workflow dừng rõ ràng, không im lặng bỏ qua.

Dùng: run_step.py --stage 1 --step research --episode PS-03
Mã thoát: 0 xong, 2 bước không tồn tại, 6 chế độ thật chưa nối.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))


def load_steps(stage):
    with open(os.path.join(HERE, "stages.json"), encoding="utf-8") as f:
        return json.load(f)[stage]["steps"]


def dry_run(root, episode, step):
    d = os.path.join(root, "working-space", "episodes", "scenario", episode)
    os.makedirs(os.path.join(d, "auto-dryrun"), exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(os.path.join(d, "auto-dryrun", f"{step['name']}.md"), "w", encoding="utf-8") as f:
        f.write(f"# [DRY-RUN] {step['name']}\n\nFile giả. Skill thật sẽ chạy: `{step['skill']}`. Ghi lúc {now}.\n")
    log = os.path.join(d, "decision-log.md")
    new = not os.path.exists(log)
    with open(log, "a", encoding="utf-8") as f:
        if new:
            f.write("# Nhật ký quyết định\n\n")
        f.write(f"- [{now}] (DRY-RUN) bước `{step['name']}`: chưa có quyết định thật; "
                f"mẫu dòng: vấn đề / phương án / đã chọn / lý do.\n")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True)
    ap.add_argument("--step", required=True)
    ap.add_argument("--episode", required=True)
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    steps = {s["name"]: s for s in load_steps(a.stage)}
    if a.step not in steps:
        print(f"x  Bước {a.step!r} không có trong giai đoạn {a.stage}", file=sys.stderr)
        return 2
    if os.environ.get("DRY_RUN") == "1":
        # Móc kiểm thử bộ ngắt mạch: DRY_FAIL_STEP=<bước> làm bước đó lỗi với thông báo hết quota giả.
        if os.environ.get("DRY_FAIL_STEP") == a.step:
            print("Claude usage limit reached (giả lập)", file=sys.stderr)
            return 1
        dry_run(a.root, a.episode, steps[a.step])
        return 0
    print("x  Chế độ thật chưa nối Claude (giai đoạn 4). Chạy với dry_run=true.", file=sys.stderr)
    return 6


if __name__ == "__main__":
    sys.exit(main())
