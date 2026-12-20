import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "working-space", "tools", "auto"))
import owner_review as o

STEPS = "research research-review evidence evidence-review outline outline-review write".split()


class T(unittest.TestCase):
    def test_empty_template_is_none(self):
        self.assertIsNone(o.plan("## research\n<!-- x -->\n\n## write\n", STEPS))

    def test_cascade_from_earliest(self):
        p = o.plan("## write\nGiọng nhẹ\n## outline\nĐổi sợi dây\n## chung\nNgắn gọn", STEPS)
        self.assertEqual(p["first"], "outline")
        self.assertEqual(p["redo"], ["outline", "outline-review", "write"])
        self.assertIn("Đổi sợi dây", p["notes"]["outline"])
        self.assertIn("Ngắn gọn", p["notes"]["outline"])
        self.assertIn("Giọng nhẹ", p["notes"]["write"])
        self.assertIn("Các bước trước", p["notes"]["outline-review"])

    def test_unknown_heading_rejected(self):
        with self.assertRaises(ValueError):
            o.plan("## outlin\nx", STEPS)

    def test_comment_ignored(self):
        p = o.plan("## evidence\n<!-- bỏ -->\nThêm c15\n", STEPS)
        self.assertEqual(p["notes"]["evidence"], "Thêm c15")


class Review(unittest.TestCase):
    ST = "evidence evidence-review script viewer-review honesty-check apply-review".split()
    G = [["evidence", "evidence-review"], ["script", "viewer-review", "honesty-check", "apply-review"]]
    IGN = ["research", "research-review", "outline", "outline-review"]

    def test_tracks_independent(self):
        p = o.plan("## viewer-review\nChấm lại", self.ST, self.G, self.IGN, {"write": "script"})
        self.assertEqual(p["redo"], ["viewer-review", "honesty-check", "apply-review"])

    def test_alias_and_ignore(self):
        t = "## research\nx\n## evidence\nThêm ảnh\n## write\nSửa chương 1\n"
        p = o.plan(t, self.ST, self.G, self.IGN, {"write": "script"})
        self.assertEqual(p["redo"], ["evidence", "evidence-review", "script", "viewer-review", "honesty-check", "apply-review"])
        self.assertIn("Sửa chương 1", p["notes"]["script"])
        self.assertEqual(p["ignored"], ["research"])

    def test_unknown_still_rejected(self):
        with self.assertRaises(ValueError):
            o.plan("## outlin\nx", self.ST, self.G, self.IGN)


if __name__ == "__main__":
    unittest.main()
