import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from src.ai.orchestrator import ExcelReviewOrchestrator
from src.ai.review_assistant import ReviewAssistant
from src.utils.config_loader import Config


class OfflineDemoTests(unittest.TestCase):
    def test_review_assistant_offline_demo_is_deterministic(self):
        row = pd.Series(
            {"RecordID": 1, "ReviewComment": "Incorrect item delivered."}
        )
        assistant = ReviewAssistant(enable_rag=False, offline_demo=True)

        first = assistant.infer_reason(row)
        second = assistant.infer_reason(row)

        self.assertEqual(first, second)
        self.assertEqual(first["AI_model_version"], "OfflineDemo-v1")
        self.assertEqual(first["AI_reason"], "Verify fulfillment correction")
        self.assertGreater(first["AI_confidence"], 0.0)

    def test_orchestrator_offline_demo_skips_lm_studio_and_rag(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            workbook = Path(tmpdir) / "sample.xlsx"
            out_dir = Path(tmpdir) / "out"
            df = pd.DataFrame(
                [
                    {
                        "RecordID": 1,
                        "ReviewComment": "Billing discrepancy resolved.",
                        "Status": "Closed",
                    },
                    {
                        "RecordID": 2,
                        "ReviewComment": "Product quality concern.",
                        "Status": "Open",
                    },
                ]
            )
            df.to_excel(workbook, sheet_name="ReviewSheet", index=False)
            cfg = Config(
                input_file=str(workbook),
                sheet_name="ReviewSheet",
                out_dir=str(out_dir),
                preview_rows=10,
            )

            with patch.object(
                ReviewAssistant,
                "_call_lm_studio",
                side_effect=AssertionError("offline demo must not call LM Studio"),
            ), patch(
                "src.ai.orchestrator._load_sop_indexer_class",
                side_effect=AssertionError("offline demo must not load RAG"),
            ):
                result = ExcelReviewOrchestrator(
                    config=cfg, offline_demo=True
                ).run_demo(sample_size=2)

            output = pd.read_csv(result["output_file"])

        self.assertEqual(result["rows_processed"], 2)
        self.assertEqual(result["mode"], "offline_demo")
        self.assertIn("AI_SuggestedAction", output.columns)
        self.assertEqual(set(output["AI_ModelVersion"]), {"OfflineDemo-v1"})


if __name__ == "__main__":
    unittest.main()
