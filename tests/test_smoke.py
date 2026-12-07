"""Teste local do caminho FFmpeg -> cortes -> legendas -> template."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg ausente")
class EditingSmokeTest(unittest.TestCase):
    def test_cuts_and_captions_from_synthetic_video(self):
        with tempfile.TemporaryDirectory() as temporary:
            work = Path(temporary)
            source = work / "source.mp4"
            subprocess.run(
                [
                    "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                    "-f", "lavfi", "-i", "testsrc2=size=320x180:rate=25:duration=3",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=3",
                    "-c:v", "libx264", "-c:a", "aac", "-shortest", str(source),
                ],
                check=True,
            )

            cuts = work / "cuts.json"
            cuts.write_text(json.dumps({"keep": [
                {"start": 0.0, "end": 1.0},
                {"start": 2.0, "end": 3.0},
            ]}), encoding="utf-8")
            transcript = work / "transcript_raw.json"
            transcript.write_text(json.dumps({"segments": [{"words": [
                {"word": "Olá", "start": 0.1, "end": 0.4},
                {"word": "<script>alert(1)</script>", "start": 2.1, "end": 2.5},
            ]}]}), encoding="utf-8")

            output = work / "output"
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/apply_cuts.py"),
                 "-i", str(source), "-c", str(cuts), "-t", str(transcript),
                 "-o", str(output)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            duration = float(subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "default=noprint_wrappers=1:nokey=1", str(output / "base_cut.mp4")],
                check=True, capture_output=True, text=True,
            ).stdout)
            self.assertAlmostEqual(duration, 2.0, delta=0.15)

            composition = work / "composition"
            shutil.copytree(ROOT / "templates/shorts-9x16", composition)
            html = composition / "index.html"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/inject_captions.py"),
                 "-c", str(output / "captions_groups.json"), "-f", str(html)],
                check=True, capture_output=True, text=True,
            )
            rendered = html.read_text(encoding="utf-8")
            self.assertIn("&lt;script&gt;", rendered)
            self.assertNotIn("<script>alert(1)</script>", rendered)
            self.assertTrue((composition / "vendor/gsap.min.js").is_file())
            self.assertNotIn("cdn.jsdelivr.net", rendered)

            subprocess.run(
                [sys.executable, str(ROOT / "scripts/apply_cuts.py"),
                 "-i", str(source), "-c", str(cuts), "-t", str(transcript),
                 "-o", str(work / "without_normalization"), "--no-normalize"],
                check=True, capture_output=True, text=True,
            )

            shorts = work / "shorts"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/reframe.py"),
                 "-i", str(output / "base_cut.mp4"), "-o", str(shorts),
                 "-s", "0", "-e", "1", "-t", str(output / "transcript_synced.json")],
                check=True, capture_output=True, text=True,
            )
            self.assertTrue((shorts / "short_base.mp4").is_file())
            self.assertTrue((shorts / "captions.srt").is_file())


if __name__ == "__main__":
    unittest.main()
