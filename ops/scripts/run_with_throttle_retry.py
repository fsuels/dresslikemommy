#!/usr/bin/env python3
"""Run any ops/scripts tool with patient Shopify Admin throttle retries.

Several tools give up after a few short retries when the shared Admin API bucket
is drained by other sessions, e.g. "THROTTLED" from
poll_shopify_product_translations.ShopifyClient (used by the translation audits
and the size-chart repair/mapping audits) or "request failed after retries" from
image_seo.ShopifyClient. This launcher wraps both clients' graphql() with up to
14 extra attempts (pause 20 s, 30 s, ... ~2.5 min), then runs the target script
unchanged with its own arguments:

  python3 ops/scripts/run_with_throttle_retry.py ops/scripts/audit_shopify_product_translation_completeness.py --handles H --fail-on-issues
  python3 ops/scripts/run_with_throttle_retry.py ops/scripts/audit_localized_size_chart_variant_mapping.py --handles H --fail-on-unmatched

Only throttle errors are retried; every other error still stops the run, and
the target script's exit code is returned. For image alts use
translate_image_alts_patient.py (same idea, alt tool only).

Tools that start their phases as subprocesses (finalize_shopify_listing_localization.py,
including its source-binding step) need the shim as their Python instead:

  /usr/bin/python3 ops/scripts/finalize_shopify_listing_localization.py --handles H \
      --python ops/scripts/python_throttle_retry.sh --report-json R
"""

from __future__ import annotations

import runpy
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
for path in (REPO_ROOT, REPO_ROOT / "ops" / "scripts"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

EXTRA_ATTEMPTS = 14
THROTTLE_MARKERS = ("THROTTLED", "after retries")


def _patch(client_class) -> None:
    original = client_class.graphql

    def patient(self, *args, **kwargs):
        for attempt in range(EXTRA_ATTEMPTS):
            try:
                return original(self, *args, **kwargs)
            except RuntimeError as error:
                if not any(marker in str(error) for marker in THROTTLE_MARKERS):
                    raise
                time.sleep(20 + 10 * attempt)
        return original(self, *args, **kwargs)

    client_class.graphql = patient


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    import image_seo  # noqa: E402
    import poll_shopify_product_translations  # noqa: E402
    from ops.scripts import image_seo as image_seo_pkg  # noqa: E402
    from ops.scripts import poll_shopify_product_translations as poll_pkg  # noqa: E402

    # Scripts import these modules either as top-level or as ops.scripts.*; patch both copies.
    for module in (image_seo, image_seo_pkg, poll_shopify_product_translations, poll_pkg):
        _patch(module.ShopifyClient)

    script = sys.argv[1]
    sys.argv = sys.argv[1:]
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as exit_:
        code = exit_.code
        return code if isinstance(code, int) else (0 if code is None else 1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
