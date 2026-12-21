"""Cấu hình giai đoạn 3 nhất quán: mỗi bước có skill thật hoặc lệnh run trỏ tới file có thật; workflow khai đúng bước; mẫu review hợp lệ."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


class Stage3Config(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "working-space/tools/auto/stages.json"), encoding="utf-8") as f:
            self.st = json.load(f)["3"]

    def test_steps_have_skill_or_run(self):
        for s in self.st["steps"]:
            if s.get("run"):
                self.assertTrue(os.path.exists(os.path.join(ROOT, s["run"].split()[1])), s["name"])
            else:
                self.assertTrue(os.path.isdir(os.path.join(ROOT, ".agents/skills", s["skill"])), s["name"])

    def test_workflow_lists_every_step(self):
        with open(os.path.join(ROOT, ".github/workflows/stage-3-publish.yml"), encoding="utf-8") as f:
            wf = f.read()
        for s in self.st["steps"]:
            self.assertIn(s["name"], wf)

    def test_branch_suffix_matches_trigger(self):
        with open(os.path.join(ROOT, ".github/workflows/stage-3-publish.yml"), encoding="utf-8") as f:
            wf = f.read()
        with open(os.path.join(ROOT, "working-space/tools/auto/stages.json"), encoding="utf-8") as f:
            suf2 = json.load(f)["2"]["branch_suffix"]
        self.assertIn("/" + suf2, wf)                       # kích hoạt khi nhánh giai đoạn 2 được merge
        self.assertIn(self.st["branch_suffix"], wf)         # tool job lấy đúng nhánh giai đoạn 3

    def test_done_status_is_finished(self):
        self.assertEqual(self.st["done_status"], "✅ xong")

    def test_review_template_valid_and_empty(self):
        steps = " ".join(s["name"] for s in self.st["steps"])
        p = os.path.join(ROOT, "working-space/docs/templates/owner-review-publish.md")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "working-space/tools/auto/owner_review.py"), "plan", p,
                            "--steps", steps, "--groups", steps], capture_output=True, text=True)
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)   # 3 = mẫu hợp lệ nhưng chưa có mục nào có nội dung


if __name__ == "__main__":
    unittest.main()
