import unittest
from unittest.mock import patch

import pandas as pd

from src.ai.review_assistant import ReviewAssistant
from src.ui.analysis_runner import analyze_review_rows


class UIAnalysisRunnerTests(unittest.TestCase):
    def test_offline_demo_adds_display_ready_ai_columns(self):
        df = pd.DataFrame(
            [
                {
                    "RecordID": 1,
                    "ReviewComment": "User reported delay in delivery.",
                    "Status": "Open",
                }
            ]
        )
        progress_updates = []

        with patch.object(
            ReviewAssistant,
            "_call_lm_studio",
            side_effect=AssertionError("offline UI demo must not call LM Studio"),
        ):
            analyzed_df, ai_df = analyze_review_rows(
                df,
                offline_demo=True,
                progress_callback=lambda current, total: progress_updates.append(
                    (current, total)
                ),
            )

        self.assertIn("AI_ReasonSuggestion", analyzed_df.columns)
        self.assertIn("AI_Confidence", analyzed_df.columns)
        self.assertEqual(ai_df.loc[0, "AI_ModelVersion"], "OfflineDemo-v1")
        self.assertEqual(progress_updates, [(1, 1)])


if __name__ == "__main__":
    unittest.main()
