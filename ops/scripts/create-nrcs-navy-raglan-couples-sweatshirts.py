#!/usr/bin/env python3
"""Create the DRAFT couples listing navy-raglan-couples-sweatshirts (Experto Couples, 2026-12-05).

Same 四喜 navy raglan sweatshirt as navy-raglan-family-matching-sweatshirts, sold to adult couples.
One-product runner, same steps as create-rdkc-red-diamond-knit-couples-sweaters.py: preflight, DRAFT
create, variants, metafields, inventory 100, evidence files. Translations: seed-nrcs-translations.py,
then finalize_shopify_listing_localization.py. Photos: run_image_jobs.sh + attach-nrcs-photos.py.

Sizes (maker's unisex adult table as published on the family listing, garment cm, full chest):
  S 109/65, M 113/67, L 117/69, XL 121/71, 2XL 125/73, 3XL 129/75 (chest/length);
  guide S 155-163 cm 40-50 kg ... 3XL 180-185 cm 90-97.5 kg.
  Woman S-2XL = maker S-2XL (8-25 cm ease over US women's bust S 84-89 ... 2XL 112-117); women's 3XL
  left out (only about 6-11 cm ease, same rule as the red diamond couples listing).
  Man M = maker XL, Man L = maker 2XL, Man XL = maker 3XL: about 8-25 cm ease over US men's chest
  M 96-101, L 106-111, XL 116-121; the maker's height/weight rows for those sizes match a man's M, L, XL.
  Men's S and 2XL not offered.

Usage: create-nrcs-navy-raglan-couples-sweatshirts.py [--dry-run]
"""
from __future__ import annotations

import html
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import requests

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT))
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain  # noqa: E402

DRY = "--dry-run" in sys.argv
API = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
TOKEN = load_access_token("")
LOCATION = "gid://shopify/Location/19326085"

HANDLE = "navy-raglan-couples-sweatshirts"
SHORTCODE = "NRCS"
PRINT_NAME = "Navy Raglan"
TITLE = "Navy Raglan Couples Sweatshirts — His and Hers Crewnecks"
SEO_TITLE = "Navy Raglan Couples Sweatshirts | Dress Like Mommy"
SEO_DESCRIPTION = "Navy Raglan: matching his and hers colour-block sweatshirts in soft cotton-blend fleece. Woman S–2XL, Man M–XL."
VENDOR = "Dress Like Mommy"
PRODUCT_TYPE = "Couples Sweatshirts"
TAXONOMY_GID = "gid://shopify/TaxonomyCategory/aa-1-13-14"
TAXONOMY_FULL_NAME = "Apparel & Accessories > Clothing > Clothing Tops > Sweatshirts"
PRICE = "44.99"  # store formula floor (43.90 + 8) / 7.11 x 4.2 = 30.66; same adult price as the family listing of this sweatshirt

# (picker label, maker size, sku suffix, role token, height cm, weight kg, chest, length)
ROWS = [
    ("Woman S", "S", "S", "WMN", "155-163", "40-50", 109, 65),
    ("Woman M", "M", "M", "WMN", "160-168", "50-60", 113, 67),
    ("Woman L", "L", "L", "WMN", "165-173", "60-70", 117, 69),
    ("Woman XL", "XL", "XL", "WMN", "170-178", "70-80", 121, 71),
    ("Woman 2XL", "2XL", "2XL", "WMN", "175-183", "80-90", 125, 73),
    ("Man M", "XL", "M", "MAN", "170-178", "70-80", 121, 71),
    ("Man L", "2XL", "L", "MAN", "175-183", "80-90", 125, 73),
    ("Man XL", "3XL", "XL", "MAN", "180-185", "90-97.5", 129, 75),
]
SIZE_GIDS = {"S": "gid://shopify/Metaobject/129975255137", "M": "gid://shopify/Metaobject/129975222369",
             "L": "gid://shopify/Metaobject/129975189601", "XL": "gid://shopify/Metaobject/129975287905",
             "2XL": "gid://shopify/Metaobject/129975156833"}

