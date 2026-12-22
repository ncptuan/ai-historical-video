#!/usr/bin/env python3
"""Chọn tập kế tiếp để làm, đọc từ bảng trạng thái trong file planning (markdown).

Quy tắc: đọc các file planning theo thứ tự (trong file cấu hình), trong mỗi file đọc bảng từ trên xuống,
lấy dòng đầu tiên có cột Status bắt đầu bằng "⬜" (chưa làm). Dòng "⏸ tạm hoãn" và mọi trạng thái khác bị bỏ qua.

Dùng:
  select_episode.py [--config FILE] [--planning-file FILE ...] [--episode PS-06] [--check-open] [--root DIR]
    --config         JSON {"planning_files": ["đường/dẫn/phrase_01_planning.md", ...]} (mặc định
                     working-space/channel_planning/auto-workflow.config.json)
    --planning-file  chỉ định file planning (lặp lại được), bỏ qua --config
    --episode        ép chọn đúng tập này, kể cả khi đang "⏸ tạm hoãn" hoặc đã làm (chạy tay)
    --check-open     từ chối nếu trên remote đang có nhánh dở dang ps-*/stage-* (git ls-remote origin)
In ra một dòng JSON: {"id", "title", "planning_file", "status_before", "forced"}.
Mã thoát: 0 chọn được; 2 lỗi (không đọc được file, không thấy tập ép chọn); 3 hết tập khả dụng; 4 đang có tập dở dang."""
import argparse, json, re, subprocess, sys
from pathlib import Path

AVAILABLE = "⬜"
DEFAULT_CONFIG = "working-space/channel_planning/auto-workflow.config.json"
ID_RE = re.compile(r"^[A-Za-z]+-\d+$")


def clean(cell):
    return re.sub(r"[`*]", "", cell).strip()


def parse_table(text):
    """Trả về danh sách dòng {id, title, status} của mọi bảng có cột ID và Status, theo thứ tự xuất hiện."""
    rows, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        cells = [clean(c) for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
        if cells and "ID" in cells and "Status" in cells:
            col_id, col_status = cells.index("ID"), cells.index("Status")
            col_title = next((k for k, c in enumerate(cells) if c.lower().startswith("câu chuyện")), None)
            i += 1
            if i < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i]): i += 1   # dòng ngăn cách |---|
            while i < len(lines) and lines[i].strip().startswith("|"):
                c = [clean(x) for x in lines[i].strip().strip("|").split("|")]
                if len(c) > max(col_id, col_status) and ID_RE.match(c[col_id]):
                    rows.append({"id": c[col_id], "status": c[col_status],
                                 "title": c[col_title] if col_title is not None and len(c) > col_title else ""})
                i += 1
            continue
        i += 1
    return rows


def read_rows(path):
    p = Path(path)
    if not p.is_file(): raise FileNotFoundError(f"không có file planning: {path}")
    return parse_table(p.read_text(encoding="utf-8"))


def pr_merged(branch, root="."):
    """True nếu nhánh có PR đã merge (gh pr list). Không hỏi được (không có gh, không có token) thì trả False: coi nhánh là còn mở."""
    try:
        r = subprocess.run(["gh", "pr", "list", "--head", branch, "--state", "merged", "--json", "number", "--jq", "length"],
                           cwd=root, capture_output=True, text=True, timeout=60)
        return r.returncode == 0 and int(r.stdout.strip() or 0) > 0
    except (OSError, ValueError, subprocess.SubprocessError):
        return False


def open_branches(root, merged=pr_merged):
    """Nhánh ps-*/stage-* còn trên remote và CHƯA được merge. Nhánh đã merge (còn sót vì không tự xoá) không tính là dở dang."""
    out = subprocess.run(["git", "ls-remote", "--heads", "origin", "refs/heads/ps-*/stage-*"], cwd=root,
                         capture_output=True, text=True)
    if out.returncode: raise RuntimeError(f"git ls-remote lỗi: {out.stderr.strip()}")
    names = [ln.split("refs/heads/")[-1] for ln in out.stdout.splitlines() if "refs/heads/" in ln]
    return [b for b in names if not merged(b, root)]


def select(planning_files, episode=None, branches=None):
    """planning_files: danh sách đường dẫn. episode: ép chọn. branches: danh sách nhánh dở dang đã biết (None = không kiểm).
    Trả về (mã_thoát, dict_kết_quả_hoặc_thông_báo)."""
    if episode:
        for f in planning_files:
            for r in read_rows(f):
                if r["id"] == episode:
                    return 0, {"id": r["id"], "title": r["title"], "planning_file": str(f), "status_before": r["status"], "forced": True}
        return 2, f"không thấy {episode} trong {', '.join(map(str, planning_files))}"
    if branches:
        return 4, f"đang có tập dở dang: {', '.join(branches)}"
    for f in planning_files:
        for r in read_rows(f):
            if r["status"].startswith(AVAILABLE):
                return 0, {"id": r["id"], "title": r["title"], "planning_file": str(f), "status_before": r["status"], "forced": False}
    return 3, "hết tập khả dụng (không còn dòng ⬜ trong các file planning)"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config"); ap.add_argument("--planning-file", action="append"); ap.add_argument("--episode")
    ap.add_argument("--check-open", action="store_true"); ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    root = Path(a.root)
    try:
        if a.planning_file: files = [root / f for f in a.planning_file]
        else:
            cfg = json.loads((root / (a.config or DEFAULT_CONFIG)).read_text(encoding="utf-8"))
            files = [root / f for f in cfg["planning_files"]]
        branches = open_branches(root) if a.check_open and not a.episode else None
        code, res = select(files, a.episode, branches)
    except (OSError, ValueError, KeyError, RuntimeError) as e:
        print(f"lỗi: {e}", file=sys.stderr); return 2
    if code == 0: print(json.dumps(res, ensure_ascii=False))
    else: print(res, file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
