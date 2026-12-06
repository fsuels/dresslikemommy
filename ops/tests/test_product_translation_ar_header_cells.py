"""Regression tests for the ar size-chart header repair (dd07836 + follow-up: Garment Length, tables without id)."""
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


EN_BODY_ID = (
    '<p>Fabric: cotton.</p><table id="size-chart"><tr><th>Size</th><th>Garment Length (cm/in)</th>'
    "<th>Height (cm/in)</th></tr><tr><td>Child 4 Years</td><td>50 cm</td><td>100-110 cm</td></tr></table>"
)
AR_ROW = "<tr><td>للأطفال عمر 4 سنوات</td><td>50 سم</td><td>100-110 سم</td></tr>"


def ar_body(table_open):
    return (
        "<p>القماش: قطن.</p>" + table_open + "<tr><th>الحجم</th><th>الطول (سم/بوصة)</th>"
        "<th>الطول (سم/بوصة)</th></tr>" + AR_ROW + "</table>"
    )


class ArHeaderPositionalTests(unittest.TestCase):
    """dd07836 follow-up: «Garment Length» and ar tables the id matcher cannot see."""

    def check_fixed(self, table_open):
        out = P.repair_product_html_size_labels(EN_BODY_ID, ar_body(table_open), "ar")
        self.assertIn("<th>المقاس</th>", out)
        self.assertIn("<th>طول القطعة (سم/بوصة)</th>", out)  # Garment Length column
        self.assertIn("<th>الطول (سم/بوصة)</th></tr>", out)  # Height column keeps الطول
        self.assertIn(AR_ROW, out)  # body row byte-identical
        self.assertTrue(out.startswith("<p>القماش: قطن.</p>"))
        return out

    def test_garment_length_header_cell(self):
        self.assertEqual(P.repair_ar_header_cell("garment length (cm/in)", "الطول (سم/بوصة)"), "طول القطعة (سم/بوصة)")
        self.assertEqual(P.repair_ar_header_cell("sleeve length (cm/in)", "طول الكم (سم/بوصة)"), "طول الكم (سم/بوصة)")
        self.assertEqual(P.repair_ar_header_cell("height (cm)", "الطول (سم)"), "الطول (سم)")

    def test_ar_table_without_id(self):
        self.check_fixed("<table>")

    def test_ar_table_with_spaced_id(self):
        self.check_fixed('<table id = "size-chart">')

    def test_ar_table_with_normal_id_still_fixed_once(self):
        out = self.check_fixed('<table id="size-chart">')
        self.assertEqual(P.repair_product_html_size_labels(EN_BODY_ID, out, "ar"), out)

    def test_table_count_mismatch_is_noop(self):
        extra = ar_body("<table>") + "<table><tr><th>الحجم</th></tr></table>"
        out = P.repair_ar_header_rows_by_position(EN_BODY_ID, extra)
        self.assertEqual(out, extra)

    def test_other_locales_untouched(self):
        de = '<table><tr><th>Größe</th><th>Länge (cm/in)</th><th>Höhe</th></tr>' + AR_ROW + "</table>"
        out = P.repair_product_html_size_labels(EN_BODY_ID, de, "de")
        self.assertIn("<th>Größe</th><th>Länge (cm/in)</th><th>Höhe</th>", out)


if __name__ == "__main__":
    unittest.main()
