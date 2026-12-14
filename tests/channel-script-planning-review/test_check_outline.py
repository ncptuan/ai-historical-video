import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "channel-script-planning-review"
    / "scripts"
    / "check_outline.py"
)


def load_checker():
    spec = importlib.util.spec_from_file_location("check_outline", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


RESEARCH = "| id | claim | nhãn | nguồn | trích dẫn gốc |\n|---|---|---|---|---|\n| c01 | x | chắc chắn | [1] | q |\n"
EVIDENCE = "| id | file |\n|---|---|\n| e01 | a.jpg |\n"

GOOD = """# PS-99
## Chương 1 — A
> **Trạng thái: sẵn sàng**
Dùng c01 và e01.
## Chương 2 — B
> **Trạng thái: sẵn sàng, có giới hạn**

| Chương | Trạng thái | Còn thiếu / chú ý |
|---|---|---|
| 1 | sẵn sàng | |
| 2 | sẵn sàng, có giới hạn | câu X chỉ "theo SRF" |
"""


class CheckOutlineTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_checker()
        self.dir = Path(tempfile.mkdtemp())
        (self.dir / "r.md").write_text(RESEARCH, encoding="utf-8")
        (self.dir / "e.md").write_text(EVIDENCE, encoding="utf-8")

    def run_check(self, outline: str, *extra: str) -> int:
        path = self.dir / "outline.md"
        path.write_text(outline, encoding="utf-8")
        return self.mod.main(
            ["x", str(path), "--research", str(self.dir / "r.md"), "--evidence", str(self.dir / "e.md"), *extra]
        )

    def test_good_outline_exits_zero(self):
        self.assertEqual(self.run_check(GOOD, "--all-ready"), 0)

    def test_vague_status_fails(self):
        self.assertEqual(self.run_check(GOOD.replace("| 1 | sẵn sàng |", "| 1 | gần sẵn sàng |")), 1)

    def test_heading_line_must_match_table(self):
        self.assertEqual(self.run_check(GOOD.replace("> **Trạng thái: sẵn sàng**", "> **Trạng thái: chưa sẵn sàng**")), 1)

    def test_unknown_claim_fails(self):
        self.assertEqual(self.run_check(GOOD.replace("c01", "c09")), 1)

    def test_unknown_evidence_fails(self):
        self.assertEqual(self.run_check(GOOD.replace("e01", "e07")), 1)

    def test_table_before_chapters_fails(self):
        table = GOOD[GOOD.index("| Chương"):]
        body = GOOD[: GOOD.index("| Chương")]
        self.assertEqual(self.run_check(table + "\n" + body), 1)

    def test_not_ready_fails_only_with_all_ready(self):
        text = GOOD.replace("| 2 | sẵn sàng, có giới hạn |", "| 2 | chưa sẵn sàng |").replace(
            "> **Trạng thái: sẵn sàng, có giới hạn**", "> **Trạng thái: chưa sẵn sàng**"
        )
        self.assertEqual(self.run_check(text), 0)
        self.assertEqual(self.run_check(text, "--all-ready"), 1)

    def test_missing_file_exits_two(self):
        self.assertEqual(self.mod.main(["x", str(self.dir / "none.md")]), 2)


if __name__ == "__main__":
    unittest.main()
