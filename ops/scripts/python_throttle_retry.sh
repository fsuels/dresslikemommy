#!/bin/sh
# Python shim with patient Shopify throttle retries, for tools that start their
# phases as subprocesses (e.g. finalize_shopify_listing_localization.py):
#   /usr/bin/python3 ops/scripts/finalize_shopify_listing_localization.py --handles H \
#       --python ops/scripts/python_throttle_retry.sh --report-json R
# Each phase "python <script> <args>" then runs through run_with_throttle_retry.py.
exec /usr/bin/python3 "$(cd "$(dirname "$0")" && pwd)/run_with_throttle_retry.py" "$@"
