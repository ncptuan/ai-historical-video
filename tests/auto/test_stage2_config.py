"""Cấu hình giai đoạn 2 nhất quán: mỗi bước có skill thật hoặc lệnh run trỏ tới file có thật; workflow khai đúng bước."""
import json
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


class Stage2Config(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "working-space/tools/auto/stages.json"), encoding="utf-8") as f:
            self.st = json.load(f)["2"]

    def test_steps_have_skill_or_run(self):
        for s in self.st["steps"]:
            if s.get("run"):
                script = s["run"].split()[1]
                self.assertTrue(os.path.exists(os.path.join(ROOT, script)), script)
            else:
                self.assertTrue(os.path.isdir(os.path.join(ROOT, ".agents/skills", s["skill"])), s["name"])

    def test_workflow_lists_every_step(self):
        with open(os.path.join(ROOT, ".github/workflows/stage-2-video.yml"), encoding="utf-8") as f:
            wf = f.read()
        for s in self.st["steps"]:
            self.assertIn(s["name"], wf)

    def test_voice_config_complete(self):
        with open(os.path.join(ROOT, "working-space/channel_planning/auto-workflow.config.json"), encoding="utf-8") as f:
            v = json.load(f)["voice"]
        for k in ("engine", "mode", "voice", "speed", "pause"):
            self.assertIn(k, v)
        self.assertEqual(v["mode"], "async")   # gói Vbee chỉ chạy async

    def test_branch_suffix_matches_trigger(self):
        with open(os.path.join(ROOT, ".github/workflows/stage-2-video.yml"), encoding="utf-8") as f:
            wf = f.read()
        with open(os.path.join(ROOT, "working-space/tools/auto/stages.json"), encoding="utf-8") as f:
            suf1 = json.load(f)["1"]["branch_suffix"]
        self.assertIn("/" + suf1, wf)
        self.assertTrue(re.fullmatch(r"stage-2-[a-z]+", self.st["branch_suffix"]))


if __name__ == "__main__":
    unittest.main()


class Stage2OwnerReview(unittest.TestCase):
    STEPS = ["voice", "align", "plan", "plan-review", "render-prep", "render"]

    def test_cascade_from_earliest_mentioned(self):
        import sys
        sys.path.insert(0, os.path.join(ROOT, "working-space/tools/auto"))
        import owner_review
        p = owner_review.plan("## render-prep\nChương 1, 0:42 lệch.\n\n## plan\nđổi ảnh e17\n", self.STEPS, [self.STEPS])
        self.assertEqual(p["redo"], ["plan", "plan-review", "render-prep", "render"])
        self.assertIn("e17", p["notes"]["plan"])

    def test_template_has_valid_headings_and_is_empty(self):
        import sys
        sys.path.insert(0, os.path.join(ROOT, "working-space/tools/auto"))
        import owner_review
        with open(os.path.join(ROOT, "working-space/docs/templates/owner-review-video.md"), encoding="utf-8") as f:
            self.assertIsNone(owner_review.plan(f.read(), self.STEPS, [self.STEPS]))
