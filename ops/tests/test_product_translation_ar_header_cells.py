"""Regression test for Daddy's ar header-cell repair (daddy-ar-header-pipeline.diff).

Place at ops/tests/test_product_translation_ar_header_cells.py when the diff is committed.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import poll_shopify_product_translations as P  # noqa: E402

EN_TRUNKS = (
    "<table><tr><th>Size</th><th>Waist (cm / in)</th><th>Length (cm / in)</th>"
    "<th>Height Range (cm / in)</th></tr><tr><td>Child 2-3 Years</td><td>45 cm</td>"
    "<td>28 cm</td><td>80-100 cm</td></tr></table>"
)
AR_TRUNKS = (
    "<table><tr><th>الحجم</th><th>الخصر (سم / إنش)</th><th>الطول (سم / إنش)</th>"
    "<th>نطاق الطول (سم / إنش)</th></tr><tr><td>للأولاد عمر 2-3 سنوات</td><td>45 سم</td>"
    "<td>28 سم</td><td>80-100 سم</td></tr></table>"
)
EN_HEIGHT = "<table><tr><th>Size</th><th>Height (cm)</th></tr><tr><td>Child 4 Years</td><td>100</td></tr></table>"
AR_HEIGHT = "<table><tr><th>المقاس</th><th>الطول (سم)</th></tr><tr><td>للأطفال عمر 4 سنوات</td><td>100</td></tr></table>"


class ArHeaderCellTests(unittest.TestCase):
    def test_size_and_garment_length_fixed_rows_untouched(self):
        out = P.repair_ar_table_header_row(EN_TRUNKS, AR_TRUNKS)
        self.assertIn("<th>المقاس</th>", out)
        self.assertIn("<th>طول القطعة (سم / إنش)</th>", out)
        self.assertIn("<th>نطاق الطول (سم / إنش)</th>", out)  # height range untouched
        self.assertEqual(out.split("</tr>", 1)[1], AR_TRUNKS.split("</tr>", 1)[1])  # body rows identical

    def test_body_height_column_keeps_altool(self):
        self.assertEqual(P.repair_ar_table_header_row(EN_HEIGHT, AR_HEIGHT), AR_HEIGHT)

    def test_idempotent(self):
        once = P.repair_ar_table_header_row(EN_TRUNKS, AR_TRUNKS)
        self.assertEqual(P.repair_ar_table_header_row(EN_TRUNKS, once), once)

    def test_column_count_mismatch_is_noop(self):
        short = AR_TRUNKS.replace("<th>نطاق الطول (سم / إنش)</th>", "")
        self.assertEqual(P.repair_ar_table_header_row(EN_TRUNKS, short), short)


    def test_garment_length_header_is_length(self):
        en = EN_TRUNKS.replace("Length (cm / in)", "Garment Length (cm / in)")
        out = P.repair_ar_table_header_row(en, AR_TRUNKS)
        self.assertIn("<th>طول القطعة (سم / إنش)</th>", out)

    def test_spaced_table_id_is_matched(self):
        en = '<div><table id="size-chart">' + EN_TRUNKS[len("<table>"):] + "</div>"
        ar = '<div><table id = "size-chart">' + AR_TRUNKS[len("<table>"):] + "</div>"
        self.assertEqual(len(P.SIZE_CHART_TABLE_RE.findall(ar)), 1)
        out = P.repair_product_html_size_labels(en, ar, "ar")
        self.assertIn("طول القطعة", out)
        self.assertIn("المقاس", out)

if __name__ == "__main__":
    unittest.main()
