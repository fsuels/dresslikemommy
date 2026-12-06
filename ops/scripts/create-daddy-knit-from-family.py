#!/usr/bin/env python3
"""Create a DRAFT Daddy & Me knit listing from a 森大 (senda, GOOD) knit already sold as Family Matching + Couples
(Experto Daddy & Me, CEO reuse unit 2026-12-06).

No new 1688 browsing. Child rows = the family listing's saved chart (ops/listings/size-chart-<family>.json, same
picker labels). Father S/M/L = the couples listing's Man S/M/L rows (maker L / XL / 3XL, the men's mapping Calidad
accepted on the couples listing). Shared sentences (fabric, print, design details, care, chart heading, chart note)
are copied from the family listing so their published translations can be reused.

Usage: create-daddy-knit-from-family.py yoke|halfzip|heart [--dry-run]
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain  # noqa: E402

LOCATION = "gid://shopify/Location/19326085"
TARGET_GENDER_DADDY = "gid://shopify/Metaobject/130231107681"  # same as the live Daddy and Me knits
BLOCKED_TERMS = ("1688", "alibaba", "taobao", "supplier", "vendor", "森大", "senda", "grinch", "disney", "season",
                 "bestseller", "best seller", "in stock", "ships in", "review", "warehouse")

CONFIGS = {
    "yoke": {
        "handle": "nordic-yoke-daddy-and-me-sweaters", "short": "NYDS", "pattern": "Nordic Yoke",
        "family": "nordic-yoke-family-matching-sweaters", "couples": "nordic-yoke-couples-sweaters",
        "title": "Nordic Yoke Daddy and Me Sweaters — Matching Knits",
        "seo_title": "Nordic Yoke Daddy & Me Sweaters | Dress Like Mommy",
        "seo_description": "Nordic Yoke: matching knit sweaters for dad and child, cream or gray with a black and white "
                           "patterned yoke. Child 6-12 Months to 13-14 Years, Father S–XL.",
        "colors": ["Cream", "Gray"], "color_codes": {"Cream": "CRM", "Gray": "GRY"},
        # Child 41.99 keeps landed under 50% at the 300 g child quote (CNY 52 + 8 + 13.5 + 60.51 = USD 20.16 = 48.0%);
        # Father 54.99 as on the couples listing (46.9% landed, net 46.0%).
        "child_price": "41.99", "father_price": "54.99",
        "style": "Crewneck Sweater", "garment": "Sweater",
        "intro": "One cozy Nordic knit for dad and his little one. Father and child wear the same black and white "
                 "patterned yoke on a cream or gray sweater, an easy matching look for winter walks, the holidays "
                 "and photos together.",
        "match": "The same knit sweater in child and men's sizes, in cream or gray; pick the same colour or one of each.",
        "extra_tags": ["Christmas Sweaters", "Crewneck Sweater", "Nordic", "Cream", "Gray"],
    },
    "halfzip": {
        "handle": "nordic-half-zip-daddy-and-me-sweaters", "short": "NHDS", "pattern": "Nordic Half Zip",
        "family": "nordic-half-zip-family-matching-sweaters", "couples": "nordic-half-zip-couples-sweaters",
        "title": "Nordic Half-Zip Daddy and Me Sweaters — Matching Knits",
        "seo_title": "Nordic Half-Zip Daddy & Me Sweaters | Dress Like Mommy",
        "seo_description": "Nordic Half-Zip: matching dark red polo-collar knit sweaters for dad and child with a cream "
                           "Nordic band. Child 6-12 Months to 13-14 Years, Father S–XL.",
        "colors": ["Dark Red"], "color_codes": {"Dark Red": "DRD"},
        # Prices as on the family (child 43.99, 47.6% landed) and couples (men 53.99, 49.7% landed) listings.
        "child_price": "43.99", "father_price": "53.99",
        "style": "Half-Zip Polo Sweater", "garment": "Sweater",
        "intro": "One warm half-zip knit for dad and his little one. The dark red polo-collar sweater with a cream "
                 "Nordic band gives father and child an easy matching look for winter outings and photos together.",
        "match": "The same knit sweater in child and men's sizes, in one dark red colourway.",
        "extra_tags": ["Half Zip", "Polo Sweater", "Nordic", "Dark Red", "Red"],
    },
    "heart": {
        "handle": "red-heart-daddy-and-me-sweaters", "short": "RHDS", "pattern": "Red Heart",
        "family": "red-heart-family-matching-sweaters", "couples": "red-heart-couples-sweaters",
        "title": "Red Heart Daddy and Me Sweaters — Matching Knits",
        "seo_title": "Red Heart Daddy & Me Sweaters | Dress Like Mommy",
        "seo_description": "Red Heart: matching cream knit sweaters for dad and child with red collar and cuffs and a "
                           "small red heart. Child 6-12 Months to 13-14 Years, Father S–XL.",
        "colors": ["Cream"], "color_codes": {"Cream": "CRM"},
        # Same prices as the live family listing (child 45.99) and couples listing (men 51.99), cost 50% of price.
        "child_price": "45.99", "father_price": "51.99",
        "style": "Crewneck Sweater", "garment": "Sweater",
        "intro": "One cozy knit for dad and his little one. Father and child wear the same cream crewneck with red "
                 "collar and cuffs and a small red heart on the chest, an easy matching look for winter days, "
                 "Valentine's Day and photos together.",
        "match": "The same knit sweater in child and men's sizes, in one cream colourway.",
        "print": "A cream knit crewneck with red ribbed collar and cuffs and one small red heart embroidered on the "
                 "chest, the same look for dad and child.",
        "extra_tags": ["Crewneck Sweater", "Heart", "Valentine's Day", "Cream", "Red"],
    },
}


def gql(api: str, token: str, query: str, variables: dict | None = None) -> dict:
    for attempt in range(30):  # the shared cost bucket is often drained by peers' jobs
        r = requests.post(api, headers={"X-Shopify-Access-Token": token, "Content-Type": "application/json"},
                          json={"query": query, "variables": variables or {}}, timeout=120)
        r.raise_for_status()
        d = r.json()
        if d.get("errors") and any(e.get("extensions", {}).get("code") == "THROTTLED" for e in d["errors"]):
            time.sleep(min(20, 2 + attempt * 2))
            continue
        if d.get("errors"):
            raise RuntimeError(json.dumps(d["errors"], ensure_ascii=False))
        return d["data"]
    raise RuntimeError("still throttled after 30 attempts")


def no_errors(errs) -> None:
    if errs:
        raise RuntimeError(json.dumps(errs, ensure_ascii=False))


def money(v) -> str:
    return f"{Decimal(str(v)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):.2f}"


def family_sentence(family_body: str, label: str) -> str:
    m = re.search(r"<strong>" + re.escape(label) + r"</strong>\s*(.*?)</li>", family_body, re.S)
    if not m:
        raise SystemExit(f"family body has no '{label}' line")
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()


FATHER_FROM_MAKER = {"Adult L": ("Father S", "S"), "Adult XL": ("Father M", "M"), "Adult 2XL": ("Father L", "L"),
                     "Adult 3XL": ("Father XL", "XL")}  # Calidad 2026-12-06: no gap at 75-85 kg
CHILD_RELABEL = {"Child 6-7 Years": ("Child 7-8 Years", "KID78Y", "7-8")}  # 120-130 cm is 7-8 by the age bands (Calidad)


def rows_for(cfg: dict) -> list[dict]:
    """Child rows and Father S-XL rows, all from the family listing's saved chart of the same maker offer."""
    fam = json.loads((ROOT / "ops/listings" / f"size-chart-{cfg['family']}.json").read_text())
    rows = []
    for r in fam:
        if r.get("audience") == "child":
            label, suffix, age = CHILD_RELABEL.get(r["picker_label"], (r["picker_label"], r["sku_suffix"], r["age"]))
            rows.append({"label": label, "role": "KID", "suffix": suffix, "maker": r["vendor_label"],
                         "age": age, "height": r["height"], "weight": r["weight"], "chest": r["chest_cm"],
                         "sleeve": r.get("sleeve_cm", "-"), "length": r["length_cm"], "price": cfg["child_price"]})
    for r in fam:
        if r.get("audience") == "adult" and r["vendor_label"] in FATHER_FROM_MAKER:
            label, suffix = FATHER_FROM_MAKER[r["vendor_label"]]
            rows.append({"label": label, "role": "DAD", "suffix": suffix, "maker": r["vendor_label"], "age": "-",
                         "height": "-", "weight": r["weight"], "chest": r["chest_cm"], "sleeve": r.get("sleeve_cm", "-"),
                         "length": r["length_cm"], "price": cfg["father_price"]})
    return rows


