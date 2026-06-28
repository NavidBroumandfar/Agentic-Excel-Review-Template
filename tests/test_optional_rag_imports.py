import tempfile
import unittest
from unittest.mock import patch

from src.ai.review_assistant import ReviewAssistant


class OptionalRagImportTests(unittest.TestCase):
    def test_review_assistant_can_start_when_rag_import_fails(self):
        real_import = __import__

        def fake_import(name, globals=None, locals=None, fromlist=(), level=0):
            if name in {"src.utils.sop_indexer", "utils.sop_indexer"}:
                raise ModuleNotFoundError("No module named 'chromadb'", name="chromadb")
            return real_import(name, globals, locals, fromlist, level)

        with tempfile.TemporaryDirectory() as tmpdir, patch(
            "builtins.__import__", side_effect=fake_import
        ):
            assistant = ReviewAssistant(log_file=f"{tmpdir}/assistant.jsonl")

        self.assertIsNone(assistant.sop_indexer)
        self.assertFalse(assistant.rag_available)

    def test_lmstudio_chat_import_does_not_load_sop_indexer(self):
        real_import = __import__

        def fake_import(name, globals=None, locals=None, fromlist=(), level=0):
            if name in {"src.utils.sop_indexer", "utils.sop_indexer"}:
                raise AssertionError("sop_indexer should not load at module import time")
            return real_import(name, globals, locals, fromlist, level)

        with patch("builtins.__import__", side_effect=fake_import):
            __import__("src.utils.lmstudio_chat", fromlist=["send_message"])


if __name__ == "__main__":
    unittest.main()
