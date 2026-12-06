#!/usr/bin/env python3
"""Regression: "Child <size>" cache keys are role-aware (girl / boy / neutral child), 2026-12-06.

A girl value seeded into the plain English key ("Child 5-6 Years" -> ro "Fată") must never reach a
father-son or neutral listing: the backend rewrites plain keys to the neutral word on load, and each
listing role reads its own key. One listing per role.
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
for path in (REPO_ROOT, REPO_ROOT / "ops" / "scripts"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from ops.scripts.child_role_cache import child_cache_key, seed_child_value  # noqa: E402
from ops.scripts.poll_shopify_product_translations import RecentProduct, infer_product_context  # noqa: E402
from ops.scripts.translation_utils import TranslationBackend  # noqa: E402

LISTINGS = {  # handle/title -> expected child role
    "girl": ("mother-daughter-matching-floral-dress", "Mother Daughter Matching Floral Dress"),
    "boy": ("father-son-matching-plaid-shirt", "Father Son Matching Plaid Shirt"),
    "child": ("family-matching-christmas-pajamas", "Family Matching Christmas Pajamas"),
}
EXPECTED = {
    "ro": {"girl": "Fată 5-6 ani", "boy": "Băiat 5-6 ani", "child": "Copil 5-6 ani"},
    "de": {"girl": "Mädchen 5-6 Jahre", "boy": "Junge 5-6 Jahre", "child": "Kind 5-6 Jahre"},
    "es": {"girl": "Niña 5-6 años", "boy": "Niño 5-6 años", "child": "Infantil 5-6 años"},
}
SOURCE = "Child 5-6 Years"


def main() -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        cache_path = Path(tmpdir) / "cache.json"
        # The bug as found: girl wording in the plain key, boy wording in another locale's plain key.
        cache_path.write_text(json.dumps({"ro": {SOURCE: "Fată 5-6 ani"}, "de": {SOURCE: "Mädchen 5-6 Jahre"},
                                          "es": {SOURCE: "Niño 5-6 Años"}}), encoding="utf-8")
        backend = TranslationBackend(cache_path, pause_seconds=0)
        on_disk = json.loads(cache_path.read_text(encoding="utf-8"))

        for expected_role, (handle, title) in LISTINGS.items():
            product = RecentProduct("gid://shopify/Product/1", "1", handle, title, "ACTIVE", "", "")
            role = infer_product_context(product, [])["ambiguous_child_role"]
            assert role == expected_role, (handle, role)
            for locale, by_role in EXPECTED.items():
                key = child_cache_key(SOURCE, role)
                assert backend.cache[locale][key] == by_role[role], (locale, role, backend.cache[locale].get(key))
                assert on_disk[locale][key] == by_role[role], (locale, role, "not saved")

        # A seed writer that knows its role cannot poison the neutral key, and a later save keeps it neutral.
        seed_child_value(backend.cache["ro"], SOURCE, "Fată 5-6 ani", "girl")
        backend.cache["ro"][SOURCE] = "Fată 5-6 ani"  # a legacy seed writing the plain key directly
        backend._save_cache()  # noqa: SLF001
        assert json.loads(cache_path.read_text(encoding="utf-8"))["ro"][SOURCE] == "Copil 5-6 ani"
        assert child_cache_key("Mother M", "girl") == "Mother M"
    print("child role cache: PASS")


if __name__ == "__main__":
    main()
