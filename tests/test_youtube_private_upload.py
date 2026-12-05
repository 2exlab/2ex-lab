import unittest
from pathlib import Path

from scripts.upload_youtube_private import metadata_from_package

PACKAGE = Path(__file__).parent.parent / "docs/shorts/short-001-o-que-e-dupla-excepcionalidade.md"


class YouTubePrivateUploadMetadataTests(unittest.TestCase):
    def test_reads_title_description_and_tags_from_editorial_package(self):
        title, description, tags = metadata_from_package(PACKAGE)
        self.assertEqual(title, "O que é dupla excepcionalidade (2e)?")
        self.assertIn("O que significa dupla excepcionalidade (2e)?", description)
        self.assertIn("https://2exlab.github.io/pesquisas/dupla-excepcionalidade-identificacao-e-mascaramento/", description)
        self.assertIn("#DuplaExcepcionalidade", description)
        self.assertIn("dupla excepcionalidade", tags)
        self.assertLessEqual(len(title), 100)
        self.assertLessEqual(len(description), 5000)


if __name__ == "__main__":
    unittest.main()
