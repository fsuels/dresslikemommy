#!/usr/bin/env python3
"""Zero-token gate for the 1688 sourcing rotation (ops/category-team/TEAM.md).

  next                      print BUSY / WAIT / TURN <role> as one JSON line; never changes state
  sent --role R             record that role R was given its turn now
  result --role R --found N record the turn's result (N = offers that passed); N=0 is an empty turn
  pause --why TEXT          stop giving turns (login or slider); pause with no --why resumes
  growth                    print which of organic/merchant has not received its daily growth unit today
  growth-sent --role R      record that R (organic, merchant or vendors) had today's unit;
                            "vendors" = the daily update of ops/sourcing/VENDOR_TRACK_RECORD.md

Daily target (owner, 2026-12-04): 2 new listings per role per day. A role stops
for the day when it reaches 2, or after one empty turn (nothing new today).
After 3 empty days in a row it is tried only every third day, so the rotation
does not spend tokens re-searching a category with nothing new.
"""
import argparse, json, time
from pathlib import Path

STATE = Path(__file__).resolve().parents[1] / "category-team" / "state"
LOCK = STATE / "SOURCING_LOCK"
FILE = STATE / "sourcing_rotation.json"
# Owner, 2026-12-04: couples and siblings have almost no products, so they go first.
ORDER = ["couples", "siblings", "family-matching", "mommy-and-me", "daddy-and-me", "maternity"]
LOCK_MAX = 60 * 60       # a lock older than this is stale
TURN_MAX = 90 * 60       # a sent turn with no result after this is treated as lost
GAP = 60 * 60            # quiet time after any turn (30 min until 2026-12-05: two sliders that day)
DAILY = 4                # new listings per role per day (owner 2026-12-05: use every turn)
TURNS_PER_DAY = 6        # owner 2026-12-05: keep working, do not stop for the day
LONG_REST = 3 * 24 * 60 * 60  # after 3 empty days in a row


def load():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return {"roles": {r: {"sent": 0, "done": 0, "empty": 0, "found": 0} for r in ORDER}, "last": None, "paused": ""}


def save(d):
    FILE.write_text(json.dumps(d, indent=1) + "\n")


def nxt(d, now):
    if d.get("paused"):
        return {"state": "WAIT", "why": "paused: " + d["paused"]}
    if LOCK.exists() and now - LOCK.stat().st_mtime < LOCK_MAX:
        return {"state": "BUSY", "why": LOCK.read_text().strip()[:80]}
    for r, v in d["roles"].items():
        if v["sent"] > v["done"] and now - v["sent"] < TURN_MAX:
            return {"state": "BUSY", "why": f"{r} has a turn without result"}
    last_done = max(v["done"] for v in d["roles"].values())
    if now - last_done < GAP:
        return {"state": "WAIT", "why": "quiet gap after the last turn"}
    start = (ORDER.index(d["last"]) + 1) if d.get("last") in ORDER else 0
    for i in range(len(ORDER)):
        r = ORDER[(start + i) % len(ORDER)]
        v = d["roles"][r]
        today = time.strftime("%Y-%m-%d", time.localtime(now))
        turns = v.get("turns_today", 1 if v.get("empty_today") else 0)
        if v.get("day") == today and (v.get("today", 0) >= DAILY or turns >= TURNS_PER_DAY):
            continue
        if v["empty"] >= 6 and now - v["done"] < LONG_REST:
            continue
        return {"state": "TURN", "role": r}
    return {"state": "WAIT", "why": "every role reached its 2 listings or its turns for today"}


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("next")
    a = s.add_parser("sent"); a.add_argument("--role", required=True, choices=ORDER)
    a = s.add_parser("result"); a.add_argument("--role", required=True, choices=ORDER); a.add_argument("--found", type=int, required=True)
    a = s.add_parser("pause"); a.add_argument("--why", default="")
    s.add_parser("growth")
    a = s.add_parser("growth-sent"); a.add_argument("--role", required=True, choices=["organic", "merchant", "vendors"])
    args = p.parse_args()
    d, now = load(), int(time.time())
    if args.cmd == "next":
        print(json.dumps(nxt(d, now))); return
    today = time.strftime("%Y-%m-%d", time.localtime(now))
    g = d.setdefault("growth", {"organic": "", "merchant": ""})
    if args.cmd == "growth":
        due = time.localtime(now).tm_hour >= 9  # daily units start at 09:00 local, never right after midnight
        print(json.dumps({"send": [r for r in ("organic", "merchant", "vendors") if due and g.get(r) != today]})); return
    if args.cmd == "growth-sent":
        g[args.role] = today; save(d); print(json.dumps({"growth": g})); return
    if args.cmd == "pause":
        d["paused"] = args.why
    elif args.cmd == "sent":
        d["roles"][args.role]["sent"] = now; d["last"] = args.role
    else:
        v = d["roles"][args.role]; v["done"] = now; v["found"] += args.found
        today = time.strftime("%Y-%m-%d", time.localtime(now))
        if v.get("day") != today:
            v["day"], v["today"], v["empty_today"], v["turns_today"] = today, 0, False, 0
        v["turns_today"] = v.get("turns_today", 1 if v.get("empty_today") else 0) + 1
        v["today"] += args.found
        if args.found > 0:
            v["empty"] = 0
        else:
            v["empty_today"] = True; v["empty"] += 1
    save(d); print(json.dumps(nxt(d, now)))


if __name__ == "__main__":
    main()
