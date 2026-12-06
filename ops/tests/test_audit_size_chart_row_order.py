import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_localized_size_chart_variant_mapping as m  # noqa: E402


def table(rows, tid="size-chart"):
    def tr(cells, tag):
        return "<tr>" + "".join("<%s>%s</%s>" % (tag, c, tag) for c in cells) + "</tr>"
    return '<table id="%s">%s</table>' % (tid, tr(rows[0], "th") + "".join(tr(r, "td") for r in rows[1:]))


SOURCE = table([
    ["Size", "Length (cm / in)"],
    ["Baby 6-9 months", "41 cm / 16.1 in"],
    ["Baby 9-12 months", "44 cm / 17.3 in"],
    ["Child 1 year", "37 cm / 14.6 in"],
    ["Child 2 years", "39 cm / 15.4 in"],
    ["Father M", "70 cm / 27.6 in"],
])


class RowOrder(unittest.TestCase):
    def test_aligned_translation_passes(self):
        es = table([
            ["Talla", "Largo (cm / in)"],
            ["Bebé de 6 a 9 meses", "41 cm / 16.1 in"],
            ["Bebé de 9 a 12 meses", "44 cm / 17.3 in"],
            ["Infantil 1 año", "37 cm / 14.6 in"],
            ["Infantil 2 años", "39 cm / 15.4 in"],
            ["Papá M", "70 cm / 27.6 in"],
        ])
        self.assertEqual(m.row_order_issues(SOURCE, es), [])

    def test_labels_shifted_two_rows_fail(self):
        # Live 2026-12-06 (ctrl-c /es): labels slid down, measurements stayed.
        es = table([
            ["Talla", "Largo (cm / in)"],
            ["Infantil 1 año", "41 cm / 16.1 in"],
            ["Infantil 2 años", "44 cm / 17.3 in"],
            ["Infantil 3 años", "37 cm / 14.6 in"],
            ["Infantil 4 años", "39 cm / 15.4 in"],
            ["Papá M", "70 cm / 27.6 in"],
        ])
        issues = m.row_order_issues(SOURCE, es)
        self.assertTrue(issues)
        self.assertIn("row1:label", issues[0])

    def test_decimal_comma_and_word_numbers_pass(self):
        nl = table([
            ["Maat", "Lengte (cm/inch)"],
            ["Baby 6-9 maanden", "41 cm/16,1 inch"],
            ["Baby 9-12 maanden", "44 cm/17,3 inch"],
            ["Kind 1 jaar", "37 cm/14,6 inch"],
            ["Kind 2 jaar", "39 cm/15,4 inch"],
            ["Papa M", "70 cm/27,6 inch"],
        ])
        self.assertEqual(m.row_order_issues(SOURCE, nl), [])
        ar = table([
            ["المقاس", "الطول"],
            ["طفل 6-9 أشهر", "41 سم / 16.1 بوصة"],
            ["طفل 9-12 شهرا", "44 سم / 17.3 بوصة"],
            ["للأطفال عمر 1 سنة", "37 سم / 14.6 بوصة"],
            ["للأطفال عمر سنتين", "39 سم / 15.4 بوصة"],
            ["الأب M", "70 سم / 27.6 بوصة"],
        ])
        self.assertEqual(m.row_order_issues(SOURCE, ar), [])

    def test_measurement_moved_fails(self):
        de = table([
            ["Größe", "Länge"],
            ["Baby 6-9 Monate", "44 cm / 17.3 in"],
            ["Baby 9-12 Monate", "41 cm / 16.1 in"],
            ["Kind 1 Jahr", "37 cm / 14.6 in"],
            ["Kind 2 Jahre", "39 cm / 15.4 in"],
            ["Papa M", "70 cm / 27.6 in"],
        ])
        self.assertIn("row1:cell1", m.row_order_issues(SOURCE, de)[0])

    def test_row_count_mismatch_fails(self):
        short = table([["Talla", "Largo"], ["Infantil 1 año", "37 cm / 14.6 in"]])
        self.assertIn("row_count", m.row_order_issues(SOURCE, short)[0])


if __name__ == "__main__":
    unittest.main()
