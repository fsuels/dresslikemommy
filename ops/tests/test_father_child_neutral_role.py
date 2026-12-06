#!/usr/bin/env python3
"""Regression: a "father and child" daddy-and-me listing gets neutral child size labels (CEO 2026-12-06).

Before, the token "daddy and me" made every such listing a boy listing ("Child 5-6 Years" -> ro "Băiat").
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
for path in (REPO_ROOT, REPO_ROOT / "ops" / "scripts"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from ops.scripts.poll_shopify_product_translations import (  # noqa: E402
    RecentProduct,
    deterministic_option_translation,
    infer_product_context,
)


class Snapshot:
    resource_type = "Product"

    def __init__(self, body: str):
        self.translatable_content = [{"key": "body_html", "value": body}]


def role(handle: str, title: str, body: str = "") -> str:
    product = RecentProduct("gid://shopify/Product/1", "1", handle, title, "ACTIVE", "", "")
    return infer_product_context(product, [Snapshot(body)])["ambiguous_child_role"]


def main() -> None:
    neutral = role("daddy-me-matching-t-shirt-set", "Daddy and Me Matching T-Shirts – Father and Child Outfit Set")
    assert neutral == "child", neutral
    assert role("father-baby-onesie-set", "Daddy and Me Shirt and Onesie Set", "<p>Dad and baby matching shirts.</p>") == "child"
    # Explicit son/daughter wording still wins over the neutral phrase.
    assert role("dad-son-shirts", "Daddy and Me Shirts", "<p>Father and child set for dad and son.</p>") == "boy"
    assert role("daddy-and-me-hawaiian-shirts", "Daddy and Me Hawaiian Shirts") == "boy"
    context = {"ambiguous_child_role": neutral}
    assert deterministic_option_translation("ProductOptionValue", "name", "Child 5-6 Years", "ro", context) == "Copil 5-6 ani"
    assert deterministic_option_translation("ProductOptionValue", "name", "Child 5-6 Years", "de", context) == "Kind 5-6 Jahre"
    print("father and child neutral role: PASS")


if __name__ == "__main__":
    main()
