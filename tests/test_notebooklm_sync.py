import unittest
from unittest.mock import patch

from scripts.sync_notebooklm import source_payload, add_source


class NotebookSourcePayloadTests(unittest.TestCase):
    def test_markdown_source_payload_is_explicit(self):
        payload = source_payload("2ex-lab package", "# Original synthesis\n\nDOI: https://doi.org/10.1002/dys.70050")
        self.assertEqual(payload["mime_type"], "text/markdown")
        self.assertIn("text_content", payload)
        self.assertNotIn("web_content", payload)

    def test_empty_or_oversized_manifest_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            source_payload("empty", "  ")
        with self.assertRaisesRegex(ValueError, "exceeds"):
            source_payload("large", "x" * 1_000_001)

    def test_existing_source_is_not_duplicated(self):
        existing = [{"displayName": "2ex-lab package"}]
        with patch("scripts.sync_notebooklm.api_request") as request, patch("scripts.sync_notebooklm.wait_for_source") as wait:
            result = add_source("notebooks/test", "2ex-lab package", "token", "project", existing,
                                {"text_content": {"content": "safe"}})
        self.assertIsNone(result)
        request.assert_not_called()
        wait.assert_not_called()

    def test_new_source_is_created_and_polled(self):
        existing = []
        created = {"name": "notebooks/test/sources/source-1"}
        active = {"name": created["name"], "displayName": "2ex-lab package", "state": "ACTIVE"}
        with patch("scripts.sync_notebooklm.api_request", return_value=created) as request, patch(
            "scripts.sync_notebooklm.wait_for_source", return_value=active
        ) as wait:
            result = add_source("notebooks/test", "2ex-lab package", "token", "project", existing,
                                {"text_content": {"content": "safe"}})
        self.assertEqual(result["state"], "ACTIVE")
        request.assert_called_once()
        wait.assert_called_once_with(created["name"], "token", "project")


if __name__ == "__main__":
    unittest.main()
