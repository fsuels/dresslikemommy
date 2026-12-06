#!/usr/bin/env python3
"""Attach the 4 reviewed Codex photos (IMAGE 1, 3, 5, 6) and one photo per colour to the DRAFT
nordic-yoke-couples-sweaters, then link each colour's variants to its own colour photo (Cream -> cream front,
Gray -> gray front). The colour photos are the family listing's colour fronts cropped to the adult sweater only.
Reuses upload helpers from the photoshoot tools' attach_images.py. Idempotent on alt text; DRAFT only."""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

HANDLE = "nordic-yoke-couples-sweaters"
PLAN = [
    ("image1.png", "A woman in a cream and a man in a gray Nordic yoke knit sweater, standing side by side."),
    ("image3.png", "A couple on a winter walk in matching Nordic Yoke knit sweaters, cream and gray."),
    ("image5.png", "Nordic Yoke knit sweaters in cream and gray, a women's and a men's size, laid out without models."),
    ("image6.png", "A couple relaxing by the fire in matching Nordic Yoke knit sweaters."),
    ("color_couple_CRM.png", "Nordic Yoke couples sweater in cream, front view"),
    ("color_couple_GRY.png", "Nordic Yoke couples sweater in gray, front view"),
]
COLOR_ALT = {"Cream": PLAN[4][1], "Gray": PLAN[5][1]}

p = A.gql("query($h:String!){productByHandle(handle:$h){id status publishedAt}}", {"h": HANDLE})["productByHandle"]
if not p or p["status"] != "DRAFT" or p["publishedAt"]:
    raise SystemExit(f"{HANDLE}: not an unpublished DRAFT: {p}")
pid = p["id"]
have = [n["alt"] for n in A.media_nodes(pid)]
for fname, alt in PLAN:
    if alt not in have:
        A.upload(pid, ROOT / "uploads" / HANDLE / "ai" / fname, alt)
for _ in range(30):
    nodes = A.media_nodes(pid)
    if nodes and all(n["status"] == "READY" for n in nodes):
        break
    time.sleep(4)
q = "query($id:ID!){product(id:$id){media(first:50){nodes{id alt}} variants(first:100){nodes{id selectedOptions{name value} media(first:1){nodes{id}}}}}}"
prod = A.gql(q, {"id": pid})["product"]
mid = {n["alt"]: n["id"] for n in prod["media"]["nodes"]}
vm = []
for v in prod["variants"]["nodes"]:
    color = next(o["value"] for o in v["selectedOptions"] if o["name"] == "Color")
    if not v["media"]["nodes"]:
        vm.append({"variantId": v["id"], "mediaIds": [mid[COLOR_ALT[color]]]})
if vm:
    res = A.gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){
        userErrors{field message}}}""", {"p": pid, "vm": vm})
    if res["productVariantAppendMedia"]["userErrors"]:
        raise RuntimeError(res["productVariantAppendMedia"]["userErrors"])
prod = A.gql(q, {"id": pid})["product"]
wrong = [v["id"] for v in prod["variants"]["nodes"]
         if not v["media"]["nodes"] or v["media"]["nodes"][0]["id"] != mid[COLOR_ALT[next(o["value"] for o in v["selectedOptions"] if o["name"] == "Color")]]]
order = [n["alt"] for n in prod["media"]["nodes"]]
print(HANDLE, "media:", len(order), "order ok:", order == [a for _, a in PLAN], "variants with wrong/no colour photo:", len(wrong))
