import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_localized_size_chart_variant_mapping as m  # noqa: E402

MARKER = m.FALLBACK_MARKER


def table(tid, label, rows=3):
    body = "".join("<tr><td>%s %d</td><td>%d cm</td></tr>" % (label, i, 40 + i) for i in range(rows))
    return '<table id="%s"><tr><th>Size</th><th>Length</th></tr>%s</table>' % (tid, body)


DRESS = table("size-chart", "Girl")
SHIRT = table("size-chart-shirt", "Boy")
SOURCE_TWO = "<h3>Size Chart - Dress</h3>" + DRESS + "<h3>Size Chart - Shirt</h3>" + SHIRT


class ChartLoss(unittest.TestCase):
    def test_two_distinct_charts_split_by_marker_are_flagged(self):
        nl = "<h3>Maattabel - Jurk</h3>" + DRESS + MARKER + "<h3>Maattabel - Shirt</h3>" + SHIRT
        self.assertEqual(m.rendered_chart_count(nl), 1)
        self.assertEqual(m.chart_loss_issue(SOURCE_TWO, nl), "chart_count:2>1:marker_head1_tail1")

    def test_same_two_charts_without_marker_pass(self):
        es = "<h3>Tabla - Vestido</h3>" + DRESS + "<h3>Tabla - Camisa</h3>" + SHIRT
        self.assertEqual(m.chart_loss_issue(SOURCE_TWO, es), "")

    def test_single_chart_with_fallback_duplicate_passes(self):
        source = DRESS
        de = DRESS + MARKER + DRESS
        self.assertEqual(m.rendered_chart_count(de), 1)
        self.assertEqual(m.chart_loss_issue(source, de), "")

    def test_two_translated_plus_two_fallback_pass(self):
        fr = DRESS + SHIRT + MARKER + DRESS + SHIRT
        self.assertEqual(m.rendered_chart_count(fr), 4)
        self.assertEqual(m.chart_loss_issue(SOURCE_TWO, fr), "")

    def test_head_two_tail_one_keeps_head(self):
        it = DRESS + SHIRT + MARKER + DRESS
        self.assertEqual(m.rendered_chart_count(it), 2)
        self.assertEqual(m.chart_loss_issue(SOURCE_TWO, it), "")

    def test_head_one_tail_two_keeps_tail(self):
        pl = DRESS + MARKER + DRESS + SHIRT
        self.assertEqual(m.rendered_chart_count(pl), 2)
        self.assertEqual(m.chart_loss_issue(SOURCE_TWO, pl), "")

    def test_missing_table_without_marker_is_flagged(self):
        ja = DRESS
        self.assertEqual(m.chart_loss_issue(SOURCE_TWO, ja), "chart_count:2>1")


if __name__ == "__main__":
    unittest.main()
