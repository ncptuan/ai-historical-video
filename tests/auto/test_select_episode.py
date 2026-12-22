import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "working-space" / "tools" / "auto" / "select_episode.py"
ROOT = Path(__file__).resolve().parents[2]


def load():
    spec = importlib.util.spec_from_file_location("select_episode", SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


TABLE = """# Kế hoạch

Văn bản trước bảng.

| ID | # | Điểm | Câu chuyện | Status | Link |
|---|---|---|---|---|---|
| PS-01 | 1 | 19 | **Swatch** | ✍️ có kịch bản | x |
| PS-02 | 2 | 18 | **Lange** | 🎬 đang dựng | |
| PS-03 | 3 | 18 | **Zenith** | ⏸ tạm hoãn | |
| PS-06 | 6 | 17 | **ETA vs COMCO** | ⬜ chưa làm | |
| PS-10 | 10 | 15 | **Rolex** | ⬜ chưa làm | |
"""


class SelectEpisodeTest(unittest.TestCase):
    def setUp(self):
        self.m = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.f1 = self.dir / "phrase_01.md"
        self.f1.write_text(TABLE, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_parses_rows_and_strips_markup(self):
        rows = self.m.parse_table(TABLE)
        self.assertEqual([r["id"] for r in rows], ["PS-01", "PS-02", "PS-03", "PS-06", "PS-10"])
        self.assertEqual(rows[3]["title"], "ETA vs COMCO")

    def test_picks_first_available_and_skips_deferred(self):
        code, res = self.m.select([self.f1])
        self.assertEqual(code, 0)
        self.assertEqual(res["id"], "PS-06")
        self.assertFalse(res["forced"])

    def test_moves_to_next_file_when_first_is_exhausted(self):
        done = TABLE.replace("⬜ chưa làm", "✅ xong")
        self.f1.write_text(done, encoding="utf-8")
        f2 = self.dir / "phrase_02.md"
        f2.write_text(TABLE.replace("PS-", "PX-"), encoding="utf-8")
        code, res = self.m.select([self.f1, f2])
        self.assertEqual((code, res["id"]), (0, "PX-06"))

    def test_none_available(self):
        self.f1.write_text(TABLE.replace("⬜ chưa làm", "⏸ tạm hoãn"), encoding="utf-8")
        code, msg = self.m.select([self.f1])
        self.assertEqual(code, 3)
        self.assertIn("hết tập", msg)

    def test_forced_episode_ignores_deferred_status(self):
        code, res = self.m.select([self.f1], episode="PS-03")
        self.assertEqual(code, 0)
        self.assertTrue(res["forced"])
        self.assertTrue(res["status_before"].startswith("⏸"))

    def test_forced_unknown_episode_is_an_error(self):
        code, msg = self.m.select([self.f1], episode="PS-99")
        self.assertEqual(code, 2)

    def test_open_branches_block_automatic_pick_only(self):
        code, msg = self.m.select([self.f1], branches=["ps-06/stage-1-script"])
        self.assertEqual(code, 4)
        code, res = self.m.select([self.f1], episode="PS-10", branches=["ps-06/stage-1-script"])
        self.assertEqual(code, 0)

    def test_merged_branches_are_not_open(self):
        import subprocess, unittest.mock as mock
        ls = "aaa\trefs/heads/ps-06/stage-1-script\nbbb\trefs/heads/ps-06/stage-3-publish\nccc\trefs/heads/ps-10/stage-1-script\n"
        with mock.patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 0, ls, "")):
            got = self.m.open_branches(".", merged=lambda b, root: b.startswith("ps-06/"))
        self.assertEqual(got, ["ps-10/stage-1-script"])

    def test_unknown_merge_state_counts_as_open(self):
        import subprocess, unittest.mock as mock
        with mock.patch.object(subprocess, "run", side_effect=FileNotFoundError("gh")):
            self.assertFalse(self.m.pr_merged("ps-06/stage-1-script"))

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            self.m.select([self.dir / "nope.md"])

    def test_real_planning_file_picks_group_a(self):
        cfg = json.loads((ROOT / "working-space/channel_planning/auto-workflow.config.json").read_text(encoding="utf-8"))
        files = [ROOT / f for f in cfg["planning_files"]]
        code, res = self.m.select(files)
        self.assertEqual(code, 0)
        self.assertIn(res["id"], {"PS-06", "PS-10", "PS-34", "PS-52", "PS-42", "PS-28"})


if __name__ == "__main__":
    unittest.main()
