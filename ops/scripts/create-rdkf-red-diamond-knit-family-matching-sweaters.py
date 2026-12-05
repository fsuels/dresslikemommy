#!/usr/bin/env python3
"""Create the DRAFT family listing red-diamond-knit-family-matching-sweaters (Experto Family Matching, 2026-12-05).

Same 四喜 red diamond knit as red-diamond-knit-mommy-and-me-sweaters and red-diamond-knit-couples-sweaters
(both Calidad PASS), sold to the whole family. Adapted from create-rdkc-red-diamond-knit-couples-sweaters.py
(the runner engine has no family role with separate Mother and Father sizes). No new 1688 browsing.

Sizes (maker tables saved as ops/listings/source-size-chart-red-diamond-knit-mommy-and-me-sweaters.jpg):
  Child 1-2 to 11-12 Years = maker kids 90-150 (same rows as the mommy-and-me listing).
  Mother S-2XL = maker S-2XL (as the couples listing; Mother 3XL left out, only 5-10 cm ease).
  Father M = maker XL, Father L = maker 2XL, Father XL = maker 3XL (as Man M-XL on the couples listing).
Prices as Calidad accepted on the two sister listings: child 39.99, adult 49.99, compare-at +10, cost 50%.

Usage: create-rdkf-red-diamond-knit-family-matching-sweaters.py [--dry-run]
"""
from __future__ import annotations

import html
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain  # noqa: E402

DRY = "--dry-run" in sys.argv
API = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
TOKEN = load_access_token("")
LOCATION = "gid://shopify/Location/19326085"

HANDLE = "red-diamond-knit-family-matching-sweaters"
SHORTCODE = "RDKF"
PRINT_NAME = "Red Diamond Knit"
TITLE = "Red Diamond Knit Family Matching Sweaters — Matching Knits"
SEO_TITLE = "Red Diamond Knit Family Sweaters | Dress Like Mommy"
SEO_DESCRIPTION = "Red Diamond Knit: matching family knit sweaters in soft viscose-blend knit. Child 1-2 to 11-12 Years, Mother S–2XL, Father M–XL."
VENDOR = "Dress Like Mommy"
PRODUCT_TYPE = "Matching Family Sweaters"
TAXONOMY_GID = "gid://shopify/TaxonomyCategory/aa-1-13-12"
COLOR = ("Red", "RED")
CHILD_PRICE, ADULT_PRICE = "39.99", "49.99"

# (picker label, maker size, sku suffix, role token, weight kg, height cm, chest, sleeve, length, age)
ROWS = [
    ("Child 1-2 Years", "90", "KID12Y", "KID", "9-12.5", "80-90", 68, 37, 38, "1-2"),
    ("Child 2-3 Years", "100", "KID23Y", "KID", "10-15", "90-100", 72, 39, 41, "2-3"),
    ("Child 4 Years", "110", "KID4Y", "KID", "15-20", "100-110", 76, 41, 44, "4"),
    ("Child 5-6 Years", "120", "KID56Y", "KID", "20-25", "110-120", 80, 43, 47, "5-6"),
    ("Child 7-8 Years", "130", "KID78Y", "KID", "25-30", "120-130", 84, 46, 50, "7-8"),
    ("Child 9-10 Years", "140", "KID910Y", "KID", "30-35", "130-140", 88, 49, 53, "9-10"),
    ("Child 11-12 Years", "150", "KID1112Y", "KID", "35-40", "140-150", 92, 52, 56, "11-12"),
    ("Mother S", "S", "S", "MOM", "40-50", "155-163", 104, 56, 60, "—"),
    ("Mother M", "M", "M", "MOM", "50-60", "160-168", 108, 57, 62, "—"),
    ("Mother L", "L", "L", "MOM", "60-70", "165-173", 114, 59, 65, "—"),
    ("Mother XL", "XL", "XL", "MOM", "70-80", "170-178", 120, 61, 68, "—"),
    ("Mother 2XL", "2XL", "2XL", "MOM", "80-90", "175-183", 126, 63, 71, "—"),
    ("Father M", "XL", "M", "DAD", "70-80", "170-178", 120, 61, 68, "—"),
    ("Father L", "2XL", "L", "DAD", "80-90", "175-183", 126, 63, 71, "—"),
    ("Father XL", "3XL", "XL", "DAD", "90-97.5", "180-185", 132, 65, 74, "—"),
]
SIZE_GIDS = ["gid://shopify/Metaobject/129972863073", "gid://shopify/Metaobject/129972928609", "gid://shopify/Metaobject/129972961377",
             "gid://shopify/Metaobject/129975255137", "gid://shopify/Metaobject/129975222369", "gid://shopify/Metaobject/129975189601",
             "gid://shopify/Metaobject/129975287905", "gid://shopify/Metaobject/129975156833"]  # child groups + S-2XL, as on the mommy-and-me listing

