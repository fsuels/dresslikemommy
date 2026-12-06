#!/usr/bin/env python3
"""Put a Calidad-approved new first photo on a LIVE product (Experto Daddy & Me, 2026-12-06).

Usage: replace-live-hero.py HANDLE IMAGE_PATH|media:<MediaImage gid> "ALT TEXT" RECEIPT_DIR [--dry-run]
       [--link-all | --link-match TEXT]

media:<gid> promotes a photo already on the product (no upload; ALT TEXT is ignored). By default only variants
linked to the old hero move to the new one; --link-all moves every variant, --link-match TEXT only variants whose
title contains TEXT (e.g. Orange), whatever photo they pointed to (Calidad 2026-12-06: picking a size must not
swap the hero for the flat lay).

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

_raw_gql = A.gql


def _gql_retry(*args, **kwargs):
    # Other sessions share the store's rate limit; a THROTTLED reply must not stop a half-applied hero.
    for attempt in range(8):
        try:
            return _raw_gql(*args, **kwargs)
        except RuntimeError as exc:
            if "THROTTLED" not in str(exc) or attempt == 7:
                raise
            time.sleep(5 * (attempt + 1))


A.gql = _gql_retry

handle, image_arg, alt, receipts = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4])
EXISTING = image_arg[len("media:"):] if image_arg.startswith("media:") else None
image = Path(image_arg)
DRY = "--dry-run" in sys.argv
LINK_ALL = "--link-all" in sys.argv
EXPORT_1200 = "--export-1200" in sys.argv
LINK_MATCH = sys.argv[sys.argv.index("--link-match") + 1] if "--link-match" in sys.argv else None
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
if EXISTING:
    nodes = A.media_nodes(pid)
    if EXISTING not in [n["id"] for n in nodes]:
        raise SystemExit(f"{EXISTING} is not a photo of {handle}")
    new = EXISTING
else:
    if alt not in [n["alt"] for n in p["media"]["nodes"]]:
        # CEO final rule 2026-12-06 (ops/category-team/TEAM.md "Photo width"): --export-1200 exports a NEW generated
        # photo at 1200 px wide (max 1.5x, Lanczos, light sharpen) for Google large previews. Existing media is never
        # resized; without the flag, or above 1.5x, the native file is uploaded as is.
        if EXPORT_1200:
            from PIL import Image, ImageFilter
            import tempfile
            im = Image.open(image)
            if im.width < 1200 and 1200 / im.width <= 1.5:
                big = Path(tempfile.gettempdir()) / f"{handle}-upload-1200.png"  # not in receipts: never commit images
                im.convert("RGB").resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS).filter(
                    ImageFilter.UnsharpMask(radius=1, percent=40, threshold=2)).save(big, optimize=True)
                image = big
            elif im.width < 1200:
                print(f"export-1200 skipped: {im.width}px needs more than 1.5x; uploading native", file=sys.stderr)
        A.upload(pid, image, alt)
    for _ in range(40):
        nodes = A.media_nodes(pid)
        if all(n["status"] == "READY" for n in nodes) and alt in [n["alt"] for n in nodes]:
            break
        time.sleep(4)
    nodes = A.media_nodes(pid)
    new = [n["id"] for n in nodes if n["alt"] == alt][-1]
rest = [n["id"] for n in nodes if n["id"] not in (new, old_hero)]
order = [new, *rest, old_hero] if new != old_hero else [new, *rest]
moves = [{"id": mid, "newPosition": str(i)} for i, mid in enumerate(order)]
r = A.gql("mutation($id:ID!,$m:[MoveInput!]!){productReorderMedia(id:$id,moves:$m){mediaUserErrors{field message}}}", {"id": pid, "m": moves})
if r["productReorderMedia"]["mediaUserErrors"]:
    raise RuntimeError(r["productReorderMedia"]["mediaUserErrors"])
current = A.gql(Q, {"h": handle})["productByHandle"]["variants"]["nodes"]
if LINK_ALL or LINK_MATCH:
    pick = [v for v in current if LINK_ALL or LINK_MATCH.lower() in v["title"].lower()]
else:
    pick = [v for v in current if v["media"]["nodes"] and v["media"]["nodes"][0]["id"] == old_hero]
pick = [v for v in pick if not (v["media"]["nodes"] and v["media"]["nodes"][0]["id"] == new)]
on_old = [v["id"] for v in pick]
detach = [{"variantId": v["id"], "mediaIds": [v["media"]["nodes"][0]["id"]]} for v in pick if v["media"]["nodes"]]
if on_old:
    if detach:
        r = A.gql("""mutation($p:ID!,$vm:[ProductVariantDetachMediaInput!]!){productVariantDetachMedia(productId:$p,variantMedia:$vm){userErrors{field message}}}""",
                  {"p": pid, "vm": detach})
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
