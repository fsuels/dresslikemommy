#!/usr/bin/env python3
"""Attach the 4 reviewed photos to the DRAFT double-heart-couples-sweatshirts: 2 Codex couple images
(image1 Red Raglan hero, image3 White) plus 2 adult-only product shots cropped from the family listing's
colour shots (image5 White, image6 Red Raglan). Each colour's variants link to that colour's couple photo.
Reuses upload helpers from the photoshoot tools' attach_images.py. Idempotent on alt text; DRAFT only."""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

HANDLE = "double-heart-couples-sweatshirts"
PLAN = [
    ("image1.png", "A woman and a man in matching cream sweatshirts with red raglan sleeves and a small red double heart."),
    ("image3.png", "A couple in matching white Double Heart sweatshirts with a small red double heart on the chest."),
    ("image5.png", "White Double Heart sweatshirt with a small red double heart, laid out without models."),
    ("image6.png", "Red Raglan Double Heart sweatshirt, cream body with red sleeves, laid out without models."),
]
COLOR_PHOTO = {"Red Raglan": PLAN[0][1], "White": PLAN[1][1]}

p = A.gql("query($h:String!){productByHandle(handle:$h){id status publishedAt}}", {"h": HANDLE})["productByHandle"]
if not p or p["status"] != "DRAFT" or p["publishedAt"]:
    raise SystemExit(f"{HANDLE}: not an unpublished DRAFT: {p}")
pid = p["id"]
have = [n["alt"] for n in A.media_nodes(pid)]
for fname, alt in PLAN:
    if alt not in have:
        A.upload(pid, ROOT / "uploads" / HANDLE / "ai" / fname, alt)
for _ in range(40):
    nodes = A.media_nodes(pid)
    if len(nodes) == len(PLAN) and all(n["status"] == "READY" for n in nodes):
        break
    time.sleep(4)

q = """query($id:ID!){product(id:$id){media(first:50){nodes{id alt}}
  variants(first:100){nodes{id selectedOptions{name value} media(first:1){nodes{id}}}}}}"""
prod = A.gql(q, {"id": pid})["product"]
by_alt = {n["alt"]: n["id"] for n in prod["media"]["nodes"]}
vm = []
for v in prod["variants"]["nodes"]:
    if v["media"]["nodes"]:
        continue
    color = next(o["value"] for o in v["selectedOptions"] if o["name"].lower() in ("color", "colour"))
    vm.append({"variantId": v["id"], "mediaIds": [by_alt[COLOR_PHOTO[color]]]})
if vm:
    res = A.gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){
        userErrors{field message}}}""", {"p": pid, "vm": vm})
    if res["productVariantAppendMedia"]["userErrors"]:
        raise RuntimeError(res["productVariantAppendMedia"]["userErrors"])

prod = A.gql(q, {"id": pid})["product"]
alt_of = {n["id"]: n["alt"] for n in prod["media"]["nodes"]}
wrong = []
for v in prod["variants"]["nodes"]:
    color = next(o["value"] for o in v["selectedOptions"] if o["name"].lower() in ("color", "colour"))
    got = alt_of.get(v["media"]["nodes"][0]["id"]) if v["media"]["nodes"] else None
    if got != COLOR_PHOTO[color]:
        wrong.append(v["id"])
order = [n["alt"] for n in prod["media"]["nodes"]]
print(HANDLE, "media:", len(order), "order ok:", order == [a for _, a in PLAN],
      "variants:", len(prod["variants"]["nodes"]), "wrong or missing colour photo:", len(wrong))
