import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "channel-slate-research"
    / "scripts"
    / "check_research.py"
)


def load_checker():
    spec = importlib.util.spec_from_file_location("check_research", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GOOD = """
| id | claim | nhãn | nguồn | trích dẫn gốc |
|---|---|---|---|---|
| c01 | Ngân hàng giao Hayek phân tích. | chắc chắn | Fedlex | "Hayek Engineering" |
"""

BAD_LABEL = """
| id | claim | nhãn | nguồn | trích dẫn gốc |
|---|---|---|---|---|
| c01 | Một câu. | chắc chắn (theo sách) | Fedlex | "câu" |
"""


class CheckResearchTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_checker()

    def test_good_table_exits_zero(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as handle:
            handle.write(GOOD)
            path = handle.name
        self.assertEqual(self.mod.main(["check_research.py", path]), 0)

    def test_parenthetical_label_exits_one(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as handle:
            handle.write(BAD_LABEL)
            path = handle.name
        self.assertEqual(self.mod.main(["check_research.py", path]), 1)

    def test_missing_file_exits_two(self):
        self.assertEqual(self.mod.main(["check_research.py", "/tmp/no-such-research.md"]), 2)


if __name__ == "__main__":
    unittest.main()
