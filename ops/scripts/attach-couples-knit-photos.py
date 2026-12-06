#!/usr/bin/env python3
"""Attach the 4 reviewed Codex photos (IMAGE 1, 3, 5, 6) to a single-colour DRAFT couples knit built by
create-couples-knit-from-family.py, and link every variant to the hero (the hero shows the one colour, so it
is that colour's photo). Alt texts come from couples-config-<handle>.json. Idempotent on alt; DRAFT only.

Usage: attach-couples-knit-photos.py <handle>
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

HANDLE = sys.argv[1]
CFG = json.loads((ROOT / "ops/listings" / f"couples-config-{HANDLE}.json").read_text(encoding="utf-8"))
if len(CFG["colors"]) != 1:
    raise SystemExit("this script is for single-colour listings")
NAME, COLOR = CFG["print_name"], CFG["colors"][0][0].lower()
PLAN = [
    ("image1.png", CFG["media_alt"]),
    ("image3.png", f"A couple out together in matching {NAME} knit sweaters."),
    ("image5.png", f"{NAME} knit sweaters in {COLOR}, a women's and a men's size, laid out without models."),
    ("image6.png", f"A couple relaxing at home in matching {NAME} knit sweaters."),
]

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
q = "query($id:ID!){product(id:$id){media(first:50){nodes{id alt}} variants(first:100){nodes{id media(first:1){nodes{id}}}}}}"
prod = A.gql(q, {"id": pid})["product"]
hero = next(n["id"] for n in prod["media"]["nodes"] if n["alt"] == PLAN[0][1])
vm = [{"variantId": v["id"], "mediaIds": [hero]} for v in prod["variants"]["nodes"] if not v["media"]["nodes"]]
if vm:
    res = A.gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){
        userErrors{field message}}}""", {"p": pid, "vm": vm})
    if res["productVariantAppendMedia"]["userErrors"]:
        raise RuntimeError(res["productVariantAppendMedia"]["userErrors"])
prod = A.gql(q, {"id": pid})["product"]
wrong = [v["id"] for v in prod["variants"]["nodes"] if not v["media"]["nodes"] or v["media"]["nodes"][0]["id"] != hero]
order = [n["alt"] for n in prod["media"]["nodes"]]
print(HANDLE, "media:", len(order), "order ok:", order == [a for _, a in PLAN], "variants without the hero:", len(wrong))
