#!/usr/bin/env python3
"""Run translate_image_alts.py with a longer throttle backoff.

translate_image_alts.py (through image_seo.ShopifyClient) gives up after four
short retries (~20 s). When other sessions are draining the shared Admin API
bucket, its `queue` and `apply` runs fail with
"Shopify GraphQL request failed after retries". This wrapper retries those
failures up to 12 more times with a growing pause (15 s, 25 s, ... ~2.5 min),
then runs the unchanged tool. Same arguments, same read-only default:

  python3 ops/scripts/translate_image_alts_patient.py queue --output /tmp/q.json
  python3 ops/scripts/translate_image_alts_patient.py apply --translations t.json            # dry run
  python3 ops/scripts/translate_image_alts_patient.py apply --translations t.json --execute

Only the transient "after retries" error is retried; GraphQL errors and user
errors still stop the run.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from ops.scripts import image_seo  # noqa: E402

EXTRA_ATTEMPTS = 12
_original_graphql = image_seo.ShopifyClient.graphql


def _patient_graphql(self, query, variables=None):
    for attempt in range(EXTRA_ATTEMPTS):
        try:
            return _original_graphql(self, query, variables)
        except RuntimeError as error:
            if "after retries" not in str(error):
                raise
            time.sleep(15 + 10 * attempt)
    return _original_graphql(self, query, variables)


image_seo.ShopifyClient.graphql = _patient_graphql

from ops.scripts import translate_image_alts  # noqa: E402

if __name__ == "__main__":
    sys.exit(translate_image_alts.main(sys.argv[1:]))
