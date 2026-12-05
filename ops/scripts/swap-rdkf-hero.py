#!/usr/bin/env python3
"""Calidad 2026-12-05 failed the first photo of the DRAFT red-diamond-knit-family-matching-sweaters (family too
distant, ~59% of frame height). Upload the re-shot grouped hero (kids in front, head to shoes, ~90% of height),
remove the distant hero, put the new one first, link it to every variant and read back. DRAFT only.
Before-state (media ids/alts/order) is printed first for rollback; the old file stays in uploads/ as
image1-distant-calidad-fail.png."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

HANDLE = "red-diamond-knit-family-matching-sweaters"
OLD_ALT = "Family of four in matching red crewneck knit sweaters with a band of white diamonds across the chest."
NEW_ALT = ("Family of four in matching red crewneck knit sweaters with a band of white diamonds, "
           "the children standing in front of their parents, head to shoes.")

p = A.gql("query($h:String!){productByHandle(handle:$h){id status publishedAt}}", {"h": HANDLE})["productByHandle"]
if not p or p["status"] != "DRAFT" or p["publishedAt"]:
    raise SystemExit(f"{HANDLE}: not an unpublished DRAFT: {p}")
pid = p["id"]
before = A.media_nodes(pid)
print("before:", json.dumps([[n["id"], n["alt"][:50]] for n in before], ensure_ascii=False))
if NEW_ALT not in [n["alt"] for n in before]:
    A.upload(pid, ROOT / "uploads" / HANDLE / "ai" / "image1.png", NEW_ALT)
for _ in range(30):
    nodes = A.media_nodes(pid)
    if all(n["status"] == "READY" for n in nodes):
        break
    time.sleep(4)
old = [n["id"] for n in nodes if n["alt"] == OLD_ALT]
if old:
    r = A.gql("mutation($p:ID!,$m:[ID!]!){productDeleteMedia(productId:$p,mediaIds:$m){deletedMediaIds mediaUserErrors{message}}}",
              {"p": pid, "m": old})["productDeleteMedia"]
    if r["mediaUserErrors"]:
        raise RuntimeError(r["mediaUserErrors"])
new = [n["id"] for n in A.media_nodes(pid) if n["alt"] == NEW_ALT][-1]
r = A.gql("mutation($p:ID!,$m:[MoveInput!]!){productReorderMedia(id:$p,moves:$m){userErrors{message}}}",
          {"p": pid, "m": [{"id": new, "newPosition": "0"}]})["productReorderMedia"]
if r["userErrors"]:
    raise RuntimeError(r["userErrors"])
time.sleep(5)
bare = A.link_hero_to_variants(pid, NEW_ALT)
q = "query($id:ID!){product(id:$id){media(first:20){nodes{id alt}} variants(first:100){nodes{media(first:1){nodes{id}}}}}}"
after = A.gql(q, {"id": pid})["product"]
on_hero = sum(1 for v in after["variants"]["nodes"] if v["media"]["nodes"] and v["media"]["nodes"][0]["id"] == new)
print("after:", json.dumps([[n["id"], n["alt"][:50]] for n in after["media"]["nodes"]], ensure_ascii=False))
print(HANDLE, "hero first:", after["media"]["nodes"][0]["id"] == new, "media:", len(after["media"]["nodes"]),
      "variants on new hero:", on_hero, "/", len(after["variants"]["nodes"]), "without photo:", bare)