# Labels, fabric, care, chart heading, column headers and chart note are the family listing's English
# sentences (their published translations are reused); intro, matching-look text, men's note and closing
# line are written for couples.
EN = {
    "intro": "One simple colour-block sweatshirt for the two of you. The cream body, navy raglan sleeves and red collar give you an easy matching look for weekend walks, coffee dates and photos together, with no print or logo.",
    "look_label": "Matching look:", "look_text": "The same design in women's and men's sizes: cream body, navy raglan sleeves, red ribbed crew neck, navy ribbed cuffs and a cream ribbed hem.",
    "fab_label": "Fabric:", "fab_text": "Soft fleece-back sweatshirt fabric: 65% cotton, 35% polyester.",
    "size_label": "Sizes:", "size_text": "Woman S through Woman 2XL, and Man M through Man XL.",
    "care_label": "Care:", "care_text": "Follow the care label sewn into each garment.",
    "h3_chart": "Size Chart - Sweatshirt",
    "th": ["Size", "Height (cm)", "Weight (kg)", "Chest/Bust (cm)", "Garment Length (cm)"],
    "note": "Garment measurements in cm; chest is the full chest around the sweatshirt. Height and weight are the recommended ranges for each size. Allow 1-3 cm difference.",
    "men": "Men's sizes run M to XL only, and each size has its own row in the chart. Each size is one sweatshirt; the jeans and shoes in the photos are not included. The cut is relaxed, so compare the chart with a sweatshirt that fits well today.",
    "cta": "Pick a size for each of you for an easy matching look on your next weekend out.",
}
MEDIA_ALT = "A woman and a man in matching cream sweatshirts with navy raglan sleeves and a red collar."
TAGS = sorted(dict.fromkeys([
    "Couples", "Couples Sweatshirts", "Matching Couples", "His and Hers", "Women's Sweatshirt", "Men's Sweatshirt",
    "Sweatshirts", "Crewneck Sweatshirt", "Raglan", "Colour Block", "Long Sleeve Top", "Tops", "Fall", "Winter",
    "Navy", PRINT_NAME, *[r[0] for r in ROWS],
]), key=str.lower)
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "四喜", "sixi", "meidada", "disney",
                 "person's", "season", "bestseller", "best seller", "in stock", "ships in", "review")


def table_rows() -> list[list[str]]:
    return [[r[0], f"{r[4]} cm", f"{r[5]} kg", f"{r[6]} cm", f"{r[7]} cm"] for r in ROWS]


def build_body(seg: dict, rows: list[list[str]]) -> str:
    esc = lambda text: html.escape(text, quote=False)

    def li(a: str, b: str) -> str:
        return f"<li>\n<strong>{esc(seg[a])}</strong> {esc(seg[b])}</li>"

    trs = ["<tr>\n" + "\n".join(f"<td>{esc(c)}</td>" for c in row) + "\n</tr>" for row in rows]
    return "\n".join([
        f"<p>{esc(seg['intro'])}</p>", "<ul>", li("look_label", "look_text"), li("fab_label", "fab_text"),
        li("size_label", "size_text"), li("care_label", "care_text"), "</ul>", "",
        f"<h3>{esc(seg['h3_chart'])}</h3>", '<table id="size-chart" class="size-chart">',
        "<thead><tr>", *[f"<th>{esc(h)}</th>" for h in seg["th"]], "</tr></thead>",
        "<tbody>", *trs, "</tbody>", "</table>", "",
        f"<p>{esc(seg['note'])}</p>", "", f"<p>{esc(seg['men'])}</p>", "", f"<p>{esc(seg['cta'])}</p>",
    ])


BODY = build_body(EN, table_rows())


def money(v) -> str:
    return f"{Decimal(str(v)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def variants() -> list[dict]:
    out = []
    for label, _maker, suffix, token, *_ in ROWS:
        out.append({
            "price": PRICE, "compareAtPrice": money(Decimal(PRICE) + 10), "taxable": True, "inventoryPolicy": "DENY",
            "optionValues": [{"optionName": "Size", "name": label}],
            "inventoryItem": {"sku": f"DLM-{SHORTCODE}-{token}-{suffix}", "cost": money(Decimal(PRICE) * Decimal("0.5")),
                              "tracked": True, "requiresShipping": True},
        })
    return out


def metafields(pid: str) -> list[dict]:
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    return [
        mf("custom", "category1", t, "Couples"), mf("custom", "subcategory", t, "Sweatshirts"),
        mf("custom", "subcategory2", t, "Couples Sweatshirts"), mf("custom", "pattern", t, PRINT_NAME),
        mf("custom", "style", t, "Crewneck Sweatshirt"), mf("custom", "type", t, "Crewneck Sweatshirt"),
        mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "unisex"),
        mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
        mf("mm-google-shopping", "custom_label_0", t, "Couples"), mf("mm-google-shopping", "custom_label_1", t, PRINT_NAME),
        mf("mm-google-shopping", "custom_label_2", t, "Winter"), mf("mm-google-shopping", "custom_label_3", t, "Crewneck Sweatshirt"),
        mf("mm-google-shopping", "custom_label_4", t, "Couples Sweatshirts"),
        mf("shopify", "age-group", refs, json.dumps(["gid://shopify/Metaobject/128116490337"])),
        # colour-pattern and fabric: the same metaobjects as the family listing of this sweatshirt
        mf("shopify", "color-pattern", refs, json.dumps(["gid://shopify/Metaobject/69641928801", "gid://shopify/Metaobject/69639766113", "gid://shopify/Metaobject/69600804961"])),
        mf("shopify", "fabric", refs, json.dumps(["gid://shopify/Metaobject/69622399073", "gid://shopify/Metaobject/69622366305"])),
        mf("shopify", "size", refs, json.dumps(list(dict.fromkeys(SIZE_GIDS[r[0].split()[1]] for r in ROWS)))),
        mf("shopify", "target-gender", refs, json.dumps(["gid://shopify/Metaobject/129972502625"])),  # Unisex
        mf("global", "title_tag", t, SEO_TITLE), mf("global", "description_tag", t, SEO_DESCRIPTION),
    ]


