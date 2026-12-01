#!/usr/bin/env bash
# This repository's local CI: every check .github/workflows/ci.yml runs, on a clean checkout of
# the commit at HEAD (never the working tree), through the Disciplined Delivery runner in
# scripts/lib/ci_local.sh.
#
#   scripts/ci_local.sh [--merge-preview]     # --merge-preview tests the commit merged with origin/main
#
# It prints the SHA it tested: quote that line in the PR description. The checks themselves
# live in scripts/checks.sh, which CI calls too, so the two cannot drift. Needs the tools in
# requirements-dev.txt: `pip install -r requirements-dev.txt`.
set -euo pipefail
cd "$(dirname "$0")/.."
exec scripts/lib/ci_local.sh "$@" -- scripts/checks.sh