def unit(v, u: str) -> str:
    return "-" if v in ("-", None, "") else f"{v} {u}".replace("-", "–") if u == "cm" and "-" in str(v) else f"{v} {u}"


def build_body(cfg: dict, rows: list[dict], family_body: str) -> str:
    esc = lambda t: html.escape(t, quote=False)
    fam_note = re.findall(r"<p>(Each size is one knit sweater.*?)</p>", family_body, re.S)
    if not fam_note:
        raise SystemExit("family chart note not found")
    items = [("Matching look:", cfg["match"]),
             ("Fabric:", family_sentence(family_body, "Fabric:")),
             ("Print:", cfg.get("print") or family_sentence(family_body, "Print:")),
             ("Design details:", family_sentence(family_body, "Design details:")),
             ("Care:", family_sentence(family_body, "Care:")),
             ("Size range:", f"{rows[0]['label']} through {[r for r in rows if r['role'] == 'KID'][-1]['label']}, "
                             "and Father S through Father XL.")]
    th = ["Size", "Age", "Height (cm)", "Weight (kg)", "Chest/Bust (cm)", "Sleeve (cm)", "Garment Length (cm)"]
    trs = []
    for r in rows:
        cells = [r["label"], r["age"], unit(r["height"], "cm"), unit(r["weight"], "kg"), unit(r["chest"], "cm"),
                 unit(r["sleeve"], "cm"), unit(r["length"], "cm")]
        trs.append("<tr>\n" + "\n".join(f"<td>{esc(str(c))}</td>" for c in cells) + "\n</tr>")
    return "".join([
        f"<p>{esc(cfg['intro'])}</p>",
        "<ul>\n" + "\n".join(f"<li>\n<strong>{esc(a)}</strong> {esc(b)}</li>" for a, b in items) + "\n</ul>",
        "<h3>Size Chart - Sweater</h3>", '<table id="size-chart" class="size-chart">\n',
        "<thead><tr>\n" + "\n".join(f"<th>{esc(h)}</th>" for h in th) + "\n</tr></thead>\n",
        "<tbody>\n" + "\n".join(trs) + "\n</tbody>\n</table>",
        f"<p>{fam_note[0].strip()}</p>",
        "<p>Men's sizes run S to XL, and each size has its own row in the chart.</p>",
        "<p>Pick a size for dad and one for your child for a cozy matching look.</p>",
    ])


