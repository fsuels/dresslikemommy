#!/usr/bin/env python3
"""Read-only store health check (Experto Daddy & Me for the CEO, 2026-12-06).

Runs seven checks over every ACTIVE product through the Admin API token and prints FAILs grouped by the owning
category expert. No writes, no model calls, so it costs no tokens to run.

  1 variant_without_photo      ACTIVE product with a variant that has no photo
  2 fully_unavailable          ACTIVE product whose every variant is unavailable (+ first-24 positions in manual collections);
                               FAIL only when a shopper meets it above an available product in the first 24 of a
                               manual collection or the first 12 cards of an automatic (smart-sorted) collection
                               (ACTIVE products only); otherwise NOTE. Automatic collections are read in the order
                               the storefront shows them (public /collections/<handle>/products.json), because the
                               Admin API's BEST_SELLING order differs from the live page.
  3 maker_size_label           Size values that look like maker codes: number+T, number+cm, bare numbers, parenthesised
                               maker notes (FAIL); "Adult" and lowercase "years" are cosmetic (NOTE); a maker code
                               on a paused size (every variant with it unavailable) is a NOTE
  4 sleepwear_in_first16       Kids' sleepwear (pajama / nightgown types) in the first 16 of a non-pajama manual collection
  5 bad_related_product        related_products entry that is not ACTIVE, fully unavailable, the product itself, or sleepwear
  6 design_repeat_untagged     Same design name ACTIVE in two categories and more than one version lacks dlm-design-repeat
  7 narrow_first_photo         First photo narrower than 500 px
  8 paused_size_for_sale       Tracked variant still for sale with total available (all locations) <= 0 and policy CONTINUE

Usage: store_health_check.py [--json] [--report PATH] [--no-report]
Writes ops/category-team/state/store-health-latest.md (handles only: no secrets, no vendor URLs).
Each finding has a level: FAIL (exit code 1) or NOTE (listed, never fails the run).
Exit code 1 when any check FAILs, 0 when only NOTEs or clean, 2 on an API error.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

DEFAULT_REPORT = REPO_ROOT / "ops/category-team/state/store-health-latest.md"
API_VERSION = "2025-07"
CHECKS = {
    "variant_without_photo": "ACTIVE product with a variant that has no photo",
    "fully_unavailable": "ACTIVE product with every variant unavailable",
    "maker_size_label": "Size value looks like a maker code",
    "sleepwear_in_first16": "Kids' sleepwear in the first 16 of a manual collection",
    "bad_related_product": "related_products entry that should not be shown",
    "design_repeat_untagged": "Same design in two categories without dlm-design-repeat",
    "narrow_first_photo": "First photo narrower than 500 px",
    "paused_size_for_sale": "Variant at 0 or less still for sale (policy CONTINUE)",
}
OWNERS = ("mommy-and-me", "daddy-and-me", "family-matching", "siblings", "couples", "maternity", "unassigned")
CATEGORY_TOKENS = ("family-matching", "matching-family", "daddy-and-me", "mommy-and-me", "siblings", "couples",
                   "maternity", "daddy-me", "mommy-me")
SLEEPWEAR_RE = re.compile(r"pajama|pyjama|nightgown|sleepwear", re.I)
# (label, pattern, level). First match wins, so FAIL patterns come first.
MAKER_SIZE_RES = (
    ("T code", re.compile(r"\d\s*T\b|^\s*T\s?\d+\b"), "FAIL"),            # Boy 2T, Girl 1-2T, 3-4T, T110
    ("cm code", re.compile(r"\d\s*cm\b", re.I), "FAIL"),                  # 90cm, Child 110 cm
    ("bare number", re.compile(r"^\s*\d+(?:[.,]\d+)?\s*$"), "FAIL"),     # 120
    # Maker notes in brackets, e.g. "S (Adult Normal/Extended Version)"; a plain size conversion such as
    # "S (US 4)" or "M (EU 38)" is shopper-facing and allowed.
    ("maker note", re.compile(r"\((?!\s*(?:US|UK|EU|AU)\s*\d+(?:[-/]\d+)?\s*\))[^)]*\)", re.I), "FAIL"),
    ("Adult", re.compile(r"\bAdult\b", re.I), "NOTE"),
    ('lowercase "years"', re.compile(r"\byears?\b"), "NOTE"),
)
# Handle groups that share a design name but are different designs, confirmed by Calidad from the photos.
DESIGN_REPEAT_ALLOWLIST = (
    # 2026-12-06: pink/purple wildflowers on white vs coral hibiscus and palms on ivory.
    frozenset({"tropical-floral-mommy-and-me-swimsuits", "tropical-floral-family-matching-shirt-and-dress-outfit-set"}),
)
MIN_FIRST_PHOTO_WIDTH = 500
FIRST_N_AVAILABLE = 24
FIRST_N_AUTOMATIC = 12
STOREFRONT = "https://www.dresslikemommy.com"
FIRST_N_SLEEPWEAR = 16


def _has(text: str, pattern: str) -> bool:
    return re.search(r"(?<![a-z])(?:" + pattern + r")(?![a-z])", text) is not None


def owner_of(product: dict) -> str:
    """Owning category expert from the handle first, then collection membership."""
    h = product["handle"].lower()
    words = h.replace("-", " ")
    cols = set(product.get("collections") or [])
    if "maternity" in h or (product.get("productType") or "").lower().startswith("maternity") or "maternity" in cols:
        return "maternity"
    if _has(words, "couples?|his and hers"):
        return "couples"
    if _has(words, "siblings?"):
        return "siblings"
    if re.match(r"(daddy|father|dad|men|mens|men s)\b", words):
        return "daddy-and-me"
    if re.match(r"(mommy|mother|mom|mum)\b", words):
        return "mommy-and-me"
    if _has(words, "family|families"):
        return "family-matching"
    if _has(words, "daddy|father|dad|men s|men"):
        return "daddy-and-me"
    if _has(words, "mommy|mother|mom|daughter"):
        return "mommy-and-me"
    for col, owner in (("daddy-me", "daddy-and-me"), ("daddy-and-me", "daddy-and-me"), ("mommy-and-me", "mommy-and-me"),
                       ("siblings-matching-outfits", "siblings"), ("couples", "couples"), ("matching-outfits", "family-matching")):
        if col in cols:
            return owner
    return "unassigned"


def design_name(handle: str) -> str:
    """'red-cable-crew-daddy-and-me-sweaters' -> 'red-cable-crew'; '' when the handle has no category token."""
    best = None
    for token in CATEGORY_TOKENS:
        idx = handle.find("-" + token)
        if idx > 0 and (best is None or idx < best):
            best = idx
    return handle[:best] if best else ""


def is_sleepwear(product: dict) -> bool:
    return bool(SLEEPWEAR_RE.search(product.get("productType") or ""))


def fully_unavailable(product: dict) -> bool:
    variants = product.get("variants") or []
    return bool(variants) and not any(v.get("availableForSale") for v in variants)


def run_checks(data: dict) -> list[dict]:
    """data = {"products": [...ACTIVE products...], "collections": [{"handle", "manual", "active_order": [ids]}]}"""
    products = data["products"]
    by_id = {p["id"]: p for p in products}
    findings: list[dict] = []

    def add(check: str, product: dict, detail: str, level: str = "FAIL") -> None:
        findings.append({"check": check, "level": level, "owner": owner_of(product), "handle": product["handle"],
                         "detail": detail})

    positions: dict[str, list[str]] = defaultdict(list)
    # Sold-out products a shopper meets above an available product inside the first 24 of a manual collection.
    blocking: dict[str, list[str]] = defaultdict(list)
    for col in data.get("collections", []):
        manual = bool(col.get("manual"))
        limit = FIRST_N_AVAILABLE if manual else FIRST_N_AUTOMATIC
        order = [by_id.get(pid) for pid in col["active_order"]]
        last_available = max((i for i, prod in enumerate(order) if prod and not fully_unavailable(prod)), default=-1)
        for pos, pid in enumerate(col["active_order"], start=1):
            product = by_id.get(pid)
            if not product:
                continue
            if pos <= limit and pos - 1 < last_available and fully_unavailable(product):
                blocking[pid].append(f"{col['handle']}#{pos}" + ("" if manual else " (automatic)"))
            if not manual:
                continue
            if pos <= FIRST_N_AVAILABLE:
                positions[pid].append(f"{col['handle']}#{pos}")
            # Pajama collections are where sleepwear belongs; only flag it elsewhere.
            if pos <= FIRST_N_SLEEPWEAR and is_sleepwear(product) and not SLEEPWEAR_RE.search(col["handle"]):
                add("sleepwear_in_first16", product, f"{col['handle']} position {pos}")

    design_groups: dict[str, list[dict]] = defaultdict(list)
    for p in products:
        no_photo = [v["title"] for v in p.get("variants", []) if not v.get("hasMedia")]
        if no_photo:
            add("variant_without_photo", p, f"{len(no_photo)} of {len(p['variants'])} variants, e.g. {no_photo[0]}")
        if fully_unavailable(p):
            if blocking.get(p["id"]):
                add("fully_unavailable", p, "above available products (first 24 manual / 12 automatic): " + ", ".join(blocking[p["id"]]))
            else:
                where = ", ".join(positions.get(p["id"], [])) or "none"
                add("fully_unavailable", p, f"at the tail of the active cards or below 24 (first 24: {where})", "NOTE")
        live_sizes = {o for v in p.get("variants", []) if v.get("availableForSale") for o in v.get("options", [])}
        for value in p.get("sizeValues", []):
            for label, rx, level in MAKER_SIZE_RES:
                if rx.search(value):
                    paused = level == "FAIL" and "options" in (p.get("variants") or [{}])[0] and value not in live_sizes
                    add("maker_size_label", p, f'"{value}" ({label}{", paused" if paused else ""})',
                        "NOTE" if paused else level)
                    break
        oversell = [v["title"] for v in p.get("variants", [])
                    # quantity = variant inventoryQuantity, already the sum over every location (CEO 2026-12-06).
                    if v.get("tracked") and (v.get("quantity") or 0) <= 0 and v.get("policy") == "CONTINUE"
                    and v.get("availableForSale")]
        if oversell:
            add("paused_size_for_sale", p, f"{len(oversell)} variant(s), e.g. {oversell[0]}")
        for ref in p.get("related", []):
            target = by_id.get(ref["id"])
            reason = None
            if ref["id"] == p["id"]:
                reason = "points to itself"
            elif ref.get("status") != "ACTIVE" or target is None:
                reason = f"not ACTIVE ({ref.get('status', 'unknown')})"
            elif fully_unavailable(target):
                reason = "fully unavailable"
            elif is_sleepwear(target):
                reason = "kids' sleepwear"
            if reason:
                add("bad_related_product", p, f"{ref.get('handle', ref['id'])}: {reason}")
        width = p.get("firstPhotoWidth")
        if width is None:
            add("narrow_first_photo", p, "no first photo")
        elif width < MIN_FIRST_PHOTO_WIDTH:
            add("narrow_first_photo", p, f"{width} px")
        name = design_name(p["handle"])
        if name:
            design_groups[name].append(p)

    for name, group in design_groups.items():
        owners = {owner_of(p) for p in group}
        untagged = [p for p in group if "dlm-design-repeat" not in (p.get("tags") or [])]
        if any({x["handle"] for x in untagged} <= allowed for allowed in DESIGN_REPEAT_ALLOWLIST):
            continue
        if len(owners) > 1 and len(untagged) > 1:
            others = ", ".join(sorted(x["handle"] for x in untagged))
            for p in untagged:
                add("design_repeat_untagged", p, f"design '{name}' untagged in: {others}")
    return findings


def render_markdown(findings: list[dict], counts: dict, stamp: str, product_count: int) -> str:
    lines = [
        "# Store health check (latest run)",
        "",
        f"Run {stamp} by ops/scripts/store_health_check.py, read-only, {product_count} ACTIVE products. "
        "Owners come from the handle, then collection membership. Each expert fixes only its own rows.",
        "",
        "Counts are a snapshot: stock, status and collection order change hourly. Before quoting a count older than "
        "90 minutes, re-run with `--json --no-report` (read-only, no tokens) and quote that run.",
        "",
        "| Check | FAILs | NOTEs |",
        "|---|---|---|",
    ]
    notes = {c: sum(1 for f in findings if f["check"] == c and f.get("level") == "NOTE") for c in CHECKS}
    lines += [f"| {CHECKS[c]} (`{c}`) | {counts.get(c, 0)} | {notes[c]} |" for c in CHECKS]
    for level, title in (("FAIL", "FAILs (fix)"), ("NOTE", "NOTEs (cosmetic or low risk, no action required)")):
        rows_at = [f for f in findings if f.get("level", "FAIL") == level]
        if not rows_at:
            continue
        lines += ["", f"# {title}"]
        by_owner: dict[str, list[dict]] = defaultdict(list)
        for f in rows_at:
            by_owner[f["owner"]].append(f)
        for owner in OWNERS:
            rows = by_owner.get(owner)
            if not rows:
                continue
            merged: dict[tuple[str, str], list[str]] = defaultdict(list)  # one line per check and listing
            for f in rows:
                merged[(f["check"], f["handle"])].append(f["detail"])
            lines += ["", f"## {owner} {level} ({len(rows)} rows, {len(merged)} lines)", ""]
            for (check, handle), details in sorted(merged.items(),
                                                   key=lambda kv: (list(CHECKS).index(kv[0][0]), kv[0][1])):
                lines.append(f"- `{check}` {handle}: {'; '.join(details)}")
    if not any(f.get("level", "FAIL") == "FAIL" for f in findings):
        lines += ["", "No FAILs."]
    return "\n".join(lines) + "\n"


class Admin:
    def __init__(self, domain: str, token: str):
        self.url = f"https://{domain}/admin/api/{API_VERSION}/graphql.json"
        self.token = token

    def gql(self, query: str, variables: dict | None = None) -> dict:
        body = json.dumps({"query": query, "variables": variables or {}}).encode()
        for attempt in range(30):  # patient: peers share the rate bucket
            req = urllib.request.Request(self.url, data=body, headers={
                "Content-Type": "application/json", "X-Shopify-Access-Token": self.token})
            try:
                with urllib.request.urlopen(req, timeout=90) as resp:
                    payload = json.loads(resp.read())
            except urllib.error.HTTPError as exc:
                if exc.code in (429, 502, 503) and attempt < 29:
                    time.sleep(2 + 3 * attempt)
                    continue
                raise
            errors = payload.get("errors") or []
            throttled = any((e.get("extensions") or {}).get("code") == "THROTTLED"
                            or "throttled" in str(e.get("message", "")).lower() for e in errors)
            if throttled and attempt < 29:  # the store's rate bucket is shared with other sessions
                cost = (payload.get("extensions") or {}).get("cost") or {}
                status = cost.get("throttleStatus") or {}
                need = (cost.get("requestedQueryCost") or 0) - (status.get("currentlyAvailable") or 0)
                time.sleep(max(2.0, need / (status.get("restoreRate") or 50) + 1) + min(3 * attempt, 30))
                continue
            if errors:
                raise RuntimeError("; ".join(e.get("message", "error") for e in errors))
            return payload["data"]
        raise RuntimeError("throttled")


PRODUCTS_Q = """query($c:String){products(first:10,after:$c,query:"status:active"){pageInfo{hasNextPage endCursor}
 nodes{id handle productType tags collections(first:40){nodes{handle}}
  featuredMedia{... on MediaImage{image{width}}}
  options{name values}
  variants(first:100){nodes{title availableForSale inventoryQuantity inventoryPolicy inventoryItem{tracked}
   selectedOptions{value} media(first:1){nodes{id}}}}
  metafield(namespace:"shopify--discovery--product_recommendation",key:"related_products"){
   references(first:20){nodes{... on Product{id handle status}}}}}}}"""
COLLECTIONS_Q = """query($c:String){collections(first:100,after:$c){pageInfo{hasNextPage endCursor} nodes{id handle sortOrder}}}"""
COLLECTION_PRODUCTS_Q = """query($id:ID!){collection(id:$id){products(first:250,sortKey:COLLECTION_DEFAULT){nodes{id status}}}}"""


def storefront_first_cards(handle: str, limit: int) -> list[str]:
    """Handles of the first cards a shopper sees in a collection (public storefront JSON; no token)."""
    url = f"{STOREFRONT}/collections/{handle}/products.json?limit={limit}"
    request = urllib.request.Request(url, headers={"User-Agent": "dlm-store-health-check"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return [p["handle"] for p in json.load(response).get("products", [])][:limit]
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return []  # collection not published to the online store
            if exc.code != 429 or attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))
    return []


def fetch_store(admin: Admin) -> dict:
    products, cursor = [], None
    while True:
        page = admin.gql(PRODUCTS_Q, {"c": cursor})["products"]
        for n in page["nodes"]:
            size_values = [v for o in n["options"] if "size" in o["name"].lower() for v in o["values"]]
            refs = ((n.get("metafield") or {}).get("references") or {}).get("nodes") or []
            products.append({
                "id": n["id"], "handle": n["handle"], "productType": n.get("productType") or "", "tags": n.get("tags") or [],
                "collections": [c["handle"] for c in n["collections"]["nodes"]],
                "firstPhotoWidth": ((n.get("featuredMedia") or {}).get("image") or {}).get("width"),
                "sizeValues": size_values,
                "variants": [{"title": v["title"], "availableForSale": v["availableForSale"],
                              "hasMedia": bool(v["media"]["nodes"]), "quantity": v.get("inventoryQuantity"),
                              "policy": v.get("inventoryPolicy"), "tracked": (v.get("inventoryItem") or {}).get("tracked"),
                              "options": [o["value"] for o in v.get("selectedOptions") or []]}
                             for v in n["variants"]["nodes"]],
                "related": [r for r in refs if r],
            })
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    by_handle = {p["handle"]: p["id"] for p in products}
    collections, cursor = [], None
    while True:
        page = admin.gql(COLLECTIONS_Q, {"c": cursor})["collections"]
        for c in page["nodes"]:
            if c["sortOrder"] != "MANUAL":
                handles = storefront_first_cards(c["handle"], FIRST_N_AUTOMATIC)
                if handles:
                    collections.append({"handle": c["handle"], "manual": False,
                                        "active_order": [by_handle[h] for h in handles if h in by_handle]})
                continue
            nodes = admin.gql(COLLECTION_PRODUCTS_Q, {"id": c["id"]})["collection"]["products"]["nodes"]
            collections.append({"handle": c["handle"], "manual": True,
                                "active_order": [x["id"] for x in nodes if x["status"] == "ACTIVE"]})
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    return {"products": products, "collections": collections}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="print findings as JSON on stdout")
    parser.add_argument("--report", default=str(DEFAULT_REPORT), help="markdown report path")
    parser.add_argument("--no-report", action="store_true", help="do not write the markdown report")
    args = parser.parse_args(argv)
    from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain

    try:
        data = fetch_store(Admin(resolve_store_domain(), load_access_token()))
    except Exception as exc:  # report the class of error only; never echo tokens
        print(f"store health check: API error ({type(exc).__name__}: {str(exc)[:200]})", file=sys.stderr)
        return 2
    findings = run_checks(data)
    counts = {c: sum(1 for f in findings if f["check"] == c and f["level"] == "FAIL") for c in CHECKS}
    notes = {c: sum(1 for f in findings if f["check"] == c and f["level"] == "NOTE") for c in CHECKS}
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    if not args.no_report:
        Path(args.report).write_text(render_markdown(findings, counts, stamp, len(data["products"])), encoding="utf-8")
    if args.json:
        print(json.dumps({"run": stamp, "active_products": len(data["products"]), "counts": counts,
                          "notes": notes, "findings": findings}, indent=1, ensure_ascii=False))
    else:
        print(f"{len(data['products'])} ACTIVE products; FAILs: " + ", ".join(f"{c}={n}" for c, n in counts.items())
              + "; NOTEs: " + ", ".join(f"{c}={n}" for c, n in notes.items() if n))
    return 1 if any(counts.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
