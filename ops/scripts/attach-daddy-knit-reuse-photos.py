#!/usr/bin/env python3
"""Attach the 4 Codex photos (IMAGE 1, 3, 5, 6) to the DRAFT Daddy & Me knits built by create-daddy-knit-from-family.py.
Nordic Yoke also gets the family listing's cream and gray colour fronts and links each colour's variants to its own
colour photo; the one-colour half-zip links its hero (father and son head to shoes) to every variant.
Reuses upload helpers from the photoshoot tools' attach_images.py. Idempotent on alt text; DRAFT only."""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

PLANS = {
    "nordic-yoke-daddy-and-me-sweaters": [
        ("image1.png", "A father in a gray and his son in a cream Nordic yoke knit sweater, standing side by side."),
        ("image3.png", "A father and son on a snowy winter walk in matching Nordic Yoke knit sweaters."),
        ("image5.png", "Nordic Yoke knit sweaters in gray and cream, a men's and a child size, laid out without models."),
        ("image6.png", "A father and son reading a book at home in matching Nordic Yoke knit sweaters."),
        ("color_CRM.png", "Nordic Yoke Daddy and Me sweater in cream, front view"),
        ("color_GRY.png", "Nordic Yoke Daddy and Me sweater in gray, front view"),
    ],
    "nordic-half-zip-daddy-and-me-sweaters": [
        ("image1.png", "A father and son in matching dark red half-zip knit sweaters with a cream Nordic band."),
        ("image3.png", "A father and son on a snowy winter walk in matching Nordic Half-Zip knit sweaters."),
        ("image5.png", "Nordic Half-Zip dark red knit sweaters in a men's and a child size, laid out without models."),
        ("image6.png", "A father and son reading a book at home in matching Nordic Half-Zip knit sweaters."),
    ],
}
COLOR_ALT = {"Cream": PLANS["nordic-yoke-daddy-and-me-sweaters"][4][1], "Gray": PLANS["nordic-yoke-daddy-and-me-sweaters"][5][1]}

for handle, plan in PLANS.items():
    p = A.gql("query($h:String!){productByHandle(handle:$h){id status publishedAt}}", {"h": handle})["productByHandle"]
    if not p or p["status"] != "DRAFT" or p["publishedAt"]:
        raise SystemExit(f"{handle}: not an unpublished DRAFT: {p}")
    pid = p["id"]
    have = [n["alt"] for n in A.media_nodes(pid)]
    for fname, alt in plan:
        if alt not in have:
            A.upload(pid, ROOT / "uploads" / handle / "ai" / fname, alt)
    for _ in range(30):
        nodes = A.media_nodes(pid)
        if nodes and all(n["status"] == "READY" for n in nodes):
            break
        time.sleep(4)
    q = "query($id:ID!){product(id:$id){media(first:50){nodes{id alt}} variants(first:100){nodes{id selectedOptions{name value} media(first:1){nodes{id}}}}}}"
    prod = A.gql(q, {"id": pid})["product"]
    mid = {n["alt"]: n["id"] for n in prod["media"]["nodes"]}

    def want(v):
        color = next((o["value"] for o in v["selectedOptions"] if o["name"] == "Color"), None)
        return mid[COLOR_ALT[color]] if color else mid[plan[0][1]]

    vm = [{"variantId": v["id"], "mediaIds": [want(v)]} for v in prod["variants"]["nodes"] if not v["media"]["nodes"]]
    if vm:
        res = A.gql("""mutation($p:ID!,$vm:[ProductVariantAppendMediaInput!]!){productVariantAppendMedia(productId:$p,variantMedia:$vm){
            userErrors{field message}}}""", {"p": pid, "vm": vm})
        if res["productVariantAppendMedia"]["userErrors"]:
            raise RuntimeError(res["productVariantAppendMedia"]["userErrors"])
    prod = A.gql(q, {"id": pid})["product"]
    wrong = [v["id"] for v in prod["variants"]["nodes"] if not v["media"]["nodes"] or v["media"]["nodes"][0]["id"] != want(v)]
    order = [n["alt"] for n in prod["media"]["nodes"]]
    print(handle, "media:", len(order), "order ok:", order == [a for _, a in plan], "variants with wrong/no photo:", len(wrong))
