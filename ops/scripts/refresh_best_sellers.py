#!/usr/bin/env python3
"""Refresh the best-sellers collection from real sales (owner: Experto Family Matching).

Rule (set 2026-12-05, CEO): active products, net units sold in the last 90 days,
qualify with 5+ units, or 4 units and 2+ orders; children's/any sleepwear excluded
(owner hold on kids' loose sleepwear); at most 24, ranked by units then orders.
Public copy depends on this rule: the page says "Ranked by units ordered in the last 90 days" (Experto SEO,
commit 522e540). If the rule, the window or the weekly run changes, tell Experto SEO first.
The collection `best-sellers` is a smart collection with the single rule
TAG EQUALS `dlm-best-seller-90d`; this script only moves that tag.

Where the numbers come from:
- The Admin token has read_orders but not read_all_orders, so Shopify only returns
  orders from the last 60 days. Days older than RECENT_DAYS come from the ledger
  `ops/category-team/state/best_sellers_daily.json` (seeded from ShopifyQL through the
  Shopify connector; every --apply run writes the recent days back, so the ledger
  keeps the history the token cannot see).
- Recent days are counted from Admin orders: line-item quantity on the order day
  (test and cancelled orders skipped), minus refunded quantity on the refund day.
- `--units-file F` replaces both with an exact 90-day export:
  JSON {"<product id>": [units, orders], ...} (e.g. ShopifyQL `FROM sales SHOW
  net_items_sold, orders GROUP BY product_id SINCE -90d`). Use it when a session
  with the connector is available; a routine without the connector uses the ledger path.

  refresh_best_sellers.py              dry run: print ranking and tag diff
  refresh_best_sellers.py --apply      apply tag moves, save before-state, update ledger
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain  # noqa: E402

TAG = "dlm-best-seller-90d"
COLLECTION = "best-sellers"
WINDOW_DAYS = 90
RECENT_DAYS = 58          # safely inside the token's 60-day order window
MIN_PRODUCTS, MAX_PRODUCTS = 12, 24
SLEEPWEAR = ("pajama", "pyjama", "nightgown", "onesie", "sleepwear", "sleep dress", "sleep set")
LEDGER = ROOT / "ops/category-team/state/best_sellers_daily.json"
RUNS = ROOT / "ops/category-team/state/best-sellers-refresh"

API = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
TOKEN = load_access_token("")


def gql(query: str, variables: dict | None = None) -> dict:
    for i in range(12):
        r = requests.post(API, headers={"X-Shopify-Access-Token": TOKEN, "Content-Type": "application/json"},
                          json={"query": query, "variables": variables or {}}, timeout=120)
        r.raise_for_status()
        data = r.json()
        if data.get("errors") and any("THROTTLED" in json.dumps(e) for e in data["errors"]):
            time.sleep(4 + 2 * i)
            continue
        if data.get("errors"):
            raise RuntimeError(json.dumps(data["errors"]))
        return data["data"]
    raise RuntimeError("throttled 12 times")


def pid(gid: str) -> str:
    return gid.rsplit("/", 1)[-1]


def recent_days(since: dt.date) -> dict:
    """{day: {product id: [units, orders]}} counted from Admin orders since `since`."""
    days: dict = {}

    def add(day: str, p: str, units: int, orders: int) -> None:
        cell = days.setdefault(day, {}).setdefault(p, [0, 0])
        cell[0] += units
        cell[1] += orders

    q = """query($c:String,$q:String!){orders(first:50,after:$c,query:$q,sortKey:CREATED_AT){
      pageInfo{hasNextPage endCursor}
      nodes{createdAt test cancelledAt
        lineItems(first:100){nodes{quantity product{id}}}
        refunds{createdAt refundLineItems(first:100){nodes{quantity lineItem{product{id}}}}}}}}"""
    cur = None
    while True:
        r = gql(q, {"c": cur, "q": f"created_at:>={since.isoformat()}"})["orders"]
        for o in r["nodes"]:
            if o["test"] or o["cancelledAt"]:
                continue
            day = o["createdAt"][:10]
            seen = set()
            for li in o["lineItems"]["nodes"]:
                if not li["product"]:
                    continue
                p = pid(li["product"]["id"])
                add(day, p, li["quantity"], 0 if p in seen else 1)
                seen.add(p)
            for rf in o["refunds"]:
                for rl in rf["refundLineItems"]["nodes"]:
                    if rl["lineItem"]["product"] and rl["quantity"]:
                        add(rf["createdAt"][:10], pid(rl["lineItem"]["product"]["id"]), -rl["quantity"], 0)
        if not r["pageInfo"]["hasNextPage"]:
            return days
        cur = r["pageInfo"]["endCursor"]


def totals(today: dt.date, units_file: str | None) -> tuple[dict, dict]:
    if units_file:
        return {p: list(v) for p, v in json.loads(Path(units_file).read_text()).items()}, {}
    start, cut = today - dt.timedelta(days=WINDOW_DAYS), today - dt.timedelta(days=RECENT_DAYS)
    ledger = json.loads(LEDGER.read_text())
    fresh = {d: v for d, v in recent_days(cut).items() if d >= cut.isoformat()}
    merged = {d: v for d, v in ledger["days"].items() if start.isoformat() <= d < cut.isoformat()}
    merged.update(fresh)
    tot: dict = {}
    for v in merged.values():
        for p, (u, o) in v.items():
            t = tot.setdefault(p, [0, 0])
            t[0] += u
            t[1] += o
    keep = {d: v for d, v in ledger["days"].items() if d >= start.isoformat() and d < cut.isoformat()}
    keep.update(fresh)
    ledger["days"] = dict(sorted(keep.items()))
    return tot, ledger


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--units-file")
    a = ap.parse_args()
    today = dt.date.today()
    tot, ledger = totals(today, a.units_file)

    cands = [p for p, (u, o) in tot.items() if u >= 5 or (u == 4 and o >= 2)]
    info = {}
    for p in cands:
        n = gql("query($id:ID!){product(id:$id){id handle title status productType}}", {"id": f"gid://shopify/Product/{p}"})["product"]
        if n:
            info[p] = n
    def is_sleep(n: dict) -> bool:
        return any(k in f"{n['title']} {n['productType']}".lower() for k in SLEEPWEAR)
    pick = sorted((p for p in cands if p in info and info[p]["status"] == "ACTIVE" and not is_sleep(info[p])),
                  key=lambda p: (-tot[p][0], -tot[p][1], info[p]["handle"]))[:MAX_PRODUCTS]
    skipped = [(info[p]["handle"], tot[p][0], "sleepwear" if is_sleep(info[p]) else info[p]["status"])
               for p in cands if p in info and p not in pick]

    coll = gql('query($h:String!){collectionByHandle(handle:$h){id ruleSet{appliedDisjunctively rules{column relation condition}}}}', {"h": COLLECTION})["collectionByHandle"]
    rules = coll["ruleSet"]["rules"] if coll and coll["ruleSet"] else []
    rule_ok = len(rules) == 1 and rules[0]["column"] == "TAG" and rules[0]["condition"] == TAG
    tagged, cur = [], None
    while True:
        r = gql('query($c:String,$q:String!){products(first:100,after:$c,query:$q){pageInfo{hasNextPage endCursor} nodes{id handle}}}',
                {"c": cur, "q": f"tag:'{TAG}'"})["products"]
        tagged += r["nodes"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        cur = r["pageInfo"]["endCursor"]
    have = {pid(n["id"]): n["handle"] for n in tagged}
    add = [p for p in pick if p not in have]
    drop = [p for p in have if p not in pick]

    print(f"window {WINDOW_DAYS}d to {today}  source={'units-file' if a.units_file else f'ledger + Admin orders (last {RECENT_DAYS}d)'}")
    print(f"collection rule is tag-only: {rule_ok}")
    print(f"qualifying: {len(pick)} (min {MIN_PRODUCTS}, max {MAX_PRODUCTS})")
    for i, p in enumerate(pick, 1):
        print(f"{i:2d}. {tot[p][0]:3d} units {tot[p][1]:2d} orders  {info[p]['handle']}")
    for h, u, why in skipped:
        print(f"    skipped: {h} ({u} units, {why})")
    print(f"tag diff: +{len(add)} -{len(drop)}")
    for p in add:
        print("  + " + info[p]["handle"])
    for p in drop:
        print("  - " + have[p])

    if len(pick) < MIN_PRODUCTS:
        print(f"REFUSED: only {len(pick)} products qualify (< {MIN_PRODUCTS}); nothing written.")
        return 2
    if not a.apply:
        print("dry run: nothing written (use --apply).")
        return 0
    if not rule_ok:
        print("REFUSED: best-sellers rule is not TAG EQUALS the reserved tag; fix that first.")
        return 3

    RUNS.mkdir(parents=True, exist_ok=True)
    before = {"date": today.isoformat(), "rule": rules, "tagged_before": have,
              "pick": {p: {"handle": info[p]["handle"], "units": tot[p][0], "orders": tot[p][1]} for p in pick},
              "add": add, "drop": drop}
    (RUNS / f"{today.isoformat()}.json").write_text(json.dumps(before, indent=1) + "\n")
    for p in add:
        e = gql('mutation($id:ID!,$t:[String!]!){tagsAdd(id:$id,tags:$t){userErrors{message}}}', {"id": f"gid://shopify/Product/{p}", "t": [TAG]})["tagsAdd"]["userErrors"]
        if e:
            print("tagsAdd error", p, e)
    for p in drop:
        e = gql('mutation($id:ID!,$t:[String!]!){tagsRemove(id:$id,tags:$t){userErrors{message}}}', {"id": f"gid://shopify/Product/{p}", "t": [TAG]})["tagsRemove"]["userErrors"]
        if e:
            print("tagsRemove error", p, e)
    if ledger:
        LEDGER.write_text(json.dumps(ledger, indent=1) + "\n")
    for _ in range(12):
        c = gql('query($h:String!){collectionByHandle(handle:$h){productsCount{count}}}', {"h": COLLECTION})["collectionByHandle"]["productsCount"]["count"]
        if c == len(pick):
            break
        time.sleep(10)
    print(f"applied: +{len(add)} -{len(drop)}; collection now {c} products (expected {len(pick)}); before-state {RUNS.relative_to(ROOT)}/{today.isoformat()}.json")
    return 0 if c == len(pick) else 1


if __name__ == "__main__":
    sys.exit(main())