def main() -> None:
    key = sys.argv[1] if len(sys.argv) > 1 else ""
    if key not in CONFIGS:
        raise SystemExit(__doc__)
    dry = "--dry-run" in sys.argv
    cfg = CONFIGS[key]
    api = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
    token = load_access_token("")
    q = lambda query, v=None: gql(api, token, query, v)
    family_body = (ROOT / "ops/listings" / f"body-{cfg['family']}.html").read_text()
    rows = rows_for(cfg)
    body = build_body(cfg, rows, family_body)
    colors = cfg["colors"]
    tags = sorted(dict.fromkeys(["Daddy and Me", "Daddy and Me Sweaters", "Father Son", "Father Sweater", "Child Sweater",
                                 "Family Photos", "Sweaters", "Knit Sweater", "Long Sleeve Top", "Tops", "Fall", "Winter",
                                 cfg["pattern"], "dlm-design-repeat", *cfg["extra_tags"], *[r["label"] for r in rows]]),
                  key=str.lower)
    variants = []
    for r in rows:
        for c in colors:
            ov = [{"optionName": "Size", "name": r["label"]}] + ([{"optionName": "Color", "name": c}] if len(colors) > 1 else [])
            sku = f"DLM-{cfg['short']}-{r['role']}-{r['suffix']}" + (f"-{cfg['color_codes'][c]}" if len(colors) > 1 else "")
            variants.append({"price": r["price"], "compareAtPrice": money(Decimal(r["price"]) + 10), "taxable": True,
                             "inventoryPolicy": "DENY", "optionValues": ov,
                             "inventoryItem": {"sku": sku, "cost": money(Decimal(r["price"]) * Decimal("0.5")),
                                               "tracked": True, "requiresShipping": True}})
    # preflight
    payload = "\n".join([cfg["title"], cfg["seo_title"], cfg["seo_description"], body, ", ".join(tags)]).lower()
    errors = [f"blocked term: {t}" for t in BLOCKED_TERMS if t in payload]
    if re.search(r"https?://|www\.", payload):
        errors.append("URL in payload")
    if len(cfg["title"]) > 70 or len(cfg["seo_title"]) > 60 or len(cfg["seo_description"]) > 155:
        errors.append(f"title/SEO length {len(cfg['title'])}/{len(cfg['seo_title'])}/{len(cfg['seo_description'])}")
    if len({v['inventoryItem']['sku'] for v in variants}) != len(variants):
        errors.append("duplicate SKU")
    if errors:
        raise SystemExit("preflight failed: " + "; ".join(errors))
    (ROOT / "ops/listings" / f"body-{cfg['handle']}.html").write_text(body + "\n", encoding="utf-8")
    chart = [{"audience": "child" if r["role"] == "KID" else "father", "role": "Child Sweater" if r["role"] == "KID" else "Father Sweater",
              "garment": cfg["garment"], "vendor_label": r["maker"], "picker_label": r["label"], "sku_suffix": r["suffix"],
              "age": r["age"], "height": r["height"], "weight": r["weight"], "chest_cm": r["chest"], "sleeve_cm": r["sleeve"],
              "length_cm": r["length"]} for r in rows]
    (ROOT / "ops/listings" / f"size-chart-{cfg['handle']}.json").write_text(json.dumps(chart, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if dry:
        print(json.dumps({"title": cfg["title"], "variants": len(variants), "rows": [r["label"] for r in rows], "tags": tags}, indent=1, ensure_ascii=False))
        return
    existing = q("query($h:String!){productByHandle(handle:$h){id status variantsCount{count}}}", {"h": cfg["handle"]})["productByHandle"]
    resume = "--resume" in sys.argv
    if existing and not (resume and existing["status"] == "DRAFT" and existing["variantsCount"]["count"] == 1):
        raise SystemExit(f"{cfg['handle']} already exists; refusing to overwrite (--resume only fills a bare DRAFT)")
    src = {}
    for h in (cfg["family"], cfg["couples"]):
        p = q("query($h:String!){productByHandle(handle:$h){category{id} metafields(first:60){nodes{namespace key type value}}}}", {"h": h})["productByHandle"]
        src[h] = {(m["namespace"], m["key"]): m for m in p["metafields"]["nodes"]}
        src[h + ":category"] = p["category"]["id"]
    fam, cpl = src[cfg["family"]], src[cfg["couples"]]
    fam_sizes = json.loads(fam[("shopify", "size")]["value"])
    cpl_sizes = json.loads(cpl[("shopify", "size")]["value"])
    child_sizes = [g for g in fam_sizes if g not in cpl_sizes]
    size_gids = list(dict.fromkeys(child_sizes + cpl_sizes))
    options = [{"name": "Size", "values": [{"name": r["label"]} for r in rows]}]
    if len(colors) > 1:
        options.append({"name": "Color", "values": [{"name": c} for c in colors]})
    if existing:
        pid = existing["id"]
    else:
        pid = create(q, cfg, body, tags, src, options)
    finish(q, cfg, pid, rows, variants, fam, size_gids)


def create(q, cfg, body, tags, src, options) -> str:
    d = q("mutation($input:ProductInput!){productCreate(input:$input){product{id} userErrors{field message}}}",
          {"input": {"handle": cfg["handle"], "title": cfg["title"], "descriptionHtml": body, "vendor": "Dress Like Mommy",
                     "productType": "Daddy and Me Sweaters", "tags": tags, "status": "DRAFT", "category": src[cfg["family"] + ":category"],
                     "seo": {"title": cfg["seo_title"], "description": cfg["seo_description"]}, "productOptions": options}})
    no_errors(d["productCreate"]["userErrors"])
    return d["productCreate"]["product"]["id"]


def finish(q, cfg, pid, rows, variants, fam, size_gids) -> None:
    d = q("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkCreate(productId:$p,variants:$v,strategy:REMOVE_STANDALONE_VARIANT){
             productVariants{id inventoryItem{id}} userErrors{field message}}}""", {"p": pid, "v": variants})
    no_errors(d["productVariantsBulkCreate"]["userErrors"])
    items = [v["inventoryItem"]["id"] for v in d["productVariantsBulkCreate"]["productVariants"]]
    t, refs = "single_line_text_field", "list.metaobject_reference"
    mf = lambda ns, k, ty, v: {"ownerId": pid, "namespace": ns, "key": k, "type": ty, "value": v}
    mfs = [mf("custom", "category1", t, "Daddy and Me"), mf("custom", "subcategory", t, "Sweaters"),
           mf("custom", "subcategory2", t, "Family Sweaters"), mf("custom", "pattern", t, cfg["pattern"]),
           mf("custom", "style", t, cfg["style"]), mf("custom", "type", t, cfg["style"]),
           mf("mm-google-shopping", "custom_product", "boolean", "false"), mf("mm-google-shopping", "gender", t, "male"),
           mf("mm-google-shopping", "age_group", t, "adult"), mf("mm-google-shopping", "condition", t, "new"),
           mf("mm-google-shopping", "custom_label_0", t, "Daddy and Me"), mf("mm-google-shopping", "custom_label_1", t, cfg["pattern"]),
           mf("mm-google-shopping", "custom_label_2", t, "Winter"), mf("mm-google-shopping", "custom_label_3", t, cfg["style"]),
           mf("mm-google-shopping", "custom_label_4", t, "Daddy and Me Sweaters"),
           mf("shopify", "age-group", refs, fam[("shopify", "age-group")]["value"]),
           mf("shopify", "color-pattern", refs, fam[("shopify", "color-pattern")]["value"]),
           mf("shopify", "fabric", refs, fam[("shopify", "fabric")]["value"]),
           mf("shopify", "size", refs, json.dumps(size_gids)),
           mf("shopify", "target-gender", refs, json.dumps([TARGET_GENDER_DADDY])),
           mf("global", "title_tag", t, cfg["seo_title"]), mf("global", "description_tag", t, cfg["seo_description"])]
    for i in range(0, len(mfs), 25):
        d = q("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{field message}}}", {"m": mfs[i:i + 25]})
        no_errors(d["metafieldsSet"]["userErrors"])
    d = q("mutation($input:InventorySetQuantitiesInput!){inventorySetQuantities(input:$input){userErrors{field message}}}",
          {"input": {"name": "available", "reason": "correction", "ignoreCompareQuantity": True,
                     "quantities": [{"inventoryItemId": i, "locationId": LOCATION, "quantity": 100} for i in items]}})
    no_errors(d["inventorySetQuantities"]["userErrors"])
    print(json.dumps({"handle": cfg["handle"], "product_id": pid, "variants": len(items),
                      "n_child": sum(1 for r in rows if r["role"] == "KID")}))


if __name__ == "__main__":
    main()
