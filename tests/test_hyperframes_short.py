import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.build_hyperframes_short import _transcript_timings, parse_short, render_project

SOURCE = Path(__file__).parent.parent / "docs/shorts/short-001-o-que-e-dupla-excepcionalidade.md"


class HyperFramesShortTests(unittest.TestCase):
    def setUp(self):
        self.markdown = SOURCE.read_text(encoding="utf-8")
        self.spoken, self.visual = parse_short(self.markdown)

    def test_parses_matching_script_and_storyboard_units(self):
        self.assertEqual(len(self.spoken), 9)
        self.assertEqual(len(self.visual), 9)
        self.assertIn("Altas habilidades", self.spoken[0])
        self.assertIn("ALTAS HABILIDADES", self.visual[0])
        self.assertEqual(self.spoken[4], "Uma habilidade pode compensar parcialmente uma dificuldade.")
        self.assertEqual(self.spoken[5], "E uma dificuldade pode esconder parte do potencial.")

    def test_rejects_mismatched_script_and_storyboard(self):
        altered = self.markdown.replace("| 9 | 2ex-lab", "| 10 | 2ex-lab")
        altered = altered.replace(
            "| 10 | 2ex-lab · CIÊNCIA, TECNOLOGIA E EXPERIÊNCIA HUMANA | Assinatura | 2ex-lab. Ciência, tecnologia e experiência humana. |",
            "",
        )
        with self.assertRaisesRegex(ValueError, "preservar integralmente"):
            parse_short(altered)

    def test_generates_vertical_brand_kit_project_and_srt(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "short"
            metadata = render_project(self.spoken, self.visual, output)
            html = (output / "index.html").read_text(encoding="utf-8")
            srt = (output / "captions.srt").read_text(encoding="utf-8")
            self.assertIn('id="short-001" data-composition-id="short-001"', html)
            self.assertIn('data-width="1080" data-height="1920"', html)
            self.assertIn("#EFCD92", html)
            self.assertIn("#1D2321", html)
            self.assertEqual(html.count('class="clip"'), 9)
            self.assertEqual(html.count('data-composition-src="compositions/scene-'), 9)
            self.assertIn("gsap@3.14.2", html)
            self.assertNotIn("fonts.googleapis.com", html)
            self.assertIn("window.__timelines[\"short-001\"]", html)
            self.assertEqual(len(list((output / "compositions").glob("scene-*.html"))), 9)
            scene = (output / "compositions" / "scene-01.html").read_text(encoding="utf-8")
            self.assertIn('data-composition-id="scene-01"', scene)
            self.assertIn('window.__timelines["scene-01"] = tl;', scene)
            self.assertIn('tl.set("#scene-01-copy", { opacity: 1, y: 0 }, 0);', scene)
            second_scene = (output / "compositions" / "scene-02.html").read_text(encoding="utf-8")
            self.assertIn('tl.fromTo("#scene-02-copy", { opacity: 0, y: 18 },', second_scene)
            self.assertIn("color: var(--ink);", scene)
            self.assertEqual(scene.count("font-size: 28px;"), 2)
            self.assertIn('<section class="scene" data-hold>', scene)
            self.assertIn("font-size: 72px;", scene)
            self.assertNotIn("class=\"signature\"", scene)
            self.assertIn("padding: 0 20% 18%;", scene)
            self.assertIn("window.__timelines = window.__timelines || {}", html)
            self.assertIn("1\n00:00:00,000 -->", srt)
            self.assertEqual(metadata["publication_status"], "internal-review-only")
            self.assertFalse(metadata["publish_authorized"])
            self.assertFalse(metadata["voiceover"]["included"])
            self.assertEqual((output / "narration.txt").read_text(encoding="utf-8"), "\n\n".join(self.spoken) + "\n")


    def test_aligns_scene_boundaries_to_local_word_timestamps(self):
        with tempfile.TemporaryDirectory() as temp:
            transcript = Path(temp) / "transcript.json"
            transcript.write_text(
                """[
                  {"text":"Olá","start":0.2,"end":0.5},
                  {"text":"mundo","start":0.55,"end":0.9},
                  {"text":"Como","start":1.2,"end":1.4},
                  {"text":"você","start":1.42,"end":1.7},
                  {"text":"está","start":1.75,"end":2.0}
                ]""",
                encoding="utf-8",
            )
            timings, coverage = _transcript_timings(
                ["Olá, mundo.", "Como você está?"], transcript, 2.4
            )
            self.assertEqual(coverage, 1.0)
            self.assertEqual(timings[0][0], 0.0)
            self.assertAlmostEqual(timings[0][1], 1.05)
            self.assertAlmostEqual(timings[1][0], 1.05)
            self.assertAlmostEqual(sum(duration for _, duration in timings), 2.4)


    def test_renders_audio_and_script_captions_from_transcript_alignment(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            output = root / "short"
            voiceover = root / "voiceover.wav"
            voiceover.write_bytes(b"test audio placeholder")
            transcript = root / "transcript.json"
            transcript.write_text(
                """[
                  {"text":"Olá","start":0.2,"end":0.5},
                  {"text":"mundo","start":0.55,"end":0.9},
                  {"text":"Como","start":1.2,"end":1.4},
                  {"text":"você","start":1.42,"end":1.7},
                  {"text":"está","start":1.75,"end":2.0}
                ]""",
                encoding="utf-8",
            )
            with patch("scripts.build_hyperframes_short._probe_duration", return_value=2.4):
                metadata = render_project(
                    ["Olá, mundo.", "Como você está?"],
                    ["OLÁ", "COMO VOCÊ ESTÁ"],
                    output,
                    voiceover,
                    transcript,
                )
            html = (output / "index.html").read_text(encoding="utf-8")
            srt = (output / "captions.srt").read_text(encoding="utf-8")
            self.assertIn('id="voiceover" class="clip"', html)
            self.assertIn("data-duration=\\"2.400\\"", html)
            self.assertIn("00:00:00,000 --> 00:00:01,050", srt)
            self.assertIn("00:00:01,050 --> 00:00:02,400", srt)
            self.assertEqual(metadata["caption_timing"], "word-aligned-from-local-asr; human review required")
            self.assertEqual(metadata["transcript_alignment_coverage"], 1.0)
            self.assertEqual((output / "assets" / "voiceover.wav").read_bytes(), b"test audio placeholder")

    def test_rejects_transcript_with_insufficient_script_match(self):
        with tempfile.TemporaryDirectory() as temp:
            transcript = Path(temp) / "transcript.json"
            transcript.write_text(
                """[{"text":"palavras","start":0.1,"end":0.4}]""",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "insuficiente"):
                _transcript_timings(
                    ["Uma frase longa que não corresponde."], transcript, 3.0
                )

    def test_html_escapes_source_text(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "short"
            render_project(["Texto <script>alert(1)</script>"], ["TEXTO <script>"], output)
            scene = (output / "compositions" / "scene-01.html").read_text(encoding="utf-8")
            self.assertIn("&lt;script&gt;", scene)
            self.assertNotIn("<script>alert(1)</script>", scene)


if __name__ == "__main__":
    unittest.main()
