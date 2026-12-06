#!/usr/bin/env python3
"""Role-aware "Child ..." size keys in the shared product-translation cache (Experto Daddy & Me, 2026-12-06).

The cache is keyed by English text only, so "Child 5-6 Years" could hold one listing's girl wording
(ro "Fată", de "Mädchen", es "Niña") and a seed for a father-son or neutral listing would copy it.

Rule: the plain key "Child <size>" always holds the store's NEUTRAL child label (ro Copil, de Kind,
es Infantil, it Bimbi ...). Girl and boy wording live only under role keys made by child_cache_key():
"Child 5-6 Years ⟦girl⟧" / "Child 5-6 Years ⟦boy⟧". All values come from the poller's own role tables
(translated_role_size_label), so the cache says exactly what the poller writes to Shopify.

TranslationBackend calls normalize_child_entries() on every load and save, so a seed that writes girl or
boy wording into a plain key is corrected on the poller's next run. Seed writers that know the listing's
role should write with seed_child_value(bucket, source, value, role).

CLI: child_role_cache.py [--dry-run] [CACHE_PATH]   (normalizes the live cache; refuses while the poller runs)
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CACHE = REPO_ROOT / "ops/content/shopify-product-translation-live-cache.json"
CHILD_SOURCE_RE = re.compile(r"^Child\s+\S")
ROLE_MARK_RE = re.compile(r" ⟦(girl|boy)⟧$")
ROLES = ("child", "girl", "boy")


def is_child_source(source) -> bool:
    return isinstance(source, str) and bool(CHILD_SOURCE_RE.match(source)) and not ROLE_MARK_RE.search(source)


def child_cache_key(source: str, role: str = "child") -> str:
    """Cache key for a size label on a listing whose child role is girl, boy or child (neutral)."""
    role = (role or "child").strip().lower()
    if role not in ROLES:
        raise ValueError(f"unknown child role {role!r}")
    if not is_child_source(source) or role == "child":
        return source
    return f"{source} ⟦{role}⟧"


def _labeler():
    for name in ("ops.scripts.poll_shopify_product_translations", "poll_shopify_product_translations", "__main__"):
        module = sys.modules.get(name)
        if module is not None and hasattr(module, "translated_role_size_label"):
            return module.translated_role_size_label
    for path in (str(REPO_ROOT), str(REPO_ROOT / "ops/scripts")):
        if path not in sys.path:
            sys.path.append(path)
    from ops.scripts.poll_shopify_product_translations import translated_role_size_label

    return translated_role_size_label


def role_label(source: str, locale: str, role: str = "child", labeler=None):
    """The store's label for this size and role in this locale, or None if it is not a Child size label."""
    if not is_child_source(source):
        return None
    labeler = labeler or _labeler()
    return labeler(source, locale, product_context={"ambiguous_child_role": role})


def normalize_child_entries(cache: dict, labeler=None) -> list[tuple[str, str, object, str]]:
    """Make every plain Child key neutral and add its girl/boy role keys. Returns (locale, key, old, new) changes."""
    changes = []
    if labeler is None:
        try:
            labeler = _labeler()
        except Exception as exc:  # a missing dependency must never stop a translation run
            print(f"[child-role-cache] skipped: {exc}", file=sys.stderr)
            return changes
    for locale, bucket in cache.items():
        if not isinstance(bucket, dict):
            continue
        for source in [key for key in bucket if is_child_source(key)]:
            for role in ROLES:
                value = role_label(source, locale, role, labeler)
                if not value:
                    continue
                key = child_cache_key(source, role)
                if bucket.get(key) != value:
                    changes.append((locale, key, bucket.get(key), value))
                    bucket[key] = value
    return changes


def seed_child_value(bucket: dict, source: str, value: str, role: str = "child") -> str:
    """Seed writer helper: a Child size value goes under its role key, never into the neutral plain key."""
    key = child_cache_key(source, role)
    bucket[key] = value
    return key


def _poller_running() -> str:
    ps = subprocess.run(["ps", "-Ao", "pid=,args="], capture_output=True, text=True).stdout.splitlines()
    return " ".join(
        line.split()[0]
        for line in ps
        if len(line.split()) > 2
        and "python" in line.split()[1].rsplit("/", 1)[-1].lower()
        and ("poll_shopify_product_translations" in line or "finalize_shopify_listing_localization" in line)
    )


def main(argv: list[str]) -> int:
    dry = "--dry-run" in argv
    paths = [a for a in argv if not a.startswith("--")]
    cache_path = Path(paths[0]) if paths else DEFAULT_CACHE
    busy = _poller_running()
    if busy and not dry:
        raise SystemExit(f"translation poller/closeout running ({busy}); not touching the cache")
    cache = json.loads(cache_path.read_text(encoding="utf-8"))
    changes = normalize_child_entries(cache, _labeler())
    fixed_plain = [c for c in changes if c[2] is not None and not ROLE_MARK_RE.search(c[1])]
    print(json.dumps({"changes": len(changes), "plain_keys_corrected": len(fixed_plain),
                      "examples": [f"{loc} {key}: {old} -> {new}" for loc, key, old, new in fixed_plain[:8]],
                      "dry_run": dry}, ensure_ascii=False, indent=1))
    if changes and not dry:
        fd, tmp = tempfile.mkstemp(dir=str(cache_path.parent), suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(cache, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, cache_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