EN = {
    "fab_label": "Fabric:", "fab_text": "Soft knit blend of 50% viscose, 28% polyester and 22% nylon.",
    "fam_label": "Matching look:", "fam_text": "One cozy red knit for mom, dad and the kids, made for fall outings, the holidays and family photos.",
    "prt_label": "Pattern:", "prt_text": "A red crewneck knit sweater with a band of white diamonds and thin grey zigzag lines across the chest and sleeves, and plain red ribbed neckline, cuffs and hem.",
    "des_label": "Design details:", "des_text": "Long-sleeve crewneck knit sweater with a ribbed neckline, cuffs, and hem.",
    "care_label": "Care:", "care_text": "Follow the care label sewn into each garment.",
    "size_label": "Size range:", "size_text": "Child 1-2 Years through Child 11-12 Years, Mother S through Mother 2XL, and Father M through Father XL.",
    "h3_chart": "Size Chart - Sweater",
    "th": ["Size", "Age", "Weight (kg)", "Height (cm)", "Chest/Bust (cm)", "Sleeve (cm)", "Garment Length (cm)"],
    "p1": "The whole family can wear the same knit sweater design, with child, women's and men's sizes. Pick a size for each person separately to build your matching look.",
    "p2": "Each size is one knit sweater; the pants and skirts in the photos are not included. Men's sizes run M to XL only; each size has its own row in the chart. Chest is the full chest measurement and garment length is the top length. Height and weight are a general fit guide, and child ages are typical for those heights. Measurements are approximate, so compare with a sweater that fits well today.",
    "h3_kf": "Key Features:",
    "kf1_label": "Family match:", "kf1_text": "The same knit design in child, women's and men's sizes.",
    "kf2_label": "Diamond knit:", "kf2_text": "A knitted band of white diamonds between thin grey zigzag lines across the chest and sleeves; no print, logo or lettering.",
    "kf3_label": "Soft knit:", "kf3_text": "A soft, warm knit for chilly fall and winter days.",
    "kf4_label": "Photo-ready:", "kf4_text": "Coordinated colors made for Christmas cards and holiday photos.",
    "kf5_label": "Child, women's and men's sizes:", "kf5_text": "Seven child sizes, five women's sizes and three men's sizes (M to XL); see the size chart for measurements.",
    "cta": "Pick a size for each person for a cozy matching family look.",
}
MEDIA_ALT = "Family of four in matching red crewneck knit sweaters with a band of white diamonds across the chest."
TAGS = sorted(dict.fromkeys([
    "Family Matching", "Matching Family Sweaters", "Matching Family Outfits", "Family Sweaters", "Family Photos",
    "Child Sweater", "Mother Sweater", "Father Sweater", "Sweaters", "Knit Sweater", "Crewneck", "Diamond Pattern",
    "Long Sleeve Top", "Tops", "Fall", "Winter", "Red", PRINT_NAME, "Valentine's Day", *[r[0] for r in ROWS],
]), key=str.lower)
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "四喜", "sixi", "grinch", "disney",
                 "person's", "season", "bestseller", "best seller", "in stock", "ships in", "review")


def metric(value, unit: str) -> str:
    text = str(value)
    return f"{text.replace('-', '–')} {unit}"


def table_rows() -> list[list[str]]:
    return [[r[0], r[9], metric(r[4], "kg"), metric(r[5], "cm"), metric(r[6], "cm"), metric(r[7], "cm"), metric(r[8], "cm")] for r in ROWS]


