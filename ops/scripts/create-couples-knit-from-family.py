#!/usr/bin/env python3
"""Create a DRAFT couples knit listing from a live family-matching knit (Experto Couples, 2026-12-06).

Generalises create-nycs-nordic-yoke-couples-sweaters.py: same body layout, size model (Woman/Man rows mapped
to the maker's unisex adult rows, one row each in the chart) and Size x Color variants, driven by a config:
  ops/listings/couples-config-<handle>.json
The fabric, print, design and care sentences are read from the family listing's live English body, so their
published translations can be reused word for word (seed step); a print sentence that says "whole family" is
replaced by the config's print_text; colour-pattern and fabric metaobjects are
copied from the family listing. Intro, matching-look text, closing line, title and SEO come from the config;
size range, chart note and men's note are the NYCS sentences.

Usage: create-couples-knit-from-family.py <handle> [--dry-run]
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
HANDLE = [a for a in sys.argv[1:] if not a.startswith("--")][0]
CFG = json.loads((ROOT / "ops/listings" / f"couples-config-{HANDLE}.json").read_text(encoding="utf-8"))
API = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
TOKEN = load_access_token("")
LOCATION = "gid://shopify/Location/19326085"
VENDOR = "Dress Like Mommy"
TAXONOMY_GID = "gid://shopify/TaxonomyCategory/aa-1-13-12"
SIZE_GIDS = {"S": "gid://shopify/Metaobject/129975255137", "M": "gid://shopify/Metaobject/129975222369",
             "L": "gid://shopify/Metaobject/129975189601", "XL": "gid://shopify/Metaobject/129975287905",
             "2XL": "gid://shopify/Metaobject/129975156833"}
SHARED = {  # the NYCS couples sentences (translations already published on nordic-yoke-couples-sweaters)
    "size_text": "Woman S through Woman 2XL, and Man S through Man L.",
    "note": "Garment measurements in cm; chest is the full chest around the sweater. Weight is the recommended range for each size. Allow 1-3 cm difference.",
    "men": "Men's sizes run S to L only, and each size has its own row in the chart. Each size is one knit sweater; the jeans and shoes in the photos are not included. Compare the chart with a sweater that fits well today.",
}
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "森大", "senda", "四喜", "disney",
                 "person's", "season", "bestseller", "best seller", "in stock", "ships in", "review", "mom", "dad", "kid", "child", "family")
ROWS = [tuple(r) for r in CFG["rows"]]  # (picker label, maker size, sku suffix, role token, weight, height, chest, sleeve, length)
HAS_HEIGHT = any(r[5] not in ("", "-") for r in ROWS)
COLORS = [tuple(c) for c in CFG["colors"]]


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


def _txt(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def family_segments() -> tuple[dict, dict]:
    fam = gql("""query($h:String!){productByHandle(handle:$h){status descriptionHtml
        metafields(first:60){nodes{namespace key value}}}}""", {"h": CFG["family_handle"]})["productByHandle"]
    if not fam or fam["status"] != "ACTIVE":
        raise SystemExit(f"family listing not ACTIVE: {CFG['family_handle']}")
    b = fam["descriptionHtml"]
    li = [(_txt(a), _txt(t)) for a, t in re.findall(r"<li>\s*<strong>(.*?)</strong>\s*(.*?)</li>", b, re.S)]
    th = [_txt(x) for x in re.findall(r"<th>(.*?)</th>", b, re.S)]
    h3 = [_txt(x) for x in re.findall(r"<h3>(.*?)</h3>", b, re.S)]
    labels = [a for a, _ in li[:6]]
    need = ["Size", "Weight (kg)", "Height (cm)", "Chest/Bust (cm)", "Sleeve (cm)", "Garment Length (cm)"]
    # family bodies have 7 chart columns; Daddy & Me bodies add Pant/Hip/Waist, so columns are picked by name
    if labels != ["Fabric:", "Family story:", "Print:", "Design details:", "Care:", "Size range:"] or not set(need) <= set(th):
        raise SystemExit(f"family body layout changed: {labels} {th}")
    cols = ["Size", "Weight (kg)"] + (["Height (cm)"] if HAS_HEIGHT else []) + ["Chest/Bust (cm)", "Sleeve (cm)", "Garment Length (cm)"]
    seg = {"intro": CFG["intro"], "look_label": "Matching look:", "look_text": CFG["look_text"],
           "fab_label": li[0][0], "fab_text": li[0][1], "print_label": li[2][0], "print_text": CFG.get("print_text") or li[2][1],
           "design_label": li[3][0], "design_text": li[3][1], "care_label": li[4][0], "care_text": li[4][1],
           "size_label": li[5][0], "h3_chart": h3[0], "th": cols, "cta": CFG["cta"], **SHARED,
           **CFG.get("shared_override", {})}  # e.g. Man S-2XL listings replace the size range and men's note
    mfs = {(m["namespace"], m["key"]): m["value"] for m in fam["metafields"]["nodes"]}
    return seg, {"color-pattern": mfs.get(("shopify", "color-pattern")), "fabric": mfs.get(("shopify", "fabric"))}


def table_rows() -> list[list[str]]:
    out = []
    for r in ROWS:
        row = [r[0], f"{r[4]} kg"] + ([f"{r[5]} cm" if r[5] not in ("", "-") else "-"] if HAS_HEIGHT else [])
        out.append(row + [f"{r[6]} cm", f"{r[7]} cm", f"{r[8]} cm"])
    return out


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


def money(v) -> str:
    return f"{Decimal(str(v)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def variants() -> list[dict]:
    price = CFG["price"]
    out = []
    for label, _maker, suffix, token, *_ in ROWS:
        for color, ctok in COLORS:
            out.append({
                "price": price, "compareAtPrice": money(Decimal(price) + 10), "taxable": True, "inventoryPolicy": "DENY",
                "optionValues": [{"optionName": "Size", "name": label}, {"optionName": "Color", "name": color}],
                "inventoryItem": {"sku": f"DLM-{CFG['shortcode']}-{token}-{suffix}-{ctok}", "cost": money(Decimal(price) * Decimal("0.5")),
                                  "tracked": True, "requiresShipping": True},
            })
    return out


def tags() -> list[str]:
    return sorted(dict.fromkeys(["Couples", CFG["product_type"], "Matching Couples", "His and Hers", "Women's Sweater",
                                 "Men's Sweater", "Sweaters", "Knit Sweater", "Long Sleeve Top", "Tops", "dlm-design-repeat",
                                 CFG["print_name"], *[c for c, _ in COLORS], *CFG["extra_tags"], *[r[0] for r in ROWS]]), key=str.lower)


def metafields(pid: str, fam_mf: dict) -> list[dict]:
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    out = [
        mf("custom", "category1", t, "Couples"), mf("custom", "subcategory", t, "Sweaters"),
        mf("custom", "subcategory2", t, CFG["product_type"]), mf("custom", "pattern", t, CFG["print_name"]),
        mf("custom", "style", t, CFG["style"]), mf("custom", "type", t, CFG["style"]),
        mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "unisex"),
        mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
        mf("mm-google-shopping", "custom_label_0", t, "Couples"), mf("mm-google-shopping", "custom_label_1", t, CFG["print_name"]),
        mf("mm-google-shopping", "custom_label_2", t, CFG["season_label"]), mf("mm-google-shopping", "custom_label_3", t, CFG["style"]),
        mf("mm-google-shopping", "custom_label_4", t, CFG["product_type"]),
        mf("shopify", "age-group", refs, json.dumps(["gid://shopify/Metaobject/128116490337"])),
        mf("shopify", "size", refs, json.dumps(list(dict.fromkeys(SIZE_GIDS[r[0].split()[1]] for r in ROWS)))),
        mf("shopify", "target-gender", refs, json.dumps(["gid://shopify/Metaobject/129972502625"])),  # Unisex
        mf("global", "title_tag", t, CFG["seo_title"]), mf("global", "description_tag", t, CFG["seo_description"]),
    ]
    for key in ("color-pattern", "fabric"):
        if fam_mf.get(key):
            out.append(mf("shopify", key, refs, fam_mf[key]))
    return out


def preflight(body: str) -> None:
    errors = []
    payload = "\n".join([CFG["title"], CFG["seo_title"], CFG["seo_description"], CFG["intro"], CFG["look_text"], CFG["cta"], CFG.get("print_text", ""),
                         CFG["product_type"], ", ".join(tags()), CFG["media_alt"]]).lower()
    for term in BLOCKED_TERMS:
        if re.search(rf"\b{re.escape(term)}", payload.replace(VENDOR.lower(), "")):
            errors.append(f"blocked term: {term}")
    if re.search(r"https?://|www\.", payload + body.lower()):
        errors.append("URL in payload")
    if len(CFG["title"]) > 70 or len(CFG["seo_title"]) > 60 or len(CFG["seo_description"]) > 155:
        errors.append("title/SEO length")
    labels = [r[0] for r in ROWS]
    if len(set(labels)) != len(labels) or len({v["inventoryItem"]["sku"] for v in variants()}) != len(ROWS) * len(COLORS):
        errors.append("duplicate size label or SKU")
    if errors:
        raise SystemExit("preflight failed: " + "; ".join(errors))


def main() -> None:
    seg, fam_mf = family_segments()
    body = build_body(seg, table_rows())
    preflight(body)
    (ROOT / "ops/listings" / f"body-{HANDLE}.html").write_text(body + "\n", encoding="utf-8")
    chart = [{"audience": "woman" if r[0].startswith("Woman") else "man", "role": "Women's Sweater" if r[0].startswith("Woman") else "Men's Sweater",
              "garment": "Sweater", "vendor_label": f"Adult {r[1]}", "chart_label": r[1], "picker_label": r[0], "sku_suffix": r[2],
              "height": r[5] or "-", "weight": r[4], "chest_cm": r[6], "sleeve_cm": r[7], "length_cm": r[8]} for r in ROWS]
    (ROOT / "ops/listings" / f"size-chart-{HANDLE}.json").write_text(json.dumps(chart, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if DRY:
        print(json.dumps({"title": CFG["title"], "tags": tags(), "fam_mf": fam_mf, "variants": len(variants())}, indent=1, ensure_ascii=False))
        print(body)
        return
    existing = gql("query($h:String!){productByHandle(handle:$h){id status}}", {"h": HANDLE})["productByHandle"]
    if existing:
        raise SystemExit(f"{HANDLE} already exists ({existing}); refusing to overwrite")
    product_input = {"handle": HANDLE, "title": CFG["title"], "descriptionHtml": body, "vendor": VENDOR, "productType": CFG["product_type"],
                     "tags": tags(), "status": "DRAFT", "category": TAXONOMY_GID,
                     "seo": {"title": CFG["seo_title"], "description": CFG["seo_description"]},
                     "productOptions": [{"name": "Size", "values": [{"name": r[0]} for r in ROWS]},
                                        {"name": "Color", "values": [{"name": c} for c, _ in COLORS]}]}
    d = gql("mutation($input:ProductInput!){productCreate(input:$input){product{id} userErrors{field message}}}", {"input": product_input})
    no_errors(d["productCreate"]["userErrors"])
    pid = d["productCreate"]["product"]["id"]
    d = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkCreate(productId:$p,variants:$v,strategy:REMOVE_STANDALONE_VARIANT){
              productVariants{id sku inventoryItem{id}} userErrors{field message}}}""", {"p": pid, "v": variants()})
    no_errors(d["productVariantsBulkCreate"]["userErrors"])
    items = [v["inventoryItem"]["id"] for v in d["productVariantsBulkCreate"]["productVariants"]]
    mfs = metafields(pid, fam_mf)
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
