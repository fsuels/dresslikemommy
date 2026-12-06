"""Google-feed metafields (namespace mm-google-shopping) are not shopper text: never audit or auto-fill their translations."""

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "ops" / "scripts"))
import ops.scripts.poll_shopify_product_translations as poll  # noqa: E402
from ops.scripts.audit_shopify_product_translation_completeness import audit_product_snapshots  # noqa: E402

PRODUCT = "gid://shopify/Product/1"
FEED_MF = "gid://shopify/Metafield/10"
SHOPPER_MF = "gid://shopify/Metafield/11"


def snap(resource_id, key, value):
    return poll.ResourceSnapshot(
        resource_id=resource_id,
        resource_type=poll.resource_type_from_gid(resource_id),
        translatable_content=[{"key": key, "value": value, "digest": "d", "locale": "en"}],
        existing_translations={},
    )


class FakeClient:
    def __init__(self):
        self.namespace_queries = []

    def fetch_resource(self, resource_id, locales, nested_first):
        product = snap(PRODUCT, "title", "Red Heart Sweaters")
        product.nested_resources = [snap(FEED_MF, "value", "Unisex"), snap(SHOPPER_MF, "value", "Knit sweater")]
        return product

    def product_option_value_ids(self, product_gid):
        return []

    def metafield_ids_in_namespaces(self, product_gid, namespaces):
        self.namespace_queries.append((product_gid, tuple(sorted(namespaces))))
        return {FEED_MF} if "mm-google-shopping" in namespaces else set()


class FeedMetafieldExclusionTests(unittest.TestCase):
    def test_namespace_is_excluded(self):
        self.assertIn("mm-google-shopping", poll.NON_TRANSLATABLE_METAFIELD_NAMESPACES)

    def test_collect_skips_feed_metafields_keeps_shopper_ones(self):
        client = FakeClient()
        ids = {s.resource_id for s in poll.collect_resource_snapshots(client, PRODUCT, ["es"], 100)}
        self.assertNotIn(FEED_MF, ids)
        self.assertIn(SHOPPER_MF, ids)
        self.assertIn(PRODUCT, ids)
        self.assertEqual(client.namespace_queries, [(PRODUCT, ("mm-google-shopping",))])

    def test_audit_reports_no_missing_feed_metafield(self):
        snapshots = poll.collect_resource_snapshots(FakeClient(), PRODUCT, ["es"], 100)
        product = poll.RecentProduct(PRODUCT, "1", "h", "t", "ACTIVE", "", "")
        issues, _ = audit_product_snapshots(product, snapshots, ["es"], max_snippets_per_body=1)
        self.assertNotIn(FEED_MF, {i["resource_id"] for i in issues})
        self.assertIn(SHOPPER_MF, {i["resource_id"] for i in issues})


if __name__ == "__main__":
    unittest.main()
