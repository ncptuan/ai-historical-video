import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "working-space", "tools", "auto"))
import check_voice_ready as c


def make(text, pron="{}"):
    d = tempfile.mkdtemp()
    sec = f"{d}/working-space/episodes/scenario/PS-X/script/section_01"
    os.makedirs(sec)
    os.makedirs(f"{d}/working-space/tools/voice")
    open(f"{d}/working-space/tools/voice/pronounce.json", "w").write(pron)
    open(f"{sec}/script.vi.txt", "w", encoding="utf-8").write(text)
    return d


class T(unittest.TestCase):
    def test_ok(self):
        d = make("Narrator: [steady] Hãng Swatch bán bộ máy. Theo báo, Nivarox giao linh kiện.\n", '{"Swatch":"x","Nivarox":"y"}')
        e, w, _ = c.check(d, "PS-X")
        self.assertEqual((e, w), ([], []))

    def test_hard_errors(self):
        d = make("Narrator: [steady] Có 12 người. TODO\nsai dạng\n")
        e, _, _ = c.check(d, "PS-X")
        self.assertEqual(len(e), 3)

    def test_unknown_name_warns_but_sentence_start_does_not(self):
        d = make("Narrator: [steady] Theo báo, Sellita bán nhiều.\n")
        e, w, _ = c.check(d, "PS-X")
        self.assertEqual(e, [])
        self.assertEqual(len(w), 1)
        self.assertIn("Sellita", w[0])


if __name__ == "__main__":
    unittest.main()
