#!/usr/bin/env python3
"""Save a 1688 offer read (made in the app browser pane) for the gown builder, in the PRIVATE folder only.

Offer ids, links and photos never go into the repo: they live in ~/.config/dresslikemommy/sourcing-private/gown-offers/<offer id>/
  skus.json                {"props": ..., "prices": {"colour>size": cny}, "stock": {"colour>size": n}}
  main/NN.jpg              the maker's main photos
  sku/cN.jpg               one photo per colour, in the order of --colors

Usage: gown_save_offer.py READ.json
READ.json (from javascript_tool on the offer page, model.tradeModel.skuMap and model.offerDetail):
  {"offer_id": "...", "skuMap": [["colour>size", price, stock], ...], "colors": {"colour": "https://...jpg"}, "main": ["https://...jpg", ...]}
The colour order of sku/cN.jpg is printed; copy it into the recipe's colours (ref: sku/cN.jpg).
"""
import json
import sys
import urllib.request
from pathlib import Path

PRIV = Path.home() / ".config/dresslikemommy/sourcing-private/gown-offers"


def fetch(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://detail.1688.com/"})
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(urllib.request.urlopen(req, timeout=60).read())


def main(path: str) -> None:
    rd = json.loads(Path(path).read_text(encoding="utf-8"))
    d = PRIV / str(rd["offer_id"])
    prices = {k: float(p) for k, p, _ in rd["skuMap"]}
    stock = {k: int(s) for k, _, s in rd["skuMap"]}
    colors = list(rd["colors"])
    sizes = list(dict.fromkeys(k.split(">")[1] for k in prices))
    (d).mkdir(parents=True, exist_ok=True)
    (d / "skus.json").write_text(json.dumps({"props": [("color", colors), ("size", sizes)], "prices": prices, "stock": stock}, ensure_ascii=False), encoding="utf-8")
    for i, u in enumerate(rd["main"]):
        fetch(u, d / "main" / f"{i:02d}.jpg")
    for i, c in enumerate(colors):
        fetch(rd["colors"][c], d / "sku" / f"c{i}.jpg")
        print(f"sku/c{i}.jpg = {c}")
    print("saved", d, len(prices), "SKUs")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
