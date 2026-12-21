#!/usr/bin/env python3
"""Trạng thái chạy của một tập (status.json) và bộ ngắt mạch.

File status.json nằm trên R2 (<ID>/status.json), workflow tải về, sửa bằng script này, tải lên lại.
Chỉ dùng thư viện chuẩn.

Giai đoạn: "1" kịch bản, "2" video, "3" xuất bản.
Trạng thái giai đoạn: pending -> running -> awaiting_review -> done, hoặc blocked.

Bộ ngắt mạch:
  - lỗi loại quota hoặc auth: blocked ngay, không thử lại.
  - lỗi khác (mạng, tạm thời...): cộng một lần lỗi; đủ MAX_FAILURES (2) thì blocked.
  - giai đoạn blocked thì `can-run` trả mã 5, workflow phải dừng. Chủ kênh gỡ bằng `unblock`.

Dùng:
  status.py init FILE --episode PS-03 [--planning-file F]
  status.py show FILE
  status.py ready FILE --stage 1 --value yes|no [--message N]  ghi kết quả cổng "sẵn sàng sang giai đoạn sau"
  status.py start FILE --stage 1 [--branch B]   đặt running (nhớ nhánh), từ chối nếu blocked
  status.py get FILE --stage 1 --field branch   in một trường của giai đoạn
  status.py step-done FILE --stage 1 --step research
  status.py step-pending FILE --stage 1 --step research   (để dựng lại một bước)
  status.py is-done FILE --stage 1 --step research        mã 0 nếu đã xong, 1 nếu chưa
  status.py fail FILE --stage 1 --kind quota|auth|transient|other --message "..."
  status.py review FILE --stage 1 --branch ps-03/stage-1-script --pr URL   (chờ chủ kênh duyệt)
  status.py finish FILE --stage 1
  status.py can-run FILE --stage 1   mã 0 được chạy, 5 đang blocked
  status.py unblock FILE --stage 1
"""
import argparse
import json
import sys
from datetime import datetime, timezone

MAX_FAILURES = 2
FATAL_KINDS = {"quota", "auth"}
STAGES = ("1", "2", "3")
EXIT_BLOCKED = 5


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def new_status(episode, planning_file=None):
    return {
        "episode": episode,
        "planning_file": planning_file,
        "created": now(),
        "updated": now(),
        "stages": {s: {"state": "pending", "steps": {}, "failures": 0,
                       "last_error": None, "branch": None, "pr": None} for s in STAGES},
    }


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, st):
    st["updated"] = now()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=2)
        f.write("\n")


def stage(st, s):
    if s not in STAGES:
        raise ValueError(f"giai đoạn phải là một trong {STAGES}, nhận {s!r}")
    return st["stages"][s]


def start(st, s):
    g = stage(st, s)
    if g["state"] == "blocked":
        raise PermissionError(f"giai đoạn {s} đang blocked: {g['last_error']}")
    g["state"] = "running"
    return g


def step_done(st, s, step):
    stage(st, s)["steps"][step] = {"done": True, "at": now()}


def step_pending(st, s, step):
    stage(st, s)["steps"].pop(step, None)


def is_done(st, s, step):
    return bool(stage(st, s)["steps"].get(step, {}).get("done"))


def fail(st, s, kind, message=""):
    """Ghi một lỗi. Trả về True nếu giai đoạn bị blocked."""
    g = stage(st, s)
    g["failures"] += 1
    g["last_error"] = {"kind": kind, "message": (message or "")[:500], "at": now()}
    if kind in FATAL_KINDS or g["failures"] >= MAX_FAILURES:
        g["state"] = "blocked"
        return True
    return False


def review(st, s, branch=None, pr=None):
    g = stage(st, s)
    g["state"] = "awaiting_review"
    g["failures"] = 0
    if branch:
        g["branch"] = branch
    if pr:
        g["pr"] = pr


def finish(st, s):
    g = stage(st, s)
    g["state"] = "done"
    g["failures"] = 0


def unblock(st, s):
    g = stage(st, s)
    g["state"] = "pending"
    g["failures"] = 0


def can_run(st, s):
    return stage(st, s)["state"] != "blocked"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["init", "show", "start", "step-done", "step-pending", "is-done",
                                    "fail", "review", "finish", "can-run", "unblock", "get", "ready"])
    ap.add_argument("file")
    ap.add_argument("--episode")
    ap.add_argument("--planning-file")
    ap.add_argument("--stage")
    ap.add_argument("--step")
    ap.add_argument("--kind", default="other", choices=["quota", "auth", "transient", "other"])
    ap.add_argument("--message", default="")
    ap.add_argument("--branch")
    ap.add_argument("--pr")
    ap.add_argument("--field")
    ap.add_argument("--value", choices=["yes", "no"])
    a = ap.parse_args(argv)

    if a.cmd == "init":
        if not a.episode:
            ap.error("init cần --episode")
        save(a.file, new_status(a.episode, a.planning_file))
        return 0
    st = load(a.file)
    if a.cmd == "show":
        print(json.dumps(st, ensure_ascii=False, indent=2))
        return 0
    if not a.stage:
        ap.error(f"{a.cmd} cần --stage")
    try:
        if a.cmd == "can-run":
            ok = can_run(st, a.stage)
            if not ok:
                print(f"blocked: {stage(st, a.stage)['last_error']}", file=sys.stderr)
            return 0 if ok else EXIT_BLOCKED
        if a.cmd == "get":
            v = stage(st, a.stage).get(a.field or "state")
            print("" if v is None else v)
            return 0
        if a.cmd == "is-done":
            if not a.step:
                ap.error("is-done cần --step")
            return 0 if is_done(st, a.stage, a.step) else 1
        if a.cmd == "start":
            g = start(st, a.stage)
            if a.branch:
                g["branch"] = a.branch
        elif a.cmd in ("step-done", "step-pending"):
            if not a.step:
                ap.error(f"{a.cmd} cần --step")
            (step_done if a.cmd == "step-done" else step_pending)(st, a.stage, a.step)
        elif a.cmd == "fail":
            blocked = fail(st, a.stage, a.kind, a.message)
            save(a.file, st)
            print("blocked" if blocked else "retry-allowed")
            return EXIT_BLOCKED if blocked else 0
        elif a.cmd == "review":
            review(st, a.stage, a.branch, a.pr)
        elif a.cmd == "finish":
            finish(st, a.stage)
        elif a.cmd == "unblock":
            unblock(st, a.stage)
        elif a.cmd == "ready":
            if not a.value:
                ap.error("ready cần --value yes|no")
            stage(st, a.stage)["ready_for_next"] = {"ok": a.value == "yes", "note": (a.message or "")[:300], "at": now()}
    except (PermissionError, ValueError) as e:
        print(f"x  {e}", file=sys.stderr)
        return EXIT_BLOCKED if isinstance(e, PermissionError) else 2
    save(a.file, st)
    return 0


if __name__ == "__main__":
    sys.exit(main())
