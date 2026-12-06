#!/usr/bin/env python3
"""Create the DRAFT couples listing scribble-heart-couples-sweatshirts (Experto Couples, 2026-12-06, CEO yes).

Same graffiti/rainbow scribble heart sweatshirt as scribble-heart-family-matching-sweatshirts (maker 野狼魅力,
UNPROVEN), sold to adult couples in the family listing's four colours. Copy of create-nrcs-navy-raglan-couples-
sweatshirts.py with Size x Color variants and a sleeve column.

Sizes (maker's adult table as published on the family listing, garment cm, full chest; the maker's adult run starts
at M and runs small, so there is no S row, CEO 2026-12-06):
  M 155-165 cm 42.5-47.5 kg chest 96 ... 4XL 185-190 cm 77.5-85 kg chest 116.
  Woman M-2XL = maker M-2XL (same labels; the weight column shows the fit).
  Man M = maker 3XL (70-77.5 kg, chest 112), Man L = maker 4XL (77.5-85 kg, chest 116): 6-16 cm ease over US men's
  chest M 96-101 and L 106-111. Men's S, XL and up are not offered (no maker row).

Usage: create-shcs-scribble-heart-couples-sweatshirts.py [--dry-run]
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

HANDLE = "scribble-heart-couples-sweatshirts"
SHORTCODE = "SHCS"
PRINT_NAME = "Scribble Heart"
TITLE = "Scribble Heart Couples Sweatshirts — His and Hers Crewnecks"
SEO_TITLE = "Scribble Heart Couples Sweatshirts | Dress Like Mommy"
SEO_DESCRIPTION = "Scribble Heart: matching his and hers crewneck sweatshirts with a rainbow scribble heart. Woman M–2XL, Man M–L."
VENDOR = "Dress Like Mommy"
PRODUCT_TYPE = "Couples Sweatshirts"
TAXONOMY_GID = "gid://shopify/TaxonomyCategory/aa-1-13-14"
TAXONOMY_FULL_NAME = "Apparel & Accessories > Clothing > Clothing Tops > Sweatshirts"
PRICE = "44.99"  # CEO 2026-12-06; landed (28 + 8 + 13.5 + 80.88 at 500 g) / 6.6459 = 19.62 = 43.6%, net 49.1%
COLORS = [("White", "WHT"), ("Pink", "PNK"), ("Light Blue", "LBL"), ("Red", "RED")]

# (picker label, maker size, sku suffix, role token, height cm, weight kg, chest, sleeve, length)
ROWS = [
    ("Woman M", "M", "M", "WMN", "155–165", "42.5–47.5", 96, 53, 63),
    ("Woman L", "L", "L", "WMN", "165–170", "47.5–55", 100, 55, 65),
    ("Woman XL", "XL", "XL", "WMN", "170–175", "55–62.5", 104, 57, 67),
    ("Woman 2XL", "2XL", "2XL", "WMN", "175–180", "62.5–70", 108, 58, 69),
    ("Man M", "3XL", "M", "MAN", "180–185", "70–77.5", 112, 59, 71),
    ("Man L", "4XL", "L", "MAN", "185–190", "77.5–85", 116, 60, 73),
]
SIZE_GIDS = {"S": "gid://shopify/Metaobject/129975255137", "M": "gid://shopify/Metaobject/129975222369",
             "L": "gid://shopify/Metaobject/129975189601", "XL": "gid://shopify/Metaobject/129975287905",
             "2XL": "gid://shopify/Metaobject/129975156833"}

# Labels, fabric, care, chart heading, column headers and chart note are the family listing's English
# sentences (their published translations are reused); intro, matching-look text, men's note and closing
# line are written for couples.
EN = {
    "intro": "A big rainbow scribble heart on a soft cotton crewneck for the two of you, a bright matching look for Valentine’s Day, weekend walks and photos together.",
    "look_label": "Matching look:", "look_text": "The same sweatshirt in women's and men's sizes, in white, pink, light blue or red, so the two of you match.",
    "fab_label": "Fabric:", "fab_text": "Soft cotton sweatshirt knit.",
    "print_label": "Print:", "print_text": "A big rainbow scribble heart is printed on the chest of a soft cotton crewneck sweatshirt in white, pink, light blue or red.",
    "design_label": "Design details:", "design_text": "Long-sleeve crewneck sweatshirt with a ribbed neckline, cuffs, and hem.",
    "care_label": "Care:", "care_text": "Follow the care label sewn into each garment.",
    "size_label": "Size range:", "size_text": "Woman M through Woman 2XL, and Man M through Man L.",
    "h3_chart": "Size Chart - Sweatshirt",
    "th": ["Size", "Height (cm)", "Weight (kg)", "Chest/Bust (cm)", "Sleeve (cm)", "Garment Length (cm)"],
    "note": "Garment measurements in cm; chest is the full chest around the sweatshirt. Height and weight are the recommended ranges for each size. Allow 1-3 cm difference.",
    "men": "These sweatshirts run small, so women's sizes start at M. Men's sizes are M and L only: Man L is the maker's largest size, so the men's run ends there. Each row in the chart gives the chest in cm. Each size is one sweatshirt; the pants in the photos are not included. Compare the chart with a sweatshirt that fits well today.",
    "cta": "Pick a size and a colour for each of you for a bright matching look.",
}
MEDIA_ALT = "A woman and a man in matching red crewneck sweatshirts with a big rainbow scribble heart on the chest."
TAGS = sorted(dict.fromkeys([
    "Couples", "Couples Sweatshirts", "Matching Couples", "His and Hers", "Women's Sweatshirt", "Men's Sweatshirt",
    "Sweatshirts", "Crewneck Sweatshirt", "Heart", "Long Sleeve Top", "Tops", "Winter", "Valentine's Day",
    "dlm-design-repeat", PRINT_NAME, *[c for c, _ in COLORS], *[r[0] for r in ROWS],
]), key=str.lower)
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "野狼", "chentian", "wild wolf", "disney",
                 "person's", "season", "bestseller", "best seller", "in stock", "ships in", "review")


def table_rows() -> list[list[str]]:
    return [[r[0], f"{r[4]} cm", f"{r[5]} kg", f"{r[6]} cm", f"{r[7]} cm", f"{r[8]} cm"] for r in ROWS]


def build_body(seg: dict, rows: list[list[str]]) -> str:
    esc = lambda text: html.escape(text, quote=False)

    def li(a: str, b: str) -> str:
        return f"<li>\n<strong>{esc(seg[a])}</strong> {esc(seg[b])}</li>"

    trs = ["<tr>\n" + "\n".join(f"<td>{esc(c)}</td>" for c in row) + "\n</tr>" for row in rows]
    return "\n".join([
        f"<p>{esc(seg['intro'])}</p>", "<ul>", li("look_label", "look_text"), li("fab_label", "fab_text"),
        li("print_label", "print_text"), li("design_label", "design_text"), li("care_label", "care_text"),
        li("size_label", "size_text"), "</ul>", "",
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
        for color, ctok in COLORS:
            out.append({
                "price": PRICE, "compareAtPrice": money(Decimal(PRICE) + 10), "taxable": True, "inventoryPolicy": "DENY",
                "optionValues": [{"optionName": "Size", "name": label}, {"optionName": "Color", "name": color}],
                "inventoryItem": {"sku": f"DLM-{SHORTCODE}-{token}-{suffix}-{ctok}", "cost": money(Decimal(PRICE) * Decimal("0.5")),
                                  "tracked": True, "requiresShipping": True},
            })
    return out


def metafields(pid: str, fam: dict) -> list[dict]:
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    return [
        mf("custom", "category1", t, "Couples"), mf("custom", "subcategory", t, "Sweatshirts"),
        mf("custom", "subcategory2", t, "Couples Sweatshirts"), mf("custom", "pattern", t, PRINT_NAME),
        mf("custom", "style", t, "Crewneck Sweatshirt"), mf("custom", "type", t, "Crewneck Sweatshirt"),
        mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "unisex"),
        mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
        mf("mm-google-shopping", "custom_label_0", t, "Couples"), mf("mm-google-shopping", "custom_label_1", t, PRINT_NAME),
        mf("mm-google-shopping", "custom_label_2", t, "Valentine"), mf("mm-google-shopping", "custom_label_3", t, "Crewneck Sweatshirt"),
        mf("mm-google-shopping", "custom_label_4", t, "Couples Sweatshirts"),
        mf("shopify", "age-group", refs, json.dumps(["gid://shopify/Metaobject/128116490337"])),
        # colour-pattern and fabric: the same metaobjects as the family listing of this sweatshirt (read live in main)
        mf("shopify", "size", refs, json.dumps(list(dict.fromkeys(SIZE_GIDS[r[0].split()[1]] for r in ROWS)))),
        mf("shopify", "target-gender", refs, json.dumps(["gid://shopify/Metaobject/129972502625"])),  # Unisex
        mf("global", "title_tag", t, SEO_TITLE), mf("global", "description_tag", t, SEO_DESCRIPTION),
    ] + [mf("shopify", k, refs, fam[k]) for k in ("color-pattern", "fabric") if fam.get(k)]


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
    if len(set(labels)) != len(labels) or len({v["inventoryItem"]["sku"] for v in variants()}) != len(ROWS) * len(COLORS):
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
              "sku_suffix": r[2], "height": r[4], "weight": r[5], "chest_cm": r[6], "sleeve_cm": r[7], "length_cm": r[8]} for r in ROWS]
    (ROOT / "ops/listings" / f"size-chart-{HANDLE}.json").write_text(json.dumps(chart, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if DRY:
        print(json.dumps({"title": TITLE, "tags": TAGS, "variants": variants()}, indent=1, ensure_ascii=False))
        return
    existing = gql("query($h:String!){productByHandle(handle:$h){id status}}", {"h": HANDLE})["productByHandle"]
    if existing:
        raise SystemExit(f"{HANDLE} already exists ({existing}); refusing to overwrite")
    product_input = {"handle": HANDLE, "title": TITLE, "descriptionHtml": BODY, "vendor": VENDOR, "productType": PRODUCT_TYPE,
                     "tags": TAGS, "status": "DRAFT", "category": TAXONOMY_GID, "seo": {"title": SEO_TITLE, "description": SEO_DESCRIPTION},
                     "productOptions": [{"name": "Size", "values": [{"name": r[0]} for r in ROWS]},
                                        {"name": "Color", "values": [{"name": c} for c, _ in COLORS]}]}
    d = gql("mutation($input:ProductInput!){productCreate(input:$input){product{id} userErrors{field message}}}", {"input": product_input})
    no_errors(d["productCreate"]["userErrors"])
    pid = d["productCreate"]["product"]["id"]
    d = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkCreate(productId:$p,variants:$v,strategy:REMOVE_STANDALONE_VARIANT){
              productVariants{id sku inventoryItem{id}} userErrors{field message}}}""", {"p": pid, "v": variants()})
    no_errors(d["productVariantsBulkCreate"]["userErrors"])
    items = [v["inventoryItem"]["id"] for v in d["productVariantsBulkCreate"]["productVariants"]]
    fm = gql("""{productByHandle(handle:"scribble-heart-family-matching-sweatshirts"){status metafields(first:60){nodes{namespace key value}}}}""")["productByHandle"]
    if not fm or fm["status"] != "ACTIVE":
        raise SystemExit("family listing not ACTIVE")
    fam = {m["key"]: m["value"] for m in fm["metafields"]["nodes"] if m["namespace"] == "shopify"}
    mfs = metafields(pid, fam)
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
