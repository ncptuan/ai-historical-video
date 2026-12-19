import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "working-space", "tools", "auto"))
import set_status as SS  # noqa: E402
import run_step as RS  # noqa: E402

TABLE = """intro

| ID | # | Câu chuyện | Status | Link |
|---|---|---|---|---|
| PS-01 | 1 | **A** | ✍️ có kịch bản | x |
| PS-02 | 2 | **B** | ⬜ chưa làm | |
"""


class SetStatusTests(unittest.TestCase):
    def test_changes_only_target_row(self):
        out = SS.set_status(TABLE, "PS-02", "✍️ có kịch bản")
        self.assertIn("| PS-02 | 2 | **B** | ✍️ có kịch bản | |", out)
        self.assertIn("| PS-01 | 1 | **A** | ✍️ có kịch bản | x |", out)
        self.assertEqual(out.count("⬜"), 0)

    def test_unknown_id(self):
        with self.assertRaises(KeyError):
            SS.set_status(TABLE, "PS-99", "x")

    def test_real_planning_file_has_dryrun_fixture(self):
        p = os.path.join(os.path.dirname(__file__), "fixtures", "dryrun_planning.md")
        text = open(p, encoding="utf-8").read()
        self.assertIn("✍️", SS.set_status(text, "PS-99", "✍️ có kịch bản"))


class RunStepTests(unittest.TestCase):
    def test_dry_run_writes_placeholder_and_log(self):
        with tempfile.TemporaryDirectory() as d:
            os.environ["DRY_RUN"] = "1"
            try:
                self.assertEqual(RS.main(["--stage", "1", "--step", "research", "--episode", "PS-99", "--root", d]), 0)
                self.assertEqual(RS.main(["--stage", "1", "--step", "write", "--episode", "PS-99", "--root", d]), 0)
            finally:
                del os.environ["DRY_RUN"]
            base = os.path.join(d, "working-space", "episodes", "scenario", "PS-99")
            self.assertTrue(os.path.exists(os.path.join(base, "auto-dryrun", "research.md")))
            log = open(os.path.join(base, "decision-log.md"), encoding="utf-8").read()
            self.assertEqual(log.count("(DRY-RUN)"), 2)

    def test_classify_errors(self):
        self.assertEqual(RS.classify("Claude AI usage limit reached|1760000000"), "quota")
        self.assertEqual(RS.classify("API Error: 429 rate limit"), "quota")
        self.assertEqual(RS.classify("Invalid API key · Please run /login"), "auth")
        self.assertEqual(RS.classify("fetch failed: ECONNRESET"), "transient")
        self.assertEqual(RS.classify("không rõ"), "other")

    def test_strip_env_removes_secrets_keeps_oauth(self):
        for k in ("R2_BUCKET", "R2_SECRET_ACCESS_KEY", "VBEE_TOKEN", "GH_TOKEN", "GITHUB_TOKEN", "ACTIONS_RUNTIME_TOKEN"):
            self.assertTrue(RS.STRIP_ENV.match(k), k)
        for k in ("CLAUDE_CODE_OAUTH_TOKEN", "PATH", "HOME"):
            self.assertFalse(RS.STRIP_ENV.match(k), k)

    def test_unknown_step(self):
        self.assertEqual(RS.main(["--stage", "1", "--step", "nope", "--episode", "X"]), 2)


if __name__ == "__main__":
    unittest.main()
