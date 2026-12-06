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
    # Calidad's real cases (2026-12-06): T codes on tropical family sets, cm and a maker note on the French halter dress.
    maker = product("P5", "ruffle-mommy-and-me-dresses",
                    sizeValues=["90cm", "160cm", "Boy 2T", "Girl 1-2T", "S (Adult Normal/Extended Version)", "120",
                                "Mother S", "S (US 4)", "Mother S – Regular Length", "Father 2XL", "Child 5-6 years",
                                "Adult M"])
    tail = product("P11", "old-plaid-daddy-and-me-shirts",
                   variants=[{"title": "Father M", "availableForSale": False, "hasMedia": True}])
    pajama = product("P6", "plaid-tree-family-matching-pajamas", productType="Matching Family Pajamas")
    related_bad = product("P7", "teal-palm-daddy-and-me-shirts", related=[
        {"id": "P7", "handle": "teal-palm-daddy-and-me-shirts", "status": "ACTIVE"},
        {"id": "P99", "handle": "old-draft-shirts", "status": "DRAFT"},
        {"id": "P4", "handle": "pom-pom-star-family-matching-sweaters", "status": "ACTIVE"},
        {"id": "P6", "handle": "plaid-tree-family-matching-pajamas", "status": "ACTIVE"}])
    twin_a = product("P8", "red-heart-mommy-and-me-sweaters")
    twin_b = product("P9", "red-heart-family-matching-sweaters")
    narrow = product("P10", "navy-raglan-siblings-matching-sweatshirts", firstPhotoWidth=416)
    data = {"products": [clean, ok2, no_photo, sold_out, maker, pajama, related_bad, twin_a, twin_b, narrow, tail],
            "collections": [{"handle": "daddy-me", "manual": True, "active_order": ["P6", "P1", "P4", "P2", "P11"]},
                            {"handle": "family-pajamas", "manual": True, "active_order": ["P6"]},
                            {"handle": "auto", "manual": False, "active_order": ["P6"]}]}

    findings = run_checks(data)
    got = {(f["check"], f["handle"]) for f in findings}
    assert ("variant_without_photo", "green-daisy-daddy-and-me-shirts") in got
    sold = {f["handle"]: f["level"] for f in findings if f["check"] == "fully_unavailable"}
    # P4 sits above an available product -> FAIL; P11 is last in its only manual collection -> NOTE.
    assert sold == {"pom-pom-star-family-matching-sweaters": "FAIL", "old-plaid-daddy-and-me-shirts": "NOTE"}, sold
    makers = {f["detail"].split('" (')[0].strip('"'): f["level"] for f in findings if f["check"] == "maker_size_label"}
    assert makers == {"90cm": "FAIL", "160cm": "FAIL", "Boy 2T": "FAIL", "Girl 1-2T": "FAIL",
                      "S (Adult Normal/Extended Version)": "FAIL", "120": "FAIL",
                      "Child 5-6 years": "NOTE", "Adult M": "NOTE"}, makers
    sleep = [f for f in findings if f["check"] == "sleepwear_in_first16"]
    assert len(sleep) == 1 and "position 1" in sleep[0]["detail"], sleep  # pajama and automatic collections ignored
    bad = sorted(f["detail"].split(": ", 1)[1] for f in findings if f["check"] == "bad_related_product")
    assert bad == ["fully unavailable", "kids' sleepwear", "not ACTIVE (DRAFT)", "points to itself"], bad
    twins = {f["handle"] for f in findings if f["check"] == "design_repeat_untagged"}
    assert twins == {"red-heart-mommy-and-me-sweaters", "red-heart-family-matching-sweaters"}, twins
    # Check 8 and paused sizes (Family Matching beach set, CEO 2026-12-06).
    beach = product("P30", "beach-family-matching-sets", sizeValues=["Boy 10 Years", "Boy 12T"], variants=[
        {"title": "Boy 10 Years", "availableForSale": True, "hasMedia": True, "options": ["Boy 10 Years"],
         "tracked": True, "quantity": 100, "policy": "DENY"},
        {"title": "Boy 12T", "availableForSale": False, "hasMedia": True, "options": ["Boy 12T"],
         "tracked": True, "quantity": 0, "policy": "DENY"}])
    oversell = product("P31", "player-daddy-and-me-t-shirts", variants=[
        {"title": "Father M / White", "availableForSale": True, "hasMedia": True, "options": ["Father M", "White"],
         "tracked": True, "quantity": 0, "policy": "CONTINUE"},
        {"title": "Father M / Black", "availableForSale": True, "hasMedia": True, "options": ["Father M", "Black"],
         "tracked": True, "quantity": 100, "policy": "DENY"}])
    deep = product("P32", "old-star-family-matching-sweaters",
                   variants=[{"title": "Child 2 Years", "availableForSale": False, "hasMedia": True}])
    long_col = {"handle": "sweaters", "manual": True,
                "active_order": [f"F{i}" for i in range(30)] + ["P32", "P2"]}
    fillers = [product(f"F{i}", f"filler-{i}-daddy-and-me-sweaters", tags=["dlm-design-repeat"]) for i in range(30)]
    extra = run_checks({"products": [beach, oversell, deep, ok2] + fillers, "collections": [long_col]})
    lv = {(f["check"], f["handle"]): f["level"] for f in extra}
    assert lv == {("maker_size_label", "beach-family-matching-sets"): "NOTE",
                  ("paused_size_for_sale", "player-daddy-and-me-t-shirts"): "FAIL",
                  ("fully_unavailable", "old-star-family-matching-sweaters"): "NOTE"}, lv
    allowed = [product("P20", "tropical-floral-mommy-and-me-swimsuits"),
               product("P21", "tropical-floral-family-matching-shirt-and-dress-outfit-set")]
    assert run_checks({"products": allowed, "collections": []}) == [], "allowlisted pair must not FAIL"
    assert ("narrow_first_photo", "navy-raglan-siblings-matching-sweatshirts") in got
    assert not any(f["handle"] in {"navy-cable-crew-daddy-and-me-sweaters", "red-cable-crew-daddy-and-me-sweaters"}
                   for f in findings), "clean products must not FAIL"

    assert owner_of(no_photo) == "daddy-and-me" and owner_of(maker) == "mommy-and-me"
    assert owner_of(narrow) == "siblings" and owner_of(pajama) == "family-matching"
    assert owner_of(product("X", "daddy-me-matching-family-t-shirt-set")) == "daddy-and-me"
    assert design_name("red-cable-crew-daddy-and-me-sweaters") == "red-cable-crew"
    assert design_name("men-s-short-sleeve-cotton-button-up-shirt") == ""

    counts = {c: sum(1 for f in findings if f["check"] == c and f["level"] == "FAIL") for c in CHECKS}
    report = render_markdown(findings, counts, "2026-12-06T00:00Z", len(data["products"]))
    assert "## daddy-and-me FAIL" in report and "## daddy-and-me NOTE" in report and "http" not in report
    notes_only = [f for f in run_checks({"products": [tail], "collections": [
        {"handle": "daddy-me", "manual": True, "active_order": ["P11"]}]})]
    assert notes_only and all(f["level"] == "NOTE" for f in notes_only), notes_only
    assert run_checks({"products": [clean, ok2], "collections": []}) == []
    # Automatic collections (Calidad 2026-12-06: sold-out nordic-heart was card 3 of a BEST_SELLING collection).
    auto_sold = product("P40", "nordic-heart-reindeer-family-matching-sweaters",
                        variants=[{"title": "Child 2 Years", "availableForSale": False, "hasMedia": True}])
    auto_late = product("P41", "pom-pom-star-family-matching-sweaters",
                        variants=[{"title": "Child 2 Years", "availableForSale": False, "hasMedia": True}])
    auto_fill = [product(f"A{i}", f"auto-{i}-daddy-and-me-sweaters", tags=["dlm-design-repeat"]) for i in range(14)]
    auto_col = {"handle": "matching-family-christmas-outfits", "manual": False,
                "active_order": ["A0", "A1", "P40"] + [f"A{i}" for i in range(2, 12)] + ["P41", "A12"]}
    auto = {(f["handle"], f["level"]): f["detail"] for f in run_checks(
        {"products": [auto_sold, auto_late] + auto_fill, "collections": [auto_col]}) if f["check"] == "fully_unavailable"}
    assert set(auto) == {("nordic-heart-reindeer-family-matching-sweaters", "FAIL"),
                         ("pom-pom-star-family-matching-sweaters", "NOTE")}, auto
    assert "matching-family-christmas-outfits#3 (automatic)" in auto[("nordic-heart-reindeer-family-matching-sweaters", "FAIL")]
    sleepy = product("P42", "plaid-tree-family-matching-pajamas", productType="Matching Family Pajamas")
    assert not [f for f in run_checks({"products": [sleepy], "collections": [
        {"handle": "auto", "manual": False, "active_order": ["P42"]}]}) if f["check"] == "sleepwear_in_first16"]
    print("store health check fixtures: PASS")


if __name__ == "__main__":
    main()
