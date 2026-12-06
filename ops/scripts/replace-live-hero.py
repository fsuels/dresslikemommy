#!/usr/bin/env python3
"""Put a Calidad-approved new first photo on a LIVE product (Experto Daddy & Me, 2026-12-06).

Usage: replace-live-hero.py HANDLE IMAGE_PATH "ALT TEXT" RECEIPT_DIR [--dry-run]

Steps: save before-state (media order, variant links) to RECEIPT_DIR/<handle>-before.json; upload IMAGE_PATH
(idempotent on alt text); order media as [new hero, old media 2..n, old hero last]; move every variant's
photo link from the old hero to the new one (variants linked to another photo, e.g. a colour photo, are left
alone); read back featuredMedia and variants without a photo into RECEIPT_DIR/<handle>-after.json.
Rollback: productReorderMedia to the before order and relink variants to the old hero (ids in before.json).
Never deletes media. Only for photos Calidad has passed.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

handle, image, alt, receipts = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
DRY = "--dry-run" in sys.argv
Q = """query($h:String!){productByHandle(handle:$h){id status featuredMedia{id alt}
  media(first:50){nodes{id alt status}} variants(first:100){nodes{id title media(first:5){nodes{id}}}}}}"""
p = A.gql(Q, {"h": handle})["productByHandle"]
if not p:
    raise SystemExit(f"{handle}: not found")
receipts.mkdir(parents=True, exist_ok=True)
before_path = receipts / f"{handle}-before.json"
if not before_path.exists():
    before_path.write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
before = json.loads(before_path.read_text(encoding="utf-8"))
old_hero = before["media"]["nodes"][0]["id"]
if DRY:
    print(json.dumps({"handle": handle, "status": p["status"], "old_hero": before["media"]["nodes"][0]["alt"],
                      "media": len(p["media"]["nodes"])}, ensure_ascii=False))
    raise SystemExit(0)
pid = p["id"]
if alt not in [n["alt"] for n in p["media"]["nodes"]]:
    A.upload(pid, image, alt)
for _ in range(40):
    nodes = A.media_nodes(pid)
    if all(n["status"] == "READY" for n in nodes) and alt in [n["alt"] for n in nodes]:
        break
    time.sleep(4)
nodes = A.media_nodes(pid)
new = [n["id"] for n in nodes if n["alt"] == alt][-1]
rest = [n["id"] for n in nodes if n["id"] not in (new, old_hero)]
order = [new, *rest, old_hero]
moves = [{"id": mid, "newPosition": str(i)} for i, mid in enumerate(order)]
r = A.gql("mutation($id:ID!,$m:[MoveInput!]!){productReorderMedia(id:$id,moves:$m){mediaUserErrors{field message}}}", {"id": pid, "m": moves})
if r["productReorderMedia"]["mediaUserErrors"]:
    raise RuntimeError(r["productReorderMedia"]["mediaUserErrors"])
on_old = [v["id"] for v in before["variants"]["nodes"] if v["media"]["nodes"] and v["media"]["nodes"][0]["id"] == old_hero]
if on_old:
    r = A.gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){productVariantDetachMedia(productId:$p,variantMedia:$vm){userErrors{field message}}}""",
              {"p": pid, "vm": [{"variantId": v, "mediaIds": [old_hero]} for v in on_old]})
    if r["productVariantDetachMedia"]["userErrors"]:
        raise RuntimeError(r["productVariantDetachMedia"]["userErrors"])
    r = A.gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){userErrors{field message}}}""",
              {"p": pid, "vm": [{"variantId": v, "mediaIds": [new]} for v in on_old]})
    if r["productVariantAppendMedia"]["userErrors"]:
        raise RuntimeError(r["productVariantAppendMedia"]["userErrors"])
time.sleep(3)
after = A.gql(Q, {"h": handle})["productByHandle"]
(receipts / f"{handle}-after.json").write_text(json.dumps(after, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"handle": handle, "featured_is_new": after["featuredMedia"]["id"] == new,
                  "media_order": [n["alt"][:50] for n in after["media"]["nodes"]],
                  "variants_relinked": len(on_old), "variants_on_new": sum(1 for v in after["variants"]["nodes"] if v["media"]["nodes"] and v["media"]["nodes"][0]["id"] == new),
                  "variants_without_photo": sum(1 for v in after["variants"]["nodes"] if not v["media"]["nodes"])}, ensure_ascii=False))
