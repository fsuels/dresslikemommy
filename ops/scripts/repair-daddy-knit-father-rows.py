#!/usr/bin/env python3
"""Repair the two DRAFT Daddy & Me Nordic knits after Calidad's chart FAIL (2026-12-06).

1) Father rows: Father L now uses the maker's 2XL row (75-85 kg, chest 116) and a new Father XL uses the 3XL row
   (85-92.5 kg, chest 120), so no weight band is skipped. Rows come from the family listing's chart of the same offer.
2) half-zip: "Child 6-7 Years" (120-130 cm) becomes "Child 7-8 Years", SKU suffix KID67Y -> KID78Y.
Rewrites body/SEO/tags from create-daddy-knit-from-family.py, adds the Father XL variants (100 each, DENY, cost 50%),
links their photo like the other variants. DRAFT only; writes a before/after receipt.

Usage: repair-daddy-knit-father-rows.py RECEIPT_DIR
"""
from __future__ import annotations

import importlib.util
import json
import sys
import time
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("builder", ROOT / "ops/scripts/create-daddy-knit-from-family.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

PRODUCT_Q = """query($h:String!){productByHandle(handle:$h){id status publishedAt title descriptionHtml tags seo{title description}
  options{id name optionValues{id name}}
  variants(first:100){nodes{id sku price compareAtPrice inventoryPolicy inventoryQuantity selectedOptions{name value}
    media(first:1){nodes{id}} inventoryItem{id unitCost{amount}}}}}}"""


def main() -> None:
    receipts = Path(sys.argv[1])
    receipts.mkdir(parents=True, exist_ok=True)
    api = f"https://{B.resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
    token = B.load_access_token("")
    q = lambda query, v=None: B.gql(api, token, query, v)
    for key, cfg in B.CONFIGS.items():
        h = cfg["handle"]
        before = q(PRODUCT_Q, {"h": h})["productByHandle"]
        if not before or before["status"] != "DRAFT" or before["publishedAt"]:
            raise SystemExit(f"{h}: not an unpublished DRAFT")
        (receipts / f"{h}-before.json").write_text(json.dumps(before, indent=1, ensure_ascii=False))
        pid = before["id"]
        rows = B.rows_for(cfg)
        family_body = (ROOT / "ops/listings" / f"body-{cfg['family']}.html").read_text()
        body = B.build_body(cfg, rows, family_body)
        (ROOT / "ops/listings" / f"body-{h}.html").write_text(body + "\n", encoding="utf-8")
        chart = [{"audience": "child" if r["role"] == "KID" else "father", "garment": cfg["garment"], "vendor_label": r["maker"],
                  "picker_label": r["label"], "sku_suffix": r["suffix"], "age": r["age"], "height": r["height"],
                  "weight": r["weight"], "chest_cm": r["chest"], "sleeve_cm": r["sleeve"], "length_cm": r["length"]} for r in rows]
        (ROOT / "ops/listings" / f"size-chart-{h}.json").write_text(json.dumps(chart, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        labels = [r["label"] for r in rows]
        tags = [t for t in before["tags"] if not (t.startswith("Child ") and t.endswith(("Years", "Months"))) and not t.startswith("Father ")
                or t in ("Father Son", "Father Sweater")]
        tags = sorted(dict.fromkeys(tags + labels), key=str.lower)
        d = q("""mutation($p:ProductUpdateInput!){productUpdate(product:$p){userErrors{field message}}}""",
              {"p": {"id": pid, "descriptionHtml": body, "tags": tags,
                     "seo": {"title": cfg["seo_title"], "description": cfg["seo_description"]}}})
        B.no_errors(d["productUpdate"]["userErrors"])
        d = q("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{field message}}}",
              {"m": [{"ownerId": pid, "namespace": "global", "key": "description_tag", "type": "single_line_text_field",
                      "value": cfg["seo_description"]}]})
        B.no_errors(d["metafieldsSet"]["userErrors"])
        size_opt = next(o for o in before["options"] if o["name"] == "Size")
        for old, (new, new_suffix, _age) in B.CHILD_RELABEL.items():
            val = next((v for v in size_opt["optionValues"] if v["name"] == old), None)
            if not val:
                continue
            d = q("""mutation($p:ID!,$o:OptionUpdateInput!,$u:[OptionValueUpdateInput!]){productOptionUpdate(productId:$p,option:$o,
                     optionValuesToUpdate:$u){userErrors{field message}}}""",
                  {"p": pid, "o": {"id": size_opt["id"]}, "u": [{"id": val["id"], "name": new}]})
            B.no_errors(d["productOptionUpdate"]["userErrors"])
            upd = [{"id": v["id"], "inventoryItem": {"sku": v["sku"].replace("-KID67Y", f"-{new_suffix}")}}
                   for v in before["variants"]["nodes"] if "-KID67Y" in v["sku"]]
            d = q("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$p,variants:$v){
                     userErrors{field message}}}""", {"p": pid, "v": upd})
            B.no_errors(d["productVariantsBulkUpdate"]["userErrors"])
        have = {tuple(o["value"] for o in v["selectedOptions"]) for v in before["variants"]["nodes"]}
        colors = cfg["colors"]
        new_variants = []
        for r in rows:
            if r["role"] != "DAD":
                continue
            for c in colors:
                key_t = (r["label"], c) if len(colors) > 1 else (r["label"],)
                if key_t in have:
                    continue
                ov = [{"optionName": "Size", "name": r["label"]}] + ([{"optionName": "Color", "name": c}] if len(colors) > 1 else [])
                sku = f"DLM-{cfg['short']}-DAD-{r['suffix']}" + (f"-{cfg['color_codes'][c]}" if len(colors) > 1 else "")
                new_variants.append({"price": r["price"], "compareAtPrice": B.money(Decimal(r["price"]) + 10), "taxable": True,
                                     "inventoryPolicy": "DENY", "optionValues": ov,
                                     "inventoryItem": {"sku": sku, "cost": B.money(Decimal(r["price"]) * Decimal("0.5")),
                                                       "tracked": True, "requiresShipping": True}})
        if new_variants:
            d = q("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkCreate(productId:$p,variants:$v){
                     productVariants{id selectedOptions{name value} inventoryItem{id}} userErrors{field message}}}""",
                  {"p": pid, "v": new_variants})
            B.no_errors(d["productVariantsBulkCreate"]["userErrors"])
            created = d["productVariantsBulkCreate"]["productVariants"]
            d = q("mutation($i:InventorySetQuantitiesInput!){inventorySetQuantities(input:$i){userErrors{field message}}}",
                  {"i": {"name": "available", "reason": "correction", "ignoreCompareQuantity": True,
                         "quantities": [{"inventoryItemId": v["inventoryItem"]["id"], "locationId": B.LOCATION, "quantity": 100}
                                        for v in created]}})
            B.no_errors(d["inventorySetQuantities"]["userErrors"])
            # same photo as the existing variant of that colour
            media_by_color = {}
            for v in before["variants"]["nodes"]:
                c = next((o["value"] for o in v["selectedOptions"] if o["name"] == "Color"), "")
                if v["media"]["nodes"]:
                    media_by_color.setdefault(c, v["media"]["nodes"][0]["id"])
            vm = [{"variantId": v["id"], "mediaIds": [media_by_color[next((o["value"] for o in v["selectedOptions"] if o["name"] == "Color"), "")]]}
                  for v in created]
            d = q("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){
                     userErrors{field message}}}""", {"p": pid, "vm": vm})
            B.no_errors(d["productVariantAppendMedia"]["userErrors"])
        time.sleep(4)
        after = q(PRODUCT_Q, {"h": h})["productByHandle"]
        (receipts / f"{h}-after.json").write_text(json.dumps(after, indent=1, ensure_ascii=False))
        sizes = next(o for o in after["options"] if o["name"] == "Size")["optionValues"]
        vs = after["variants"]["nodes"]
        print(json.dumps({"handle": h, "sizes": [s["name"] for s in sizes], "variants": len(vs),
                          "father_xl": sorted({(v["price"], v["compareAtPrice"], v["inventoryQuantity"], v["inventoryPolicy"])
                                               for v in vs if any(o["value"] == "Father XL" for o in v["selectedOptions"])}),
                          "no_photo": sum(1 for v in vs if not v["media"]["nodes"]),
                          "skus_67": [v["sku"] for v in vs if "KID67Y" in v["sku"]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
