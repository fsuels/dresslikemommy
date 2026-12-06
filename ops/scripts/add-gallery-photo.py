#!/usr/bin/env python3
"""Add (or move) one gallery photo on a LIVE product without touching the first photo (Experto Daddy & Me, 2026-12-06).

Usage: add-gallery-photo.py HANDLE IMAGE_PATH|media:<MediaImage gid> "ALT TEXT" POSITION RECEIPT_DIR [--export-1200]

POSITION is 1-based in the gallery and must be >= 2 (photo 1, the hero, never moves). IMAGE_PATH is uploaded once
(idempotent on ALT TEXT) and moved to POSITION; media:<gid> only moves a photo already on the product. Variant photo
links are not touched. --export-1200 is for NEW generated photos only (TEAM.md "Photo width": max 1.5x, Lanczos,
light sharpen); never use it on crops of existing photos. Saves <handle>-gallery-before.json once and writes
<handle>-gallery-after.json. Rollback: productReorderMedia to the before order; delete nothing.
Only for photos Calidad has passed.
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

_raw_gql = A.gql


def _gql_retry(*args, **kwargs):
    for attempt in range(8):
        try:
            return _raw_gql(*args, **kwargs)
        except RuntimeError as exc:
            if "THROTTLED" not in str(exc) or attempt == 7:
                raise
            time.sleep(5 * (attempt + 1))


A.gql = _gql_retry

handle, image_arg, alt, position, receipts = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), Path(sys.argv[5])
if position < 2:
    raise SystemExit("POSITION must be >= 2: the first photo never moves here")
Q = """query($h:String!){productByHandle(handle:$h){id featuredMedia{id}
  media(first:50){nodes{id alt status}} variants(first:100){nodes{id media(first:1){nodes{id}}}}}}"""
p = A.gql(Q, {"h": handle})["productByHandle"]
if not p:
    raise SystemExit(f"{handle}: not found")
receipts.mkdir(parents=True, exist_ok=True)
before_path = receipts / f"{handle}-gallery-before.json"
if not before_path.exists():
    before_path.write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
pid, hero = p["id"], p["media"]["nodes"][0]["id"]
if image_arg.startswith("media:"):
    target = image_arg[len("media:"):]
    if target not in [n["id"] for n in p["media"]["nodes"]]:
        raise SystemExit(f"{target} is not a photo of {handle}")
else:
    image = Path(image_arg)
    if alt not in [n["alt"] for n in p["media"]["nodes"]]:
        if "--export-1200" in sys.argv:
            from PIL import Image, ImageFilter
            im = Image.open(image)
            if im.width < 1200 and 1200 / im.width <= 1.5:
                big = Path(tempfile.gettempdir()) / f"{handle}-gallery-1200.png"
                im.convert("RGB").resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS).filter(
                    ImageFilter.UnsharpMask(radius=1, percent=40, threshold=2)).save(big, optimize=True)
                image = big
        A.upload(pid, image, alt)
    for _ in range(40):
        nodes = A.media_nodes(pid)
        if all(n["status"] == "READY" for n in nodes) and alt in [n["alt"] for n in nodes]:
            break
        time.sleep(4)
    target = [n["id"] for n in A.media_nodes(pid) if n["alt"] == alt][-1]
r = A.gql("mutation($id:ID!,$m:[MoveInput!]!){productReorderMedia(id:$id,moves:$m){mediaUserErrors{field message}}}",
          {"id": pid, "m": [{"id": target, "newPosition": str(position - 1)}]})
if r["productReorderMedia"]["mediaUserErrors"]:
    raise RuntimeError(r["productReorderMedia"]["mediaUserErrors"])
time.sleep(3)
after = A.gql(Q, {"h": handle})["productByHandle"]
(receipts / f"{handle}-gallery-after.json").write_text(json.dumps(after, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
ids = [n["id"] for n in after["media"]["nodes"]]
print(json.dumps({"handle": handle, "hero_unchanged": ids[0] == hero, "placed_at": ids.index(target) + 1,
                  "media_order": [n["alt"][:45] for n in after["media"]["nodes"]],
                  "variants_without_photo": sum(1 for v in after["variants"]["nodes"] if not v["media"]["nodes"])},
                 ensure_ascii=False))
