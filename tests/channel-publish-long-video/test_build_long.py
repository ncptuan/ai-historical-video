import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / ".git").exists() or (p / "_bmad").is_dir())
SCRIPT = ROOT / ".agents/skills/channel-publish-long-video/scripts/build_long.py"
PILLAR = ROOT / "working-space/tools/render/pillarbox.sh"

spec = importlib.util.spec_from_file_location("build_long", SCRIPT)
bl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bl)


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, encoding="utf-8", check=False)


def ffprobe(f: Path) -> dict:
    return bl.probe(f)


class TaglineTest(unittest.TestCase):
    def test_short_title_stays_one_line(self) -> None:
        self.assertEqual(bl.split_tagline("Ngắn thôi"), "Ngắn thôi")

    def test_title_splits_near_the_middle(self) -> None:
        self.assertEqual(bl.split_tagline("Swatch có thật sự cứu ngành đồng hồ Thụy Sĩ?"), "Swatch có thật sự cứu|ngành đồng hồ Thụy Sĩ?")

    def test_title_too_long_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            bl.split_tagline("một hai ba bốn năm sáu bảy tám chín mười mười_một mười_hai mười_ba mười_bốn")


class StampTest(unittest.TestCase):
    def test_reads_description_chapter_stamps(self) -> None:
        text = "Mô tả\n0:00 Chương 1\n2:44 Chương 2\n1:02:03 Chương 3\nkhông phải mốc 5:00xyz"
        self.assertEqual(bl.description_stamps(text), [0, 164, 3723])

    def test_label(self) -> None:
        self.assertEqual(bl.stamp_label(270.18), "4:30")


class PillarboxTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def clip(self, name: str, size: str) -> Path:
        f = self.root / name
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=s={size}:d=1:r=30", "-f", "lavfi", "-i", "sine=d=1",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(f)], check=True)
        return f

    def test_vertical_clip_becomes_landscape_tv_range(self) -> None:
        src, out = self.clip("v.mp4", "1080x1920"), self.root / "o.mp4"
        r = subprocess.run(["sh", str(PILLAR), str(src), str(out)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        p = ffprobe(out)
        self.assertEqual((p["size"], p["v"]["pix_fmt"], p["v"].get("color_range")), ("1920,1080", "yuv420p", "tv"))
        self.assertIsNotNone(p["a"])
        self.assertAlmostEqual(p["dur"], 1.0, delta=0.15)

    def test_wrong_input_size_fails_with_a_message(self) -> None:
        src = self.clip("h.mp4", "1280x720")
        r = subprocess.run(["sh", str(PILLAR), str(src), str(self.root / "o.mp4")], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("1080x1920", r.stderr)


class CliTest(unittest.TestCase):
    def test_unknown_episode_fails_with_one_line(self) -> None:
        r = run("ZZ-99")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stderr.count("\n"), 1, r.stderr)
        self.assertIn("không thấy", r.stderr)


if __name__ == "__main__":
    unittest.main()
