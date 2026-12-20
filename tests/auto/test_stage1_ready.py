import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "working-space", "tools", "auto"))
import check_stage1_ready as g

REVIEW = """| Vòng | Ngày | Script | Tổng | Hook | Hỏng hiểu mở | Cứng mở |
|---|---|---|---|---|---|---|
| 1 | d | h | 7 | 8 | 1 | 3 |
| 2 | d | h | 8 | 8 | 0 | 1 |
"""
CHECK = """| Vòng | Ngày | Số câu | Bịa | Verdict |
|---|---|---|---|---|
| 1 | d | 29 | 0 | chưa |
| 2 | d | 29 | 0 | đủ điều kiện G1 |
"""


class T(unittest.TestCase):
    def test_last_round_review(self):
        r = g.last_round(REVIEW, ["Tổng", "Hỏng hiểu mở"])
        self.assertEqual((g.num(r["Tổng"]), g.num(r["Hỏng hiểu mở"])), (8.0, 0.0))

    def test_last_round_verdict(self):
        r = g.last_round(CHECK, ["Verdict", "Bịa"])
        self.assertIn("đủ điều kiện g1", r["Verdict"].lower())

    def test_first_round_not_used(self):
        t = REVIEW.replace("| 2 | d | h | 8 | 8 | 0 | 1 |\n", "")
        r = g.last_round(t, ["Tổng", "Hỏng hiểu mở"])
        self.assertEqual(g.num(r["Tổng"]), 7.0)


if __name__ == "__main__":
    unittest.main()
