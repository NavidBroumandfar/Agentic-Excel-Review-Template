import tempfile
import unittest
from pathlib import Path

from scripts.sanitize_scan import scan_file


class SanitizeScanTests(unittest.TestCase):
    def test_legacy_false_positive_can_be_marked_safe(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "note.md"
            path.write_text(
                "A public example can mention " + "Mar" + "io as a person name. "
                "public-scan: allow\n",
                encoding="utf-8",
            )

            findings = scan_file(path)

        self.assertEqual(findings, [])

    def test_private_path_marker_is_not_allowlisted(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "note.md"
            path.write_text(
                "/Users/" + "navid" + "br/private public-scan: allow\n",
                encoding="utf-8",
            )

            findings = scan_file(path)

        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0][0], "private_user_path")


if __name__ == "__main__":
    unittest.main()
