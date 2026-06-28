import os
import tempfile
import unittest
from unittest.mock import patch

from src.utils.config_loader import load_config


class ConfigLoaderTests(unittest.TestCase):
    def test_load_config_uses_defaults_when_file_missing(self):
        env = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith("EXCEL_REVIEW_")
        }
        with tempfile.TemporaryDirectory() as tmpdir, patch.dict(os.environ, env, clear=True):
            cfg = load_config(f"{tmpdir}/missing.json")

        self.assertEqual(cfg.input_file, "data/Sample_Review_Workbook.xlsx")
        self.assertEqual(cfg.sheet_name, "ReviewSheet")
        self.assertEqual(cfg.out_dir, "out")
        self.assertEqual(cfg.preview_rows, 200)

    def test_load_config_applies_environment_overrides(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = f"{tmpdir}/config.json"
            with open(config_path, "w", encoding="utf-8") as f:
                f.write(
                    '{"input_file": "data/original.xlsx", "sheet_name": "Original", "out_dir": "out", "preview_rows": 10}'
                )

            overrides = {
                "EXCEL_REVIEW_INPUT_FILE": "data/from-env.xlsx",
                "EXCEL_REVIEW_SHEET_NAME": "EnvSheet",
                "EXCEL_REVIEW_OUT_DIR": "env-out",
                "EXCEL_REVIEW_PREVIEW_ROWS": "25",
            }
            with patch.dict(os.environ, overrides, clear=False):
                cfg = load_config(config_path)

        self.assertEqual(cfg.input_file, "data/from-env.xlsx")
        self.assertEqual(cfg.sheet_name, "EnvSheet")
        self.assertEqual(cfg.out_dir, "env-out")
        self.assertEqual(cfg.preview_rows, 25)


if __name__ == "__main__":
    unittest.main()
