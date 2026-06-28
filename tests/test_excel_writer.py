import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from openpyxl import load_workbook

from src.excel.excel_writer import run_writer


class ExcelWriterTests(unittest.TestCase):
    def test_run_writer_creates_backup_and_new_ai_sheet(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            workbook = Path(tmpdir) / "sample.xlsx"
            input_csv = Path(tmpdir) / "ai.csv"
            log_path = Path(tmpdir) / "writer.jsonl"

            source = pd.DataFrame(
                [{"RecordID": 1, "ReviewComment": "Needs follow-up"}]
            )
            source.to_excel(workbook, sheet_name="ReviewSheet", index=False)

            ai_output = source.assign(
                AI_SuggestedAction="Investigate logistics follow-up",
                AI_Confidence=0.82,
                AI_CommentStandardized="Needs follow-up.",
                AI_RationaleShort="Offline demo rule matched.",
                AI_ModelVersion="OfflineDemo-v1",
            )
            ai_output.to_csv(input_csv, index=False)

            with patch("src.excel.excel_writer.LOG_PATH", str(log_path)):
                event = run_writer(
                    workbook=str(workbook),
                    sheet_in="ReviewSheet",
                    sheet_out_prefix="AI_ReviewSheet",
                    source_cols_csv="RecordID,ReviewComment",
                    from_m1=False,
                    input_csv=str(input_csv),
                )

            wb = load_workbook(workbook)
            backup_exists = Path(event["backup_path"]).exists()
            log_exists = log_path.exists()
            sheetnames = wb.sheetnames
            source_header = wb["ReviewSheet"]["A1"].value
            ai_header = wb[event["new_sheet"]]["C1"].value
            wb.close()

        self.assertTrue(backup_exists)
        self.assertIn("ReviewSheet", sheetnames)
        self.assertIn(event["new_sheet"], sheetnames)
        self.assertTrue(event["new_sheet"].startswith("AI_ReviewSheet_"))
        self.assertEqual(source_header, "RecordID")
        self.assertEqual(ai_header, "AI_SuggestedAction")
        self.assertTrue(log_exists)


if __name__ == "__main__":
    unittest.main()
