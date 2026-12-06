import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = os.path.join(ROOT, "skills", "korean-blog-voice", "scripts", "check_voice.py")
SAMPLES = os.path.join(ROOT, "tests", "samples")


def run(name, genre="info"):
    out = subprocess.run(
        [sys.executable, CHECK, os.path.join(SAMPLES, name), "--genre", genre, "--json"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    return json.loads(out)


def ai_flags(result):
    return [c["지표"] for c in result["checks"] if c["판정"] == "AI 쪽"]


class CheckVoiceTest(unittest.TestCase):
    def test_json_shape(self):
        r = run("human_style.md")
        self.assertIn("metrics", r)
        self.assertTrue(r["checks"], "baselines.json must load")

    def test_ai_sample_flags_more_than_human_sample(self):
        ai, human = ai_flags(run("ai_style.md")), ai_flags(run("human_style.md"))
        self.assertGreater(len(ai), len(human), f"ai={ai} human={human}")

    def test_advice_density_is_flagged_in_ai_sample(self):
        self.assertTrue(any("권유" in f for f in ai_flags(run("ai_style.md"))))

    def test_all_genres_run(self):
        for g in ["info", "review", "diary", "all"]:
            self.assertTrue(run("human_style.md", g)["checks"])


if __name__ == "__main__":
    unittest.main()