def gql(query: str, variables: dict | None = None) -> dict:
    r = requests.post(API, headers={"X-Shopify-Access-Token": TOKEN, "Content-Type": "application/json"},
                      json={"query": query, "variables": variables or {}}, timeout=120)
    r.raise_for_status()
    d = r.json()
    if d.get("errors"):
        raise RuntimeError(json.dumps(d["errors"], ensure_ascii=False))
    return d["data"]


def no_errors(errs) -> None:
    if errs:
        raise RuntimeError(json.dumps(errs, ensure_ascii=False))


def preflight() -> None:
    errors = []
    payload = "\n".join([TITLE, SEO_TITLE, SEO_DESCRIPTION, BODY, PRODUCT_TYPE, ", ".join(TAGS), MEDIA_ALT]).lower()
    for term in BLOCKED_TERMS:
        if term in payload.replace(VENDOR.lower(), ""):
            errors.append(f"blocked term: {term}")
    if re.search(r"https?://|www\.", payload):
        errors.append("URL in payload")
    if len(TITLE) > 70 or len(SEO_TITLE) > 60 or len(SEO_DESCRIPTION) > 155:
        errors.append("title/SEO length")
    labels = [r[0] for r in ROWS]
    if len(set(labels)) != len(labels) or len({v["inventoryItem"]["sku"] for v in variants()}) != len(ROWS):
        errors.append("duplicate size label or SKU")
    if any(v["inventoryItem"]["cost"] != money(Decimal(v["price"]) * Decimal("0.5")) for v in variants()):
        errors.append("cost is not 50% of price")
    if errors:
        raise SystemExit("preflight failed: " + "; ".join(errors))


def main() -> None:
    preflight()
    (ROOT / "ops/listings" / f"body-{HANDLE}.html").write_text(BODY + "\n", encoding="utf-8")
    chart = [{"audience": "woman" if r[0].startswith("Woman") else "man", "role": "Women's Sweatshirt" if r[0].startswith("Woman") else "Men's Sweatshirt",
              "garment": "Sweatshirt", "vendor_label": f"Adult {r[1]}", "chart_label": r[1], "picker_label": r[0],
              "sku_suffix": r[2], "height": r[4], "weight": r[5], "chest_cm": r[6], "length_cm": r[7]} for r in ROWS]
    (ROOT / "ops/listings" / f"size-chart-{HANDLE}.json").write_text(json.dumps(chart, indent=2) + "\n", encoding="utf-8")
    if DRY:
        print(json.dumps({"title": TITLE, "tags": TAGS, "variants": variants()}, indent=1, ensure_ascii=False))
        return
    existing = gql("query($h:String!){productByHandle(handle:$h){id status}}", {"h": HANDLE})["productByHandle"]
    if existing:
        raise SystemExit(f"{HANDLE} already exists ({existing}); refusing to overwrite")
    product_input = {"handle": HANDLE, "title": TITLE, "descriptionHtml": BODY, "vendor": VENDOR, "productType": PRODUCT_TYPE,
                     "tags": TAGS, "status": "DRAFT", "category": TAXONOMY_GID, "seo": {"title": SEO_TITLE, "description": SEO_DESCRIPTION},
                     "productOptions": [{"name": "Size", "values": [{"name": r[0]} for r in ROWS]}]}
    d = gql("mutation($input:ProductInput!){productCreate(input:$input){product{id} userErrors{field message}}}", {"input": product_input})
    no_errors(d["productCreate"]["userErrors"])
    pid = d["productCreate"]["product"]["id"]
    d = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkCreate(productId:$p,variants:$v,strategy:REMOVE_STANDALONE_VARIANT){
              productVariants{id sku inventoryItem{id}} userErrors{field message}}}""", {"p": pid, "v": variants()})
    no_errors(d["productVariantsBulkCreate"]["userErrors"])
    items = [v["inventoryItem"]["id"] for v in d["productVariantsBulkCreate"]["productVariants"]]
    mfs = metafields(pid)
    for i in range(0, len(mfs), 25):
        d = gql("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{field message}}}", {"m": mfs[i:i + 25]})
        no_errors(d["metafieldsSet"]["userErrors"])
    d = gql("mutation($input:InventorySetQuantitiesInput!){inventorySetQuantities(input:$input){userErrors{field message}}}",
            {"input": {"name": "available", "reason": "correction", "ignoreCompareQuantity": True,
                       "quantities": [{"inventoryItemId": i, "locationId": LOCATION, "quantity": 100} for i in items]}})
    no_errors(d["inventorySetQuantities"]["userErrors"])
    print(json.dumps({"product_id": pid, "variants": len(items)}))


if __name__ == "__main__":
    main()
