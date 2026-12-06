#!/usr/bin/env python3
"""Append ONE extra couple photo (woman + man wearing the real garment) to ACTIVE family listings that sit
in /collections/couples (Experto Couples, CEO night queue 2026-12-05, unit 2). Only after Calidad photo-truth PASS.

The photo goes LAST in the gallery: the family hero stays the first photo, no variant links change.
Idempotent on alt text. Usage:
  attach-couple-photos-family-listings.py PLAN.json [--execute]
PLAN.json: [{"handle": ..., "file": "/abs/path/couple.png", "alt": ...}, ...]
Without --execute it only prints what it would do. Rollback: delete the media with that alt (fileDelete /
productDeleteMedia), the before-state is the printed media list.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path("/Users/fsuels/Projects/dresslikemommy")
sys.path.insert(0, str(ROOT / "dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images"))
import attach_images as A  # noqa: E402

plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
execute = "--execute" in sys.argv
out = []
for row in plan:
    p = A.gql("query($h:String!){productByHandle(handle:$h){id status}}", {"h": row["handle"]})["productByHandle"]
    if not p or p["status"] != "ACTIVE":
        raise SystemExit(f"{row['handle']}: not ACTIVE: {p}")
    before = [n["alt"] for n in A.media_nodes(p["id"])]
    if row["alt"] in before:
        out.append({"handle": row["handle"], "action": "already attached", "media": len(before)})
        continue
    if not execute:
        out.append({"handle": row["handle"], "action": "would append", "before": before})
        continue
    A.upload(p["id"], Path(row["file"]), row["alt"])
    for _ in range(30):
        nodes = A.media_nodes(p["id"])
        if all(n["status"] == "READY" for n in nodes):
            break
        time.sleep(4)
    after = [n["alt"] for n in A.media_nodes(p["id"])]
    out.append({"handle": row["handle"], "action": "appended", "first_unchanged": after[0] == before[0],
                "last_is_couple": after[-1] == row["alt"], "media_before": len(before), "media_after": len(after)})
print(json.dumps(out, indent=1, ensure_ascii=False))
