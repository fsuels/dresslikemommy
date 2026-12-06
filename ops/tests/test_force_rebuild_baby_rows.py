"""--force-rebuild-size-chart-tables on baby tee sets (Calidad batch 17, 2026-12-06).

Rows must stay aligned by index (Baby rows used to get no label and shift every later row),
a neutral father-and-child shirt set must not be relabelled "boy", and the "Length (cm / in)"
header must be translated.
"""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import poll_shopify_product_translations as p  # noqa: E402

ROWS = [("Baby 6-9 months", "41"), ("Baby 9-12 months", "44")] + [
    (f"Child {n} Year" if n == 1 else f"Child {n} Years", str(36 + n)) for n in range(1, 9)
] + [("Father M", "70"), ("Father L", "72"), ("Father XL", "74"), ("Father 2XL", "77")]


def table(rows):
    body = "".join(f"<tr><td>{a}</td><td>{b} cm</td></tr>" for a, b in rows)
    return ('<table id="size-chart" class="size-chart"><thead><tr><th>Size</th><th>Length (cm / in)</th></tr></thead>'
            f"<tbody>{body}</tbody></table>")


SOURCE = "<p>Matching shirts for dad and baby.</p><h3>Size Chart - Shirt</h3>" + table(ROWS)
# An older translation that already carries the same chart (in English), as on the live baby sets.
TRANSLATED = "<p>Camisetas a juego.</p><h3>Size Chart - Shirt</h3>" + table(ROWS)

PRODUCT = p.RecentProduct(
    product_gid="gid://shopify/Product/1", product_id="1",
    handle="daddy-baby-bestie-heart-matching-t-shirt-onesie-set-adorable-father-and-child-outfit",
    title="Daddy and Me Matching Shirts – Bestie Heart T-Shirt and Onesie Set, Adorable Father and Child Outfit",
    status="ACTIVE", created_at="", updated_at="",
)


def body_rows(html):
    t = p.SIZE_CHART_TABLE_RE.search(html).group(0)
    out = []
    for m in p.TABLE_ROW_RE.finditer(t):
        cells = p.body_cell_texts(m.group(0))
        if cells:
            out.append(cells)
    return out


class ForceRebuildBabyRows(unittest.TestCase):
    def setUp(self):
        self.ctx = p.infer_product_context(PRODUCT, [])

    def rebuild(self, locale):
        return p.rebuild_product_html_size_chart_tables_from_source(SOURCE, TRANSLATED, locale, product_context=self.ctx)

    def test_rows_stay_aligned_with_source(self):
        for locale in ("es", "de", "ja", "fr", "ar"):
            rows = body_rows(self.rebuild(locale))
            self.assertEqual(len(rows), len(ROWS), locale)
            for i, (label, length) in enumerate(ROWS):
                self.assertEqual(rows[i][1], f"{length} cm", (locale, i))
                # the size digits of row i come from source row i (Arabic writes "2 years" as the dual سنتين)
                if locale == "ar" and "سنتين" in rows[i][0]:
                    self.assertEqual(label, "Child 2 Years")
                    continue
                self.assertEqual(re.findall(r"\d+", rows[i][0]), re.findall(r"\d+", label), (locale, i, rows[i][0]))

    def test_baby_rows_are_translated(self):
        rows = body_rows(self.rebuild("es"))
        self.assertTrue(rows[0][0].startswith("Bebé"), rows[0][0])
        self.assertIn("meses", rows[0][0])
        self.assertNotIn("Baby", rows[0][0])

    def test_neutral_father_and_child_shirt_is_not_boy(self):
        for locale, boy in (("es", "Niño"), ("de", "Junge"), ("ja", "男の子")):
            html = self.rebuild(locale)
            self.assertNotIn(boy, html, locale)

    def test_length_header_translated(self):
        html = self.rebuild("es")
        self.assertNotIn("Length (cm / in)", html)
        self.assertIn("Largo (cm / in)", html)

    def test_explicit_son_shirt_still_boy(self):
        prod = p.RecentProduct(product_gid="g", product_id="2", handle="dad-and-son-shirts",
                               title="Father and Son Matching Shirts", status="ACTIVE", created_at="", updated_at="")
        ctx = p.infer_product_context(prod, [])
        self.assertEqual(p.child_role_for_table("<h3>Size Chart - Shirt</h3>", table(ROWS), ctx), "boy")


class DefaultReportPaths(unittest.TestCase):
    def test_repair_script_defaults_stay_out_of_the_audit_packet(self):
        import repair_localized_product_size_charts as r
        for path in (r.DEFAULT_REPORT_JSON, r.DEFAULT_REPORT_CSV):
            self.assertNotIn("02_AUDIT_PACKETS", str(path))
            self.assertNotIn(str(Path(__file__).resolve().parents[2]), str(path))


if __name__ == "__main__":
    unittest.main()