def build_body(seg: dict, rows: list[list[str]]) -> str:
    esc = lambda text: html.escape(text, quote=False)

    def li(a: str, b: str) -> str:
        return f"<li>\n<strong>{esc(seg[a])}</strong> {esc(seg[b])}</li>"

    trs = ["<tr>\n" + "\n".join(f"<td>{esc(c)}</td>" for c in row) + "\n</tr>" for row in rows]
    return "\n".join([
        "<ul>", li("fab_label", "fab_text"), li("fam_label", "fam_text"), li("prt_label", "prt_text"),
        li("des_label", "des_text"), li("care_label", "care_text"), li("size_label", "size_text"), "</ul>", "",
        f"<h3>{esc(seg['h3_chart'])}</h3>", '<table id="size-chart" class="size-chart">',
        "<thead><tr>", *[f"<th>{esc(h)}</th>" for h in seg["th"]], "</tr></thead>",
        "<tbody>", *trs, "</tbody>", "</table>", "",
        f"<p>{esc(seg['p1'])}</p>", "", f"<p>{esc(seg['p2'])}</p>", "",
        f"<h3>{esc(seg['h3_kf'])}</h3>", "<ul>",
        li("kf1_label", "kf1_text"), li("kf2_label", "kf2_text"), li("kf3_label", "kf3_text"),
        li("kf4_label", "kf4_text"), li("kf5_label", "kf5_text"), "</ul>", "", f"<p>{esc(seg['cta'])}</p>",
    ])


BODY = build_body(EN, table_rows())


def money(v) -> str:
    return f"{Decimal(str(v)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def variants() -> list[dict]:
    out = []
    for label, _maker, suffix, token, *_ in ROWS:
        PRICE = CHILD_PRICE if token == "KID" else ADULT_PRICE
        out.append({
            "price": PRICE, "compareAtPrice": money(Decimal(PRICE) + 10), "taxable": True, "inventoryPolicy": "DENY",
            "optionValues": [{"optionName": "Size", "name": label}, {"optionName": "Color", "name": COLOR[0]}],
            "inventoryItem": {"sku": f"DLM-{SHORTCODE}-{token}-{suffix}-{COLOR[1]}", "cost": money(Decimal(PRICE) * Decimal("0.5")),
                              "tracked": True, "requiresShipping": True},
        })
    return out


def metafields(pid: str) -> list[dict]:
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    return [
        mf("custom", "category1", t, "Family Matching"), mf("custom", "subcategory", t, "Sweaters"),
        mf("custom", "subcategory2", t, "Family Sweaters"), mf("custom", "pattern", t, PRINT_NAME),
        mf("custom", "style", t, "Crewneck Sweater"), mf("custom", "type", t, "Crewneck Sweater"),
        mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "unisex"),
        mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
        mf("mm-google-shopping", "custom_label_0", t, "Family Matching"), mf("mm-google-shopping", "custom_label_1", t, PRINT_NAME),
        mf("mm-google-shopping", "custom_label_2", t, "Valentine's Day"), mf("mm-google-shopping", "custom_label_3", t, "Crewneck Sweater"),
        mf("mm-google-shopping", "custom_label_4", t, "Matching Family Sweaters"),
        mf("shopify", "age-group", refs, json.dumps(["gid://shopify/Metaobject/128116523105", "gid://shopify/Metaobject/128116490337"])),
        mf("shopify", "color-pattern", refs, json.dumps(["gid://shopify/Metaobject/69600804961", "gid://shopify/Metaobject/69639733345"])),
        mf("shopify", "fabric", refs, json.dumps(["gid://shopify/Metaobject/69622366305"])),  # only the verified Polyester metaobject (same as the mommy-and-me listing)
        mf("shopify", "size", refs, json.dumps(SIZE_GIDS)),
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
    aud = {"KID": ("child", "Child Sweater"), "MOM": ("mother", "Mother Sweater"), "DAD": ("father", "Father Sweater")}
    chart = [{"audience": aud[r[3]][0], "role": aud[r[3]][1], "garment": "Sweater",
              "vendor_label": (f"Child {r[1]}" if r[3] == "KID" else f"Adult {r[1]}"), "chart_label": r[1], "picker_label": r[0],
              "sku_suffix": r[2], "age": r[9], "weight": r[4], "height": r[5], "chest_cm": r[6], "sleeve_cm": r[7], "length_cm": r[8]} for r in ROWS]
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
                                        {"name": "Color", "values": [{"name": COLOR[0]}]}]}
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
