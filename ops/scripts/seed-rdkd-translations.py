#!/usr/bin/env python3
"""Seed and register the hand-written translations of red-diamond-knit-daddy-and-me-sweaters (20 locales).

Data: ops/listings/translation-seed-red-diamond-knit-daddy-and-me-sweaters.json, a map per locale from the exact
English source string (title, SEO title/description, product type, body_html, size option values and new
metafield strings) to its translation. Shared sentences (fabric, pattern, design, care, chart headers,
diamond and soft-knit features) are the already-published translations of the same English sentences on
red-diamond-knit-mommy-and-me-sweaters; father-and-child sentences were written for this listing (translation-new-red-diamond-knit-daddy-and-me-sweaters.json).

Steps: (1) add missing keys to the shared product-translation cache, never overwriting an existing value,
refusing while a translation poller or closeout runs; (2) register the values directly on the DRAFT
product's translatable resources (body passed through the poller's own size-table repair), as
register_direct.py does. Then run finalize_shopify_listing_localization.py.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "ops/scripts"))
import ops.scripts.poll_shopify_product_translations as poller  # noqa: E402

HANDLE = "red-diamond-knit-daddy-and-me-sweaters"
SEED = json.loads((ROOT / "ops/listings" / f"translation-seed-{HANDLE}.json").read_text(encoding="utf-8"))
CACHE = ROOT / "ops/content/shopify-product-translation-live-cache.json"
LOCALES = sorted(SEED)


def seed_cache() -> int:
    # Only real Python poller/closeout processes count; shell waiters whose command line merely mentions
    # the script names (other sessions' `until ! pgrep ...` loops) are not writers.
    ps = subprocess.run(["ps", "-Ao", "pid=,args="], capture_output=True, text=True).stdout.splitlines()
    busy = "\n".join(line.split()[0] for line in ps
                     if len(line.split()) > 2 and "python" in line.split()[1].rsplit("/", 1)[-1].lower()
                     and ("poll_shopify_product_translations" in line or "finalize_shopify_listing_localization" in line))
    if busy:
        raise SystemExit(f"translation poller/closeout running ({busy}); not touching the cache")
    cache = json.loads(CACHE.read_text(encoding="utf-8"))
    added = 0
    for loc, pairs in SEED.items():
        bucket = cache.setdefault(loc, {})
        for src, val in pairs.items():
            if not bucket.get(src):
                bucket[src] = val
                added += 1
    fd, tmp = tempfile.mkstemp(dir=str(CACHE.parent), suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(cache, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, CACHE)
    return added


def register() -> dict:
    store = poller.resolve_store_domain("", fallback_domain="dresslikemommy-com.myshopify.com")
    client = poller.ShopifyClient(store, poller.load_access_token(""))
    product = client.graphql("query($h:String!){productByHandle(handle:$h){id handle title status publishedAt createdAt}}", {"h": HANDLE})["productByHandle"]
    if not product or product["status"] != "DRAFT" or product.get("publishedAt"):
        raise SystemExit(f"{HANDLE}: not an unpublished DRAFT: {product}")
    snaps = poller.collect_resource_snapshots(client, product["id"], LOCALES, 100)
    recent = poller.RecentProduct(product_gid=product["id"], product_id=product["id"].split("/")[-1], handle=HANDLE,
                                  title=product["title"], status="DRAFT", created_at=product["createdAt"], updated_at=product["createdAt"])
    context = poller.infer_product_context(recent, snaps)
    registered, matched, unmatched = 0, set(), []
    for snap in snaps:
        for item in snap.translatable_content:
            src = item.get("value") or ""
            if not src:
                continue
            if src not in SEED[LOCALES[0]]:
                unmatched.append(f"{snap.resource_type}.{item['key']}={src[:40]}")
                continue
            matched.add((snap.resource_type, item["key"]))
            payload = []
            for loc in LOCALES:
                val = SEED[loc][src]
                if snap.resource_type == "Product" and item["key"] == "body_html":
                    val = poller.repair_product_html_translation(src, val, loc, product_context=context)
                payload.append({"locale": loc, "key": item["key"], "value": val, "translatableContentDigest": item["digest"]})
            res = client.register_translations(snap.resource_id, payload)
            registered += len(res.get("translations") or [])
    need = {("Product", "title"), ("Product", "body_html"), ("Product", "meta_title"), ("Product", "meta_description")}
    return {"registered": registered, "missing_required": sorted(f"{a}.{b}" for a, b in need - matched),
            "left_to_cache_or_poller": unmatched}


if __name__ == "__main__":
    print("cache keys added:", seed_cache())
    out = register()
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if out["missing_required"]:
        raise SystemExit(1)
