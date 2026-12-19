import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "working-space", "tools", "auto"))
import status as S  # noqa: E402


class StatusTests(unittest.TestCase):
    def setUp(self):
        self.st = S.new_status("PS-03")

    def test_new_has_three_pending_stages(self):
        self.assertEqual(set(self.st["stages"]), {"1", "2", "3"})
        self.assertTrue(all(g["state"] == "pending" for g in self.st["stages"].values()))

    def test_steps_resume(self):
        self.assertFalse(S.is_done(self.st, "1", "research"))
        S.step_done(self.st, "1", "research")
        self.assertTrue(S.is_done(self.st, "1", "research"))
        S.step_pending(self.st, "1", "research")
        self.assertFalse(S.is_done(self.st, "1", "research"))

    def test_quota_blocks_at_once(self):
        self.assertTrue(S.fail(self.st, "1", "quota", "limit"))
        self.assertFalse(S.can_run(self.st, "1"))

    def test_auth_blocks_at_once(self):
        self.assertTrue(S.fail(self.st, "2", "auth"))

    def test_transient_blocks_on_second_failure(self):
        self.assertFalse(S.fail(self.st, "1", "transient", "net"))
        self.assertTrue(S.can_run(self.st, "1"))
        self.assertTrue(S.fail(self.st, "1", "transient", "net"))
        self.assertFalse(S.can_run(self.st, "1"))

    def test_start_refused_when_blocked(self):
        S.fail(self.st, "1", "quota")
        with self.assertRaises(PermissionError):
            S.start(self.st, "1")

    def test_unblock_resets(self):
        S.fail(self.st, "1", "quota")
        S.unblock(self.st, "1")
        self.assertTrue(S.can_run(self.st, "1"))
        self.assertEqual(self.st["stages"]["1"]["failures"], 0)

    def test_review_resets_failures_and_keeps_pr(self):
        S.fail(self.st, "1", "transient")
        S.review(self.st, "1", branch="ps-03/stage-1-script", pr="u")
        g = self.st["stages"]["1"]
        self.assertEqual((g["state"], g["failures"], g["pr"]), ("awaiting_review", 0, "u"))

    def test_bad_stage(self):
        with self.assertRaises(ValueError):
            S.stage(self.st, "9")

    def test_cli_roundtrip_and_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "status.json")
            self.assertEqual(S.main(["init", f, "--episode", "PS-03"]), 0)
            self.assertEqual(S.main(["start", f, "--stage", "1"]), 0)
            self.assertEqual(S.main(["step-done", f, "--stage", "1", "--step", "research"]), 0)
            self.assertEqual(S.main(["is-done", f, "--stage", "1", "--step", "research"]), 0)
            self.assertEqual(S.main(["is-done", f, "--stage", "1", "--step", "write"]), 1)
            self.assertEqual(S.main(["fail", f, "--stage", "1", "--kind", "quota"]), 5)
            self.assertEqual(S.main(["can-run", f, "--stage", "1"]), 5)
            self.assertEqual(S.main(["unblock", f, "--stage", "1"]), 0)
            self.assertEqual(S.main(["can-run", f, "--stage", "1"]), 0)


if __name__ == "__main__":
    unittest.main()
