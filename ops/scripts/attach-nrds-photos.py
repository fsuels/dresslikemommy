#!/usr/bin/env python3
"""Attach the 4 reviewed Codex photos (IMAGE 1, 3, 5, 6) to the DRAFT navy-raglan-daddy-and-me-sweatshirts
and link the hero (image 1: father and son head to shoes) to every variant. Reuses upload/link helpers
from the photoshoot tools' attach_images.py. Idempotent on alt text; DRAFT only."""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

HANDLE = "navy-raglan-daddy-and-me-sweatshirts"
PLAN = [
    ("image1.png", "A father and son in matching cream sweatshirts with navy raglan sleeves and a red collar."),
    ("image3.png", "A father and son on a winter walk in matching Navy Raglan sweatshirts."),
    ("image5.png", "Navy Raglan matching sweatshirts in a men's and a child size, laid out without models."),
    ("image6.png", "A father and son relaxing together at home in matching Navy Raglan sweatshirts."),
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
