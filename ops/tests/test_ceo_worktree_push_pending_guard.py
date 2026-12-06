#!/usr/bin/env python3
"""push-pending may delete a parked branch only when its commit is on origin/main.

Regression for 2026-12-06: two concurrent push-pending runs shared one work copy and a
parked commit's branch was deleted without the commit reaching main.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ceo_worktree as cw  # noqa: E402

checks = 0
tip = subprocess.run(["git", "rev-parse", "origin/main"], cwd=cw.REPO, capture_output=True, text=True).stdout.strip()
assert cw.commit_on_main(tip), "the tip of origin/main is on main"; checks += 1
assert not cw.commit_on_main(""), "an empty sha is never on main"; checks += 1
assert not cw.commit_on_main("0" * 40), "an unknown commit is never on main"; checks += 1
source = Path(cw.__file__).read_text(encoding="utf-8")
assert 'f"pending-push-{os.getpid()}"' in source, "each run uses its own work copy"; checks += 1
assert "kept_not_on_main" in source, "branches that did not land are kept and reported"; checks += 1
print(f"PASS test_ceo_worktree_push_pending_guard ({checks} checks)")
