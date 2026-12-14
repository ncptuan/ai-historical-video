import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "channel-slate-evidence"
    / "scripts"
    / "check_evidence.py"
)

HEADER = (
    "| id | file | loại | mục đích | câu cần pick | ref | rủi ro | đọc được ở 9:16 | claim | ghi chú |\n"
    "|---|---|---|---|---|---|---|---|---|---|\n"
)


def load_checker():
    spec = importlib.util.spec_from_file_location("check_evidence", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CheckEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_checker()

    def test_good_table_exits_zero(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "e01.png").write_bytes(b"png")
            text = HEADER + "| e01 | e01.png | chân dung | ảnh | — | Commons, CC BY-SA 4.0 | thấp | không cần | c01 | chụp 1993 |\n"
            path = root / "evidence.md"
            path.write_text(text, encoding="utf-8")
            self.assertEqual(self.mod.main(["check_evidence.py", str(path)]), 0)

    def test_chu_without_pick_exits_one(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "e01.png").write_bytes(b"png")
            text = HEADER + "| e01 | e01.png | trang | chữ | — | Fedlex | thấp | có | c01 | |\n"
            path = root / "evidence.md"
            path.write_text(text, encoding="utf-8")
            self.assertEqual(self.mod.main(["check_evidence.py", str(path)]), 1)

    def test_missing_file_exits_two(self):
        self.assertEqual(self.mod.main(["check_evidence.py", "/tmp/no-such-evidence.md"]), 2)


if __name__ == "__main__":
    unittest.main()
