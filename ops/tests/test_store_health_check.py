#!/usr/bin/env python3
"""Fixture test for ops/scripts/store_health_check.py: one clean product, one FAIL per check, owner routing."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from ops.scripts.store_health_check import CHECKS, design_name, owner_of, render_markdown, run_checks  # noqa: E402


def product(pid, handle, **kw):
    base = {"id": pid, "handle": handle, "productType": "Matching Family Sweaters", "tags": [], "collections": [],
            "firstPhotoWidth": 936, "sizeValues": ["Child 2 Years", "Father M"],
            "variants": [{"title": "Child 2 Years", "availableForSale": True, "hasMedia": True}], "related": []}
    base.update(kw)
    return base


def main() -> None:
    clean = product("P1", "navy-cable-crew-daddy-and-me-sweaters", tags=["dlm-design-repeat"],
                    related=[{"id": "P2", "handle": "red-cable-crew-daddy-and-me-sweaters", "status": "ACTIVE"}])
    ok2 = product("P2", "red-cable-crew-daddy-and-me-sweaters")
    no_photo = product("P3", "green-daisy-daddy-and-me-shirts",
                       variants=[{"title": "Father M", "availableForSale": True, "hasMedia": False}])
    sold_out = product("P4", "pom-pom-star-family-matching-sweaters",
                       variants=[{"title": "Child 2 Years", "availableForSale": False, "hasMedia": True}])
    maker = product("P5", "ruffle-mommy-and-me-dresses", sizeValues=["110cm", "Mother S", "Child 5-6 years"])
    pajama = product("P6", "plaid-tree-family-matching-pajamas", productType="Matching Family Pajamas")
    related_bad = product("P7", "teal-palm-daddy-and-me-shirts", related=[
        {"id": "P7", "handle": "teal-palm-daddy-and-me-shirts", "status": "ACTIVE"},
        {"id": "P99", "handle": "old-draft-shirts", "status": "DRAFT"},
        {"id": "P4", "handle": "pom-pom-star-family-matching-sweaters", "status": "ACTIVE"},
        {"id": "P6", "handle": "plaid-tree-family-matching-pajamas", "status": "ACTIVE"}])
    twin_a = product("P8", "red-heart-mommy-and-me-sweaters")
    twin_b = product("P9", "red-heart-family-matching-sweaters")
    narrow = product("P10", "navy-raglan-siblings-matching-sweatshirts", firstPhotoWidth=416)
    data = {"products": [clean, ok2, no_photo, sold_out, maker, pajama, related_bad, twin_a, twin_b, narrow],
            "collections": [{"handle": "daddy-me", "manual": True, "active_order": ["P6", "P1", "P4"]},
                            {"handle": "family-pajamas", "manual": True, "active_order": ["P6"]},
                            {"handle": "auto", "manual": False, "active_order": ["P6"]}]}

    findings = run_checks(data)
    got = {(f["check"], f["handle"]) for f in findings}
    assert ("variant_without_photo", "green-daisy-daddy-and-me-shirts") in got
    sold = [f for f in findings if f["check"] == "fully_unavailable"]
    assert len(sold) == 1 and "daddy-me#3" in sold[0]["detail"], sold
    makers = [f["detail"] for f in findings if f["check"] == "maker_size_label"]
    assert len(makers) == 2 and any("110cm" in d for d in makers) and any("years" in d for d in makers), makers
    sleep = [f for f in findings if f["check"] == "sleepwear_in_first16"]
    assert len(sleep) == 1 and "position 1" in sleep[0]["detail"], sleep  # pajama and automatic collections ignored
    bad = sorted(f["detail"].split(": ", 1)[1] for f in findings if f["check"] == "bad_related_product")
    assert bad == ["fully unavailable", "kids' sleepwear", "not ACTIVE (DRAFT)", "points to itself"], bad
    twins = {f["handle"] for f in findings if f["check"] == "design_repeat_untagged"}
    assert twins == {"red-heart-mommy-and-me-sweaters", "red-heart-family-matching-sweaters"}, twins
    assert ("narrow_first_photo", "navy-raglan-siblings-matching-sweatshirts") in got
    assert not any(f["handle"] in {"navy-cable-crew-daddy-and-me-sweaters", "red-cable-crew-daddy-and-me-sweaters"}
                   for f in findings), "clean products must not FAIL"

    assert owner_of(no_photo) == "daddy-and-me" and owner_of(maker) == "mommy-and-me"
    assert owner_of(narrow) == "siblings" and owner_of(pajama) == "family-matching"
    assert owner_of(product("X", "daddy-me-matching-family-t-shirt-set")) == "daddy-and-me"
    assert design_name("red-cable-crew-daddy-and-me-sweaters") == "red-cable-crew"
    assert design_name("men-s-short-sleeve-cotton-button-up-shirt") == ""

    counts = {c: sum(1 for f in findings if f["check"] == c) for c in CHECKS}
    report = render_markdown(findings, counts, "2026-12-06T00:00Z", len(data["products"]))
    assert "## daddy-and-me" in report and "http" not in report
    assert run_checks({"products": [clean, ok2], "collections": []}) == []
    print("store health check fixtures: PASS")


if __name__ == "__main__":
    main()
