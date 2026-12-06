#!/usr/bin/env python3
"""Create the DRAFT couples listing nordic-yoke-couples-sweaters (Experto Couples, 2026-12-05 night).

Same Nordic Yoke knit (GOOD maker in VENDOR_TRACK_RECORD, 40 units sold on the family listing) as
nordic-yoke-family-matching-sweaters, sold to adult couples in Cream and Gray. One-product runner, same steps
as create-nrcs-navy-raglan-couples-sweatshirts.py, with a Size x Color variant model.

Sizes (maker's unisex adult table as published on the family listing, garment cm, full chest / sleeve /
length; weight guide in kg; no adult heights published):
  S 100/67/62 40-50, M 104/69/64 50-57.5, L 108/71/66 57.5-67.5, XL 112/73/68 67.5-75,
  2XL 116/75/70 75-85, 3XL 120/77/72 85-92.5, 4XL 124/79/74 92.5-105.
  Rule: at least about 7 cm ease over the US body chest of the size.
  Woman S=S (11-16), M=M (10-15), L=L (7-12), XL=2XL (7-12), 2XL=4XL (7-12) over bust 84-89/89-94/96-101/104-109/112-117.
  Man S=L (12-17), M=XL (11-16), L=3XL (9-14) over chest 91-96/96-101/106-111.
  2026-12-06 mapping fix: Man L = maker 2XL (new), Man XL = maker 3XL (old Man L variants renamed); maker 4XL not sold to men.

Price 54.99: landed at the maker's 500 g (CNY 69 + 8 + 13.5 + freight 80.88 at 500 g, FX 6.6459) = USD 25.79,
46.9% of 54.99; at the family price 49.99 it would be 51.6% (over the 50% cap).

Usage: create-nycs-nordic-yoke-couples-sweaters.py [--dry-run]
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

HANDLE = "nordic-yoke-couples-sweaters"
SHORTCODE = "NYCS"
PRINT_NAME = "Nordic Yoke"
TITLE = "Nordic Yoke Couples Sweaters — His and Hers Knits"
SEO_TITLE = "Nordic Yoke Couples Sweaters | Dress Like Mommy"
SEO_DESCRIPTION = "Nordic Yoke: matching his and hers knit sweaters in cream or gray with a black and white yoke. Woman S–4XL, Man S–XL."
VENDOR = "Dress Like Mommy"
PRODUCT_TYPE = "Couples Sweaters"
TAXONOMY_GID = "gid://shopify/TaxonomyCategory/aa-1-13-12"
TAXONOMY_FULL_NAME = "Apparel & Accessories > Clothing > Clothing Tops > Sweaters"
PRICE = "54.99"  # landed 25.79 at 500 g = 46.9%; store formula floor (69 + 8) / 7.11 x 4.2 = 45.49

# (picker label, maker size, sku suffix, role token, weight kg, chest, sleeve, length)
ROWS = [
    ("Woman S", "S", "S", "WMN", "40–50", 100, 67, 62),
    ("Woman M", "M", "M", "WMN", "50–57.5", 104, 69, 64),
    ("Woman L", "L", "L", "WMN", "57.5–67.5", 108, 71, 66),
    ("Woman XL", "XL", "MXL", "WMN", "67.5–75", 112, 73, 68),  # 2026-12-06 women run
    ("Woman 2XL", "2XL", "XL", "WMN", "75–85", 116, 75, 70),  # was Woman XL; SKU suffix XL kept
    ("Woman 3XL", "3XL", "M3XL", "WMN", "85–92.5", 120, 77, 72),
    ("Woman 4XL", "4XL", "2XL", "WMN", "92.5–105", 124, 79, 74),  # was Woman 2XL; SKU suffix 2XL kept
    ("Man S", "L", "S", "MAN", "57.5–67.5", 108, 71, 66),
    ("Man M", "XL", "M", "MAN", "67.5–75", 112, 73, 68),
    ("Man L", "2XL", "L2XL", "MAN", "75–85", 116, 75, 70),  # added 2026-12-06 (CEO mapping fix)
    ("Man XL", "3XL", "L", "MAN", "85–92.5", 120, 77, 72),  # was Man L; SKU suffix L kept
]
COLORS = [("Cream", "CRM"), ("Gray", "GRY")]
SIZE_GIDS = {"S": "gid://shopify/Metaobject/129975255137", "M": "gid://shopify/Metaobject/129975222369",
             "L": "gid://shopify/Metaobject/129975189601", "XL": "gid://shopify/Metaobject/129975287905",
             "2XL": "gid://shopify/Metaobject/129975156833"}

# Labels, fabric, print, design, care, chart heading and column headers are the family listing's English
# sentences (their published translations are reused); intro, matching-look text, size range, chart note,
# men's note and closing line are written for couples.
EN = {
    "intro": "A cozy Nordic knit for the two of you. Her cream sweater and his gray one share the same black and white patterned yoke, an easy matching look for winter walks, cabin weekends and photos together.",
    "look_label": "Matching look:", "look_text": "The same knit sweater in women's and men's sizes, in cream or gray; wear the same colour or one of each.",
    "fab_label": "Fabric:", "fab_text": "Thick, soft knit.",
    "print_label": "Print:", "print_text": "A Nordic-style knit yoke in black and white circles the shoulders of the cream or gray sweater, with small diamond and dot bands.",
    "design_label": "Design details:", "design_text": "Long-sleeve crewneck knit sweater with a ribbed neckline, cuffs, and hem.",
    "care_label": "Care:", "care_text": "Follow the care label sewn into each garment.",
    "size_label": "Size range:", "size_text": "Woman S through Woman 4XL, and Man S through Man XL.",
    "h3_chart": "Size Chart - Sweater",
    "th": ["Size", "Weight (kg)", "Chest/Bust (cm)", "Sleeve (cm)", "Garment Length (cm)"],
    "note": "Garment measurements in cm; chest is the full chest around the sweater. Weight is the recommended range for each size. Allow 1-3 cm difference.",
    "men": "Men's sizes run S to XL, and each size has its own row in the chart. Each size is one knit sweater; the jeans and shoes in the photos are not included. Compare the chart with a sweater that fits well today.",
    "cta": "Pick a size and a colour for each of you for a cozy matching look this winter.",
}
MEDIA_ALT = "A woman in a cream and a man in a gray Nordic yoke knit sweater, standing side by side."
TAGS = sorted(dict.fromkeys([
    "Couples", "Couples Sweaters", "Matching Couples", "His and Hers", "Women's Sweater", "Men's Sweater",
    "Sweaters", "Knit Sweater", "Crewneck Sweater", "Nordic", "Fair Isle", "Long Sleeve Top", "Tops", "Fall", "Winter",
    "Cream", "Gray", "dlm-design-repeat", PRINT_NAME, *[r[0] for r in ROWS],
]), key=str.lower)
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "森大", "senda", "disney",
                 "person's", "season", "bestseller", "best seller", "in stock", "ships in", "review")


def table_rows() -> list[list[str]]:
    return [[r[0], f"{r[4]} kg", f"{r[5]} cm", f"{r[6]} cm", f"{r[7]} cm"] for r in ROWS]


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


def metafields(pid: str) -> list[dict]:
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    return [
        mf("custom", "category1", t, "Couples"), mf("custom", "subcategory", t, "Sweaters"),
        mf("custom", "subcategory2", t, "Couples Sweaters"), mf("custom", "pattern", t, PRINT_NAME),
        mf("custom", "style", t, "Crewneck Sweater"), mf("custom", "type", t, "Crewneck Sweater"),
        mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "unisex"),
        mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
        mf("mm-google-shopping", "custom_label_0", t, "Couples"), mf("mm-google-shopping", "custom_label_1", t, PRINT_NAME),
        mf("mm-google-shopping", "custom_label_2", t, "Winter"), mf("mm-google-shopping", "custom_label_3", t, "Crewneck Sweater"),
        mf("mm-google-shopping", "custom_label_4", t, "Couples Sweaters"),
        mf("shopify", "age-group", refs, json.dumps(["gid://shopify/Metaobject/128116490337"])),
        # colour-pattern and fabric: the same metaobjects as the family listing of this sweater
        mf("shopify", "color-pattern", refs, json.dumps(["gid://shopify/Metaobject/69641928801", "gid://shopify/Metaobject/69943132257", "gid://shopify/Metaobject/69944672353", "gid://shopify/Metaobject/69639733345"])),
        mf("shopify", "fabric", refs, json.dumps(["gid://shopify/Metaobject/139931877473"])),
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
    if len(set(labels)) != len(labels) or len({v["inventoryItem"]["sku"] for v in variants()}) != len(ROWS) * len(COLORS):
        errors.append("duplicate size label or SKU")
    if any(v["inventoryItem"]["cost"] != money(Decimal(v["price"]) * Decimal("0.5")) for v in variants()):
        errors.append("cost is not 50% of price")
    if errors:
        raise SystemExit("preflight failed: " + "; ".join(errors))


def main() -> None:
    preflight()
    (ROOT / "ops/listings" / f"body-{HANDLE}.html").write_text(BODY + "\n", encoding="utf-8")
    chart = [{"audience": "woman" if r[0].startswith("Woman") else "man", "role": "Women's Sweater" if r[0].startswith("Woman") else "Men's Sweater",
              "garment": "Sweater", "vendor_label": f"Adult {r[1]}", "chart_label": r[1], "picker_label": r[0],
              "sku_suffix": r[2], "height": "-", "weight": r[4], "chest_cm": r[5], "sleeve_cm": r[6], "length_cm": r[7]} for r in ROWS]
    (ROOT / "ops/listings" / f"size-chart-{HANDLE}.json").write_text(json.dumps(chart, indent=2) + "\n", encoding="utf-8")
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
