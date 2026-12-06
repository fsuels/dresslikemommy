#!/usr/bin/env python3
"""Create the DRAFT listing navy-raglan-daddy-and-me-sweatshirts (Experto Daddy & Me, 2026-12-05).

Same 四喜 navy raglan sweatshirt as navy-raglan-family-matching-sweatshirts, navy-raglan-siblings-matching-
sweatshirts and navy-raglan-couples-sweatshirts (all Calidad PASS), sold to father and child. No new 1688
browsing: sizes, unit costs and weights come from the family listing's saved evidence (its live size chart and
ops/listings/navy-raglan-family-matching-sweatshirts-activation-packet.json).

Sizes: Child 1-2 Years ... Child 11-12 Years = maker child 90-150 rows (as on the family listing).
Father M = maker XL, Father L = maker 2XL, Father XL = maker 3XL (the men's mapping Calidad accepted on the
couples listing of this sweatshirt). Father S and 2XL+ are not offered; the copy says father sizes run M to XL
only. Variant model: Size only (one colourway), as on the family listing. Shared sentences (fabric, care, chart
heading, column headers, chart note) are the family listing's, so their published translations are reused.

Usage: create-nrds-navy-raglan-daddy-and-me-sweatshirts.py [--dry-run]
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

HANDLE = "navy-raglan-daddy-and-me-sweatshirts"
SHORTCODE = "NRDS"
PRINT_NAME = "Navy Raglan"
TITLE = 'Navy Raglan Daddy and Me Sweatshirts — Matching Crewnecks'
SEO_TITLE = 'Navy Raglan Daddy & Me Sweatshirts | Dress Like Mommy'
SEO_DESCRIPTION = 'Navy Raglan: matching colour-block sweatshirts for dad and child, cream body, navy sleeves, red collar. Child 1-2 to 11-12 Years, Father M–XL.'
VENDOR = "Dress Like Mommy"
PRODUCT_TYPE = "Daddy and Me Sweatshirts"  # feeds /collections/daddy-and-me and /collections/daddy-me (TYPE contains "Daddy and Me")
TAXONOMY_GID = "gid://shopify/TaxonomyCategory/aa-1-13-14"
TAXONOMY_FULL_NAME = "Apparel & Accessories > Clothing > Clothing Tops > Sweatshirts"
CHILD_PRICE, FATHER_PRICE = "35.99", "44.99"  # the child and adult prices Calidad accepted on the family listing

# (picker label, maker size, sku role, sku suffix, age, height cm, weight kg, chest, length, price)
ROWS = [
    ("Child 1-2 Years", "90", "KID", "KID12Y", "1-2", "80-90", "9-12.5", 82, 40.5, CHILD_PRICE),
    ("Child 2-3 Years", "100", "KID", "KID23Y", "2-3", "90-100", "10-15", 86, 43.5, CHILD_PRICE),
    ("Child 4 Years", "110", "KID", "KID4Y", "4", "100-110", "15-20", 90, 46.5, CHILD_PRICE),
    ("Child 5-6 Years", "120", "KID", "KID56Y", "5-6", "110-120", "20-25", 94, 48.5, CHILD_PRICE),
    ("Child 7-8 Years", "130", "KID", "KID78Y", "7-8", "120-130", "25-30", 98, 51.5, CHILD_PRICE),
    ("Child 9-10 Years", "140", "KID", "KID910Y", "9-10", "130-140", "30-35", 102, 54.5, CHILD_PRICE),
    ("Child 11-12 Years", "150", "KID", "KID1112Y", "11-12", "140-150", "35-40", 106, 57.5, CHILD_PRICE),
    ("Father M", "XL", "DAD", "M", "-", "170-178", "70-80", 121, 71, FATHER_PRICE),
    ("Father L", "2XL", "DAD", "L", "-", "175-183", "80-90", 125, 73, FATHER_PRICE),
    ("Father XL", "3XL", "DAD", "XL", "-", "180-185", "90-97.5", 129, 75, FATHER_PRICE),
]
SIZE_GIDS = ["gid://shopify/Metaobject/129972863073", "gid://shopify/Metaobject/129972928609",  # child 2-3, 4-5
             "gid://shopify/Metaobject/129972961377",  # child 5-6
             "gid://shopify/Metaobject/129975222369", "gid://shopify/Metaobject/129975189601",
             "gid://shopify/Metaobject/129975287905"]  # adult M, L, XL (same honest matches as red-diamond daddy)

EN = {
    "intro": "One simple colour-block sweatshirt for dad and his little one. The cream body, navy raglan sleeves and red collar give father and child an easy matching look for weekend outings, school pick-ups and photos together, with no print or logo.",
    "fam_label": "Matching look:", "fam_text": "The same design in child and men's sizes: cream body, navy raglan sleeves, red ribbed crew neck, navy ribbed cuffs and a cream ribbed hem.",
    "fab_label": "Fabric:", "fab_text": "Soft fleece-back sweatshirt fabric: 65% cotton, 35% polyester.",
    "size_label": "Sizes:", "size_text": "Seven child sizes from Child 1-2 Years to Child 11-12 Years and three father sizes, Father M to Father XL only, with a relaxed, roomy cut; each size has its own row in the chart, so compare it with a sweatshirt that fits well today.",
    "care_label": "Care:", "care_text": "Follow the care label sewn into each garment.",
    "h3_chart": "Size Chart - Sweatshirt",
    "th": ["Size", "Age", "Height (cm)", "Weight (kg)", "Chest/Bust (cm)", "Garment Length (cm)"],
    "note": "Garment measurements in cm; chest is the full chest around the sweatshirt. Height and weight are the recommended ranges for each size. Allow 1-3 cm difference.",
    "cta": "Pick a size for dad and one for your child, and pair them with jeans and white sneakers for an easy matching look.",
}
MEDIA_ALT = "A father and son in matching cream sweatshirts with navy raglan sleeves and a red collar."
TAGS = sorted(dict.fromkeys([
    "Daddy and Me", "Daddy and Me Sweatshirts", "Father Son", "Father Sweatshirt", "Child Sweatshirt", "Family Photos",
    "Sweatshirts", "Crewneck Sweatshirt", "Raglan", "Colour Block", "Long Sleeve Top", "Tops", "Fall", "Winter",
    "Navy", PRINT_NAME, "dlm-design-repeat", *[r[0] for r in ROWS],
]), key=str.lower)
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "四喜", "sixi", "grinch", "disney",
                 "person's", "season", "bestseller", "best seller", "in stock", "ships in", "review")


def metric(value, unit: str) -> str:
    return f"{value} {unit}"


def table_rows() -> list[list[str]]:
    return [[r[0], r[4], metric(r[5], "cm"), metric(r[6], "kg"), metric(r[7], "cm"), metric(r[8], "cm")] for r in ROWS]


def build_body(seg: dict, rows: list[list[str]]) -> str:
    esc = lambda text: html.escape(text, quote=False)

    def li(a: str, b: str) -> str:
        return f"<li>\n<strong>{esc(seg[a])}</strong> {esc(seg[b])}</li>"

    trs = ["<tr>\n" + "\n".join(f"<td>{esc(c)}</td>" for c in row) + "\n</tr>" for row in rows]
    return "".join([
        f"<p>{esc(seg['intro'])}</p>", "<ul>\n" + "\n".join([li("fam_label", "fam_text"), li("fab_label", "fab_text"),
        li("size_label", "size_text"), li("care_label", "care_text")]) + "\n</ul>",
        f"<h3>{esc(seg['h3_chart'])}</h3>", '<table id="size-chart" class="size-chart">\n',
        "<thead><tr>\n" + "\n".join(f"<th>{esc(h)}</th>" for h in seg["th"]) + "\n</tr></thead>\n",
        "<tbody>\n" + "\n".join(trs) + "\n</tbody>\n</table>",
        f"<p>{esc(seg['note'])}</p>", f"<p>{esc(seg['cta'])}</p>",
    ])


BODY = build_body(EN, table_rows())


def money(v) -> str:
    return f"{Decimal(str(v)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def variants() -> list[dict]:
    out = []
    for label, _maker, role, suffix, *_rest in ROWS:
        price = _rest[-1]
        out.append({
            "price": price, "compareAtPrice": money(Decimal(price) + 10), "taxable": True, "inventoryPolicy": "DENY",
            "optionValues": [{"optionName": "Size", "name": label}],
            "inventoryItem": {"sku": f"DLM-{SHORTCODE}-{role}-{suffix}", "cost": money(Decimal(price) * Decimal("0.5")),
                              "tracked": True, "requiresShipping": True},
        })
    return out


def metafields(pid: str) -> list[dict]:
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    return [
        mf("custom", "category1", t, "Daddy and Me"), mf("custom", "subcategory", t, "Sweatshirts"),
        mf("custom", "subcategory2", t, "Family Sweatshirts"), mf("custom", "pattern", t, PRINT_NAME),
        mf("custom", "style", t, "Crewneck Sweatshirt"), mf("custom", "type", t, "Crewneck Sweatshirt"),
        mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "male"),
        mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
        mf("mm-google-shopping", "custom_label_0", t, "Daddy and Me"), mf("mm-google-shopping", "custom_label_1", t, PRINT_NAME),
        mf("mm-google-shopping", "custom_label_2", t, "Winter"), mf("mm-google-shopping", "custom_label_3", t, "Crewneck Sweatshirt"),
        mf("mm-google-shopping", "custom_label_4", t, "Daddy and Me Sweatshirts"),
        mf("shopify", "age-group", refs, json.dumps(["gid://shopify/Metaobject/128116523105", "gid://shopify/Metaobject/128116490337"])),
        mf("shopify", "color-pattern", refs, json.dumps(["gid://shopify/Metaobject/69641928801", "gid://shopify/Metaobject/69639766113", "gid://shopify/Metaobject/69600804961"])),
        mf("shopify", "fabric", refs, json.dumps(["gid://shopify/Metaobject/69622399073", "gid://shopify/Metaobject/69622366305"])),  # same cotton + polyester metaobjects as the family listing
        mf("shopify", "size", refs, json.dumps(SIZE_GIDS)),
        mf("shopify", "target-gender", refs, json.dumps(["gid://shopify/Metaobject/130231107681"])),  # same as the Daddy and Me knits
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
    chart = [{"audience": "child" if r[2] == "KID" else "father", "role": "Child Sweatshirt" if r[2] == "KID" else "Father Sweatshirt",
              "garment": "Sweatshirt", "vendor_label": f"Child {r[1]}" if r[2] == "KID" else f"Adult {r[1]}", "chart_label": r[1],
              "picker_label": r[0], "sku_suffix": r[3], "age": r[4], "height": r[5], "weight": r[6], "chest_cm": r[7],
              "length_cm": r[8]} for r in ROWS]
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
