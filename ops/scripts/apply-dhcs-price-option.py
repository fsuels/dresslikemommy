#!/usr/bin/env python3
"""Double Heart couples sweatshirts: apply one of the two prepared price options (Frank's answer).
Dry run by default; --apply writes. Usage: apply-dhcs-price-option.py --option A|B [--apply]
Option rows live in ops/listings/double-heart-couples-sweatshirts-price-options.json."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import requests
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain  # noqa: E402
API = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
SPEC = json.loads((ROOT / "ops/listings/double-heart-couples-sweatshirts-price-options.json").read_text())

def gql(query, variables=None):
    r = requests.post(API, headers={"X-Shopify-Access-Token": load_access_token(""), "Content-Type": "application/json"},
                      json={"query": query, "variables": variables or {}}, timeout=120)
    r.raise_for_status(); d = r.json()
    if d.get("errors"): raise RuntimeError(json.dumps(d["errors"]))
    return d["data"]

def live():
    p = gql('query($id:ID!){product(id:$id){handle status variants(first:50){nodes{id price compareAtPrice selectedOptions{name value}}}}}', {"id": SPEC["product_id"]})["product"]
    assert p["handle"] == SPEC["handle"], p["handle"]
    return p

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--option", required=True, choices=["A", "B"]); ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(); target = SPEC["options"][a.option]
    p = live(); allowed = {(o["price"], o["compareAtPrice"]) for opt in SPEC["options"].values() for o in opt.values()}
    plan = []
    for v in p["variants"]["nodes"]:
        color = {o["name"]: o["value"] for o in v["selectedOptions"]}["Color"]
        cur = (v["price"], v["compareAtPrice"]); want = (target[color]["price"], target[color]["compareAtPrice"])
        assert cur in allowed, f"unexpected live price {cur} on {v['id']}: stop"
        if cur != want: plan.append({"id": v["id"], "price": want[0], "compareAtPrice": want[1], "color": color, "from": cur})
    print(f"{SPEC['handle']} status={p['status']} option={a.option}: {len(plan)} of {len(p['variants']['nodes'])} variants change")
    for r in plan[:3]: print("  e.g.", r["color"], r["from"], "->", (r["price"], r["compareAtPrice"]))
    if not a.apply or not plan:
        print("dry run" if not a.apply else "nothing to change"); return
    r = gql('mutation($pid:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$pid,variants:$v){userErrors{field message}}}',
            {"pid": SPEC["product_id"], "v": [{"id": x["id"], "price": x["price"], "compareAtPrice": x["compareAtPrice"]} for x in plan]})
    assert not r["productVariantsBulkUpdate"]["userErrors"], r
    after = live(); bad = [v["id"] for v in after["variants"]["nodes"] if (v["price"], v["compareAtPrice"]) != (target[{o["name"]: o["value"] for o in v["selectedOptions"]}["Color"]]["price"], target[{o["name"]: o["value"] for o in v["selectedOptions"]}["Color"]]["compareAtPrice"])]
    print("readback", "OK" if not bad else f"MISMATCH {bad}")

if __name__ == "__main__":
    main()
