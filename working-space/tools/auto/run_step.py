#!/usr/bin/env python3
"""Chạy MỘT bước AI của một giai đoạn.

  DRY_RUN=1: ghi file giả vào working-space/episodes/scenario/<ID>/auto-dryrun/<bước>.md và một dòng
             vào decision-log.md, không gọi Claude, không tốn token.
  Thật:      gọi `claude -p` với model/effort trong auto-workflow.config.json, giới hạn lượt và công cụ trong
             stages.json. Khoá R2/Vbee/GitHub được GỠ khỏi môi trường của Claude. In dòng cuối
             `RESULT kind=<ok|quota|auth|transient|other> turns=N cost_usd=X secs=S`.

Dùng: run_step.py --stage 1 --step research --episode PS-03
Mã thoát: 0 xong, 1 lỗi (xem RESULT kind=), 2 bước không tồn tại.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))


def load_steps(stage):
    with open(os.path.join(HERE, "stages.json"), encoding="utf-8") as f:
        return json.load(f)[stage]["steps"]


STRIP_ENV = re.compile(r"^(R2_|VBEE_|GH_|GITHUB_TOKEN|ACTIONS_|AWS_|RCLONE_)")
QUOTA = re.compile(r"usage limit|rate limit|quota|credit balance|limit reached|too many requests|429|overloaded", re.I)
AUTH = re.compile(r"unauthori[sz]ed|invalid (api key|token|credentials)|authentication|oauth token|please run /login|401", re.I)
TRANSIENT = re.compile(r"timed? ?out|econnreset|enotfound|network|socket|temporar|503|502|504|connection (reset|refused)", re.I)


def classify(text):
    if QUOTA.search(text):
        return "quota"
    if AUTH.search(text):
        return "auth"
    if TRANSIENT.search(text):
        return "transient"
    return "other"


def build_prompt(episode, step):
    if step.get("prompt_file"):   # công cụ riêng (ví dụ draft-review): lời nhắc nằm trong file
        with open(step["prompt_file"], encoding="utf-8") as f:
            return f.read().replace("{ID}", episode)
    text = (
        f"AUTO_WORKFLOW=1: chạy không giám sát, không có người trả lời. Theo mục 'Chế độ chạy không giám sát' trong CLAUDE.md.\n"
        f"Dùng skill `{step['skill']}` cho tập {episode}. Làm trọn bước này rồi dừng, không làm sang bước khác.\n"
        f"Gặp lựa chọn về nội dung thì chọn phương án bạn khuyến nghị và ghi vào "
        f"working-space/episodes/scenario/{episode}/decision-log.md (vấn đề, phương án, đã chọn, lý do). "
        f"Chỗ nguồn lệch hoặc chưa kiểm chứng thì ghi rõ trong báo cáo, theo working-space/rules/channel-rules.md.\n"
        f"Mở nguồn: PDF hoặc trang mà công cụ web không đọc ra chữ thì tải bằng `python3 .agents/skills/channel-slate-review/scripts/fetch_source.py <url> <thư-mục>` "
        f"(chạy thẳng bằng python3, không dùng uv; lưu vào /tmp, không lưu vào dự án). Đường dẫn của cơ quan nhà nước trả 404 thì mở trang chỉ mục của chính cơ quan đó để lấy đường dẫn hiện hành, "
        f"đừng dùng đường dẫn lấy từ kết quả tìm kiếm. Chỉ ghi 'chưa mở' sau khi đã thử cả hai cách. "
        f"Script kiểm tra mà skill nhắc (check_*.py, `uv run ...`) sẽ do HỆ THỐNG chạy sau khi bạn xong: bạn KHÔNG cần chạy nó và đừng dừng việc vì nó. "
        f"Hãy làm trọn phần nội dung của bước. Đừng kết luận 'chưa xong' chỉ vì chưa chạy được script kiểm tra."
    )
    text += (
        "\n\nCHÍNH SÁCH KHOẢNG TRỐNG (chủ kênh đặt, áp cho mọi bước): thông tin, ảnh hoặc nguồn không tìm được thì KHÔNG dừng ở 'chưa tìm được'. "
        "Thử ít nhất hai đường khác nhau (nguồn thay thế, bản lưu Wayback, trang chỉ mục của nơi công bố, từ khoá hoặc ngôn ngữ khác, cách chụp khác). "
        "Chỉ chấp nhận thiếu khi đã hết đường. Mỗi khoảng trống còn lại thì thêm một dòng vào "
        f"working-space/episodes/scenario/{episode}/gaps.md (chỉ ghi nối thêm; nếu chưa có file thì tạo với bảng: bước | mục thiếu | đã thử (URL hoặc cách) | kết quả hoặc mã lỗi | LÝ DO | đường chưa thử hoặc gợi ý cho chủ kênh). "
        "Một dòng thiếu LÝ DO là chưa đạt. Nếu một khoảng trống cũ đã được giải quyết trong lần này thì thêm dòng 'đã đóng' cho mục đó."
    )
    note = (os.environ.get("OWNER_NOTE") or "").strip()
    if note:
        text += (
            "\n\nCHỈ DẪN CỦA CHỦ KÊNH cho lần chạy này (ưu tiên hơn khuyến nghị của bạn; vẫn tuân thủ luật kênh và quy tắc trung thực): "
            + note[:6000]
            + f"\nGhi chỉ dẫn này và việc bạn đã làm theo nó vào working-space/episodes/scenario/{episode}/decision-log.md, "
            "đánh dấu quyết định cũ nào bị thay thế."
        )
    review = os.environ.get("REVIEW_SCOPE") == "1"
    extra = step.get("review_extra") if review and step.get("review_extra") else step.get("extra")
    if extra:
        text += "\n\n" + extra.replace("{ID}", episode)
    sec = (os.environ.get("SECTION") or "").strip()
    if sec and step["name"] == "render-prep":   # job song song: mỗi chương một lần chạy
        text += (
            f"\n\nPHẠM VI LẦN CHẠY NÀY: CHỈ chương {sec} (thư mục working-space/episodes/scenario/{episode}/script/section_{sec}). "
            "Các chương khác do job khác làm song song: KHÔNG đọc để sửa, KHÔNG sửa file của chương khác. "
            "Nếu có CHỈ DẪN CỦA CHỦ KÊNH: chỉ áp dụng phần nói về chương này và phần chung cho mọi chương; bỏ qua phần chỉ nói về chương khác. "
            f"Ghi decision-log.md/gaps.md chỉ bằng cách nối thêm dòng, mỗi dòng bắt đầu bằng 'chương {sec}:'. Không tạo file báo cáo riêng."
        )
    if review and step.get("review_track") == "script" and step["name"] != "script":
        text += ("\n\nCHẾ ĐỘ REVIEW: kịch bản vừa được sửa theo ý kiến chủ kênh (xem decision-log.md và các commit gần nhất). "
                 "Đánh giá lại BẢN MỚI, không dựa vào kết luận cũ của bước này; nêu rõ chỗ nào đã đóng, chỗ nào còn mở.")
    if os.environ.get("REDO") == "1":
        text += (
            "\n\nĐÂY LÀ LẦN LÀM LẠI bước này, vì kết quả lần trước còn thiếu. Việc đầu tiên: đọc kết quả lần trước, lấy danh sách các mục "
            "ghi 'chưa mở' / 'chưa kiểm' / 'tóm tắt', và thử mở TỪNG mục theo cách ở trên (tải bằng fetch_source.py, hoặc tìm đường dẫn hiện hành "
            "từ trang chỉ mục của nơi công bố). Chỉ thay trích dẫn tóm tắt bằng nguyên văn mà không mở tài liệu còn thiếu thì chưa đạt. "
            "Rồi viết lại claim theo tài liệu mới mở được. Nhật ký quyết định: nếu một quyết định cũ không còn đúng (ví dụ 'không mở được toàn văn') "
            "thì thêm dòng ghi rõ nó đã được thay thế và vì sao."
        )
    return text


def tool_errors(events):
    """Các lệnh của Claude bị lỗi: 'lệnh -> đầu ra lỗi' (rút gọn), theo thứ tự xảy ra."""
    cmds, res = {}, []
    for e in events:
        msg = e.get("message")
        if not isinstance(msg, dict):      # sự kiện hệ thống có thể mang message dạng chuỗi
            continue
        for b in (msg.get("content") if isinstance(msg.get("content"), list) else []):
            if not isinstance(b, dict):
                continue
            if b.get("type") == "tool_use":
                inp = b.get("input") or {}
                cmds[b.get("id")] = (inp.get("command") or inp.get("url") or inp.get("file_path") or inp.get("query") or str(inp))[:140]
            elif b.get("type") == "tool_result" and b.get("is_error"):
                c = b.get("content")
                if isinstance(c, list):
                    c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
                res.append(f"{cmds.get(b.get('tool_use_id'), '?')} -> {str(c)[:200]}".replace("\n", " "))
    return res


def real_run(root, episode, step, stage):
    with open(os.path.join(HERE, "stages.json"), encoding="utf-8") as f:
        sj = json.load(f)
    with open(os.path.join(root, "working-space/channel_planning/auto-workflow.config.json"), encoding="utf-8") as f:
        cfg = json.load(f).get("claude", {})
    c = sj["_claude"]
    cmd = ["claude", "-p", build_prompt(episode, step),
           "--model", cfg.get("model", "claude-sonnet-5-5"), "--effort", cfg.get("effort", "medium"),
           "--max-turns", str(step.get("max_turns", c["default_max_turns"])),
           "--permission-mode", "acceptEdits", "--output-format", "stream-json", "--verbose",
           "--add-dir", *c.get("add_dirs", []), "--allowedTools", *c["allowed_tools"], "--disallowedTools", *c["disallowed_tools"]]
    env = {k: v for k, v in os.environ.items() if not STRIP_ENV.match(k)}
    env["AUTO_WORKFLOW"] = "1"
    env.setdefault("UV_CACHE_DIR", "/tmp/uv-cache")   # uv ghi cache ngoài thư mục dự án sẽ bị hỏi quyền trong chế độ không giám sát
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=root, env=env, capture_output=True, text=True, timeout=step.get("timeout_s", 3000))
        out, err, rc = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired:
        print("RESULT kind=transient turns=0 cost_usd=0 secs=%d" % (time.time() - t0))
        print("x  Quá thời gian chờ của bước", file=sys.stderr)
        return 1
    secs = int(time.time() - t0)
    turns, cost, is_err, text = 0, 0.0, rc != 0, (err or "")
    events, j = [], {}
    for ln in (out or "").splitlines():
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        events.append(e)
        if e.get("type") == "result":
            j = e
    tp = os.environ.get("TRANSCRIPT")
    if tp:  # toàn bộ quá trình (từng lệnh và kết quả) để kiểm tra sau
        with open(tp, "w", encoding="utf-8") as f:
            for e in events:
                f.write(json.dumps(e, ensure_ascii=False) + "\n")
    if j:
        turns, cost = j.get("num_turns", 0), j.get("total_cost_usd", 0) or 0
        is_err = is_err or bool(j.get("is_error"))
        text = (j.get("result") or "") + "\n" + text
        print((j.get("result") or "")[:4000])
        den = j.get("permission_denials") or []
        if den:
            print("PERMISSION_DENIALS " + json.dumps(
                [{"tool": d.get("tool_name"), "input": str(d.get("tool_input"))[:160]} for d in den], ensure_ascii=False)[:1500])
    else:
        text = (out or "") + "\n" + text
    try:
        for line in tool_errors(events)[:8]:
            print("TOOL_ERROR " + line)
    except Exception as ex:                # chẩn đoán không bao giờ được làm hỏng một bước đã xong
        print(f"(không đọc được lỗi lệnh từ transcript: {ex})", file=sys.stderr)
    if is_err or rc != 0:
        kind = classify(text[-2000:])
        if j.get("subtype") == "error_max_turns":
            print(f"HET_LUOT: bước dùng hết giới hạn {turns} lượt (max_turns) nên bị cắt giữa chừng. Phần đã làm được lưu lên nhánh; "
                  "chạy lại cùng workflow để làm tiếp, hoặc tăng max_turns của bước trong stages.json.")
        print(text[-1500:], file=sys.stderr)
        print(f"RESULT kind={kind} turns={turns} cost_usd={cost} secs={secs}")
        return 1
    print(f"RESULT kind=ok turns={turns} cost_usd={cost} secs={secs}")
    return 0


def dry_run(root, episode, step):
    d = os.path.join(root, "working-space", "episodes", "scenario", episode)
    os.makedirs(os.path.join(d, "auto-dryrun"), exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(os.path.join(d, "auto-dryrun", f"{step['name']}.md"), "w", encoding="utf-8") as f:
        f.write(f"# [DRY-RUN] {step['name']}\n\nFile giả. Skill thật sẽ chạy: `{step.get('skill', step['name'])}`. Ghi lúc {now}.\n")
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
    with open(os.path.join(HERE, "stages.json"), encoding="utf-8") as f:
        steps.update(json.load(f).get("tools", {}))   # công trình ngoài chuỗi bước, gọi bằng --step <tên>
    if a.step not in steps:
        print(f"x  Bước {a.step!r} không có trong giai đoạn {a.stage}", file=sys.stderr)
        return 2
    if os.environ.get("DRY_RUN") == "1":
        # Móc kiểm thử bộ ngắt mạch: DRY_FAIL_STEP=<bước> làm bước đó lỗi với thông báo hết quota giả.
        if os.environ.get("DRY_FAIL_STEP") == a.step:
            print("Claude usage limit reached (giả lập)", file=sys.stderr)
            print("RESULT kind=quota turns=0 cost_usd=0 secs=0")
            return 1
        dry_run(a.root, a.episode, steps[a.step])
        return 0
    return real_run(a.root, a.episode, steps[a.step], a.stage)


if __name__ == "__main__":
    sys.exit(main())
