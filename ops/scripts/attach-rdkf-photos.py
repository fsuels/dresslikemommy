#!/usr/bin/env python3
"""Attach the 4 reviewed Codex photos (IMAGE 1, 3, 5, 6) to the DRAFT red-diamond-knit-family-matching-sweaters
and link the hero (image 1: whole family head to shoes) to every variant. Reuses upload/link helpers
from the photoshoot tools' attach_images.py. Idempotent on alt text; DRAFT only."""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")  # uploads/ lives in the main checkout (git-ignored)
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

HANDLE = "red-diamond-knit-family-matching-sweaters"
PLAN = [
    ("image1.png", "Family of four in matching red crewneck knit sweaters with a band of white diamonds, "
                   "the children standing in front of their parents, head to shoes."),  # re-shot 2026-12-05, see swap-rdkf-hero.py
    ("image3.png", "Family walking together by the sea in matching Red Diamond Knit sweaters."),
    ("image5.png", "Red Diamond Knit matching knit sweaters in an adult and a child size, laid out without models."),
    ("image6.png", "Family relaxing together at home in matching Red Diamond Knit sweaters."),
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
order = [n["alt"] for n in A.media_nodes(pid)]
bare = A.link_hero_to_variants(pid, PLAN[0][1])
print(HANDLE, "media:", len(order), "order ok:", order == [a for _, a in PLAN], "variants without photo:", bare)
