import tempfile
import unittest
from pathlib import Path
from report_md import csv_to_markdown


class ReportTest(unittest.TestCase):
    def test_markdown_table(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "summary.csv"
            p.write_text("item,qty\nKardus,12\n", encoding="utf-8")
            md = csv_to_markdown(str(p), title="Stok")
            self.assertIn("# Stok", md)
            self.assertIn("| Kardus | 12 |", md)


if __name__ == "__main__":
    unittest.main()
