"""Siblings Valentine switch for 2026-12-26 (plan: siblings-valentine-2026-12-26-plan.json).

python3 siblings-valentine-2026-12-26-apply.py dry    -> compares the live state with the plan, writes nothing
python3 siblings-valentine-2026-12-26-apply.py apply  -> applies the collection order and the 3 cover swaps, then reads back
Gates (check before 'apply'): CEO yes on the order, SEO 12-20 readout in, top-10 stock check. Uses the store helpers in ops/sourcing.
"""
import json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if not (ROOT / "ops/sourcing/autosource.py").exists() or "dlm-ceo-worktrees" in str(ROOT):
    ROOT = Path.home() / "Projects/dresslikemommy"  # sparse commit worktrees lack the store helpers
sys.path.insert(0, str(ROOT / "ops/sourcing"))
import autosource as AS  # noqa: E402
sys.path.insert(0, str(AS.T / "ai_images"))
import attach_images as A  # noqa: E402

PLAN = json.loads((Path(__file__).parent / "siblings-valentine-2026-12-26-plan.json").read_text())
C = PLAN["collection"]


def live_order():
    r = A.gql('query($id:ID!){collection(id:$id){products(first:100,sortKey:COLLECTION_DEFAULT){nodes{id handle variants(first:100){nodes{availableForSale}}}}}}', {"id": C["id"]})
    return r["collection"]["products"]["nodes"]


def media(pid):
    p = A.gql('query($id:ID!){product(id:$id){media(first:20){nodes{id}} variants(first:20){nodes{id image{altText}}}}}', {"id": pid})["product"]
    return [m["id"] for m in p["media"]["nodes"]], p["variants"]["nodes"]


mode = sys.argv[1] if len(sys.argv) > 1 else "dry"
nodes = live_order()
live = [n["handle"] for n in nodes]
want = [x["handle"] for x in C["after"]]
extra, missing = set(live) - set(want), set(want) - set(live)
print("collection: live", len(live), "plan", len(want), "| new in live:", sorted(extra), "| gone from live:", sorted(missing))
soldout = [n["handle"] for n in nodes if not any(v["availableForSale"] for v in n["variants"]["nodes"])]
print("sold out now:", soldout)
for h, cv in PLAN["covers"].items():
    m, _ = media(cv["product"])
    print(h, "cover state:", "BEFORE" if m == cv["media_before"] else "AFTER" if m == cv["media_after"] else "CHANGED SINCE PLAN")

if mode == "apply":
    assert not missing, "plan handles missing from the collection: re-plan"
    # final order: plan order, new listings before the DRAFTs, every sold-out listing last
    final = [h for h in want if h in live and h not in soldout]
    final = final[:-3] + sorted(extra - set(soldout)) + final[-3:] if extra else final
    final += [h for h in want if h in soldout] + sorted(set(soldout) - set(want))
    ids = {n["handle"]: n["id"] for n in nodes}
    moves = [{"id": ids[h], "newPosition": str(i)} for i, h in enumerate(final)]
    r = A.gql('mutation($id:ID!,$m:[MoveInput!]!){collectionReorderProducts(id:$id,moves:$m){job{id} userErrors{message}}}', {"id": C["id"], "m": moves})["collectionReorderProducts"]
    assert not r["userErrors"], r
    for _ in range(30):
        time.sleep(2)
        if [n["handle"] for n in live_order()] == final:
            break
    print("order readback ok:", [n["handle"] for n in live_order()] == final)
    for h, cv in PLAN["covers"].items():
        m, _ = media(cv["product"])
        assert m == cv["media_before"], (h, "media changed since the plan: stop and re-plan")
        moves = [{"id": mid, "newPosition": str(i)} for i, mid in enumerate(cv["media_after"])]
        r = A.gql('mutation($id:ID!,$m:[MoveInput!]!){productReorderMedia(id:$id,moves:$m){job{id} userErrors{message}}}', {"id": cv["product"], "m": moves})["productReorderMedia"]
        assert not r["userErrors"], r
        time.sleep(3)
        v = [{"id": vid, "mediaId": cv["variant_image_after_media"]} for vid in cv["variants"]]
        r = A.gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$p,variants:$v){userErrors{message}}}', {"p": cv["product"], "v": v})["productVariantsBulkUpdate"]
        assert not r["userErrors"], r
        m2, vs = media(cv["product"])
        print(h, "covers readback ok:", m2 == cv["media_after"], "| sizes on new cover:", len({x["image"]["altText"] for x in vs}) == 1)
    print("Next: live check of the collection and the 3 product pages (cache-busted), then record the receipt.")
