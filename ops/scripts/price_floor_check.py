#!/usr/bin/env python3
"""Read-only: lowest .99 price that meets the owner's targets (landed <= 50%, net >= 35%).

The quick price inside autosource.py assumes CNY 3 domestic freight and 7.11 CNY/USD,
so it can come out under the floor and force a reprice and a second quality review.
Run this with TODAY'S freight quote and FX before building or sending a draft to review.

Example:
  python3 ops/scripts/price_floor_check.py --freight-cny 68.66 --fx 6.6459 \
      --item child=59:44.99 --item adult=77:50.99
Each --item is label=unit_cost_cny[:planned_price]. Exit 1 if any planned price fails.
Writes nothing; does not replace the activation gate.
"""
from __future__ import annotations

import argparse
import sys

FEE_RATE, FEE_FIXED, REFUND_RATE = 0.029, 0.30, 0.037  # same assumptions as the activation packets


def landed_usd(cost: float, domestic: float, freight: float, services: float, fx: float) -> float:
    return round(sum(round(v / fx, 2) for v in (cost, domestic, freight, services)), 2)


def evaluate(price: float, landed: float) -> tuple[bool, float, float]:
    deductions = round(price * FEE_RATE + FEE_FIXED, 2) + round(price * REFUND_RATE, 2)
    net = (price - landed - deductions) / price
    return landed <= price * 0.5 and net >= 0.35, landed / price, net


def minimum_price(landed: float) -> float:
    whole = 0
    while not evaluate(whole + 0.99, landed)[0]:
        whole += 1
    return whole + 0.99


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--freight-cny", type=float, required=True, help="today's quote for this weight")
    parser.add_argument("--fx", type=float, required=True, help="CNY per USD implied by the same quote")
    parser.add_argument("--domestic-cny", type=float, default=7.8, help="default: measured average per order")
    parser.add_argument("--services-cny", type=float, default=13.5)
    parser.add_argument("--item", action="append", required=True, help="label=unit_cost_cny[:planned_price]")
    args = parser.parse_args()
    if args.fx <= 0 or min(args.freight_cny, args.domestic_cny, args.services_cny) < 0:
        parser.error("fx must be positive and costs non-negative")
    failed = False
    for item in args.item:
        try:
            label, values = item.split("=", 1)
            cost_text, _, price_text = values.partition(":")
            cost = float(cost_text)
            planned = float(price_text) if price_text else None
        except ValueError:
            parser.error("bad --item: " + item)
        if cost <= 0 or (planned is not None and planned <= 0):
            parser.error("cost and price must be positive: " + item)
        landed = landed_usd(cost, args.domestic_cny, args.freight_cny, args.services_cny, args.fx)
        line = f"{label}: landed ${landed:.2f}, minimum price ${minimum_price(landed):.2f}"
        if planned is not None:
            ok, share, net = evaluate(planned, landed)
            failed = failed or not ok
            line += f" | planned ${planned:.2f} landed {share:.2%} net {net:.2%} {'OK' if ok else 'FAIL'}"
        print(line)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
