#!/usr/bin/env bash
# This repository's checks, in one place. .github/workflows/ci.yml runs them and
# scripts/ci_local.sh runs them on a clean checkout of the commit, so what passes locally is
# what CI checks.
#
#   scripts/checks.sh [quality|docs|all]     # default: all
#
#   quality  ruff, the checker's own tests (pytest) and shellcheck
#   docs     scripts/check_docs.py: control IDs, links and anchors, code fences, YAML, baselines,
#            control defaults (C or D), agent-control fields, compliance-claim wording, OWASP
#            appendix Tables A and E, Table A against the controls' Sources, the glossary's control
#            families and layers, and retired IDs
#
# Needs the tools in requirements-dev.txt (`pip install -r requirements-dev.txt`). pytest runs
# as `python3 -m pytest` so the plugin and the interpreter cannot differ.
set -euo pipefail
cd "$(dirname "$0")/.."

usage() { sed -n '2,/^set -euo/p' "$0" | sed '$d' | sed 's/^# \{0,1\}//' >&2; }

quality() {
  ruff check .
  python3 -m pytest -q
  shellcheck scripts/*.sh scripts/lib/*.sh
}

docs() {
  python3 scripts/check_docs.py
}

group=${1:-all}
case "$group" in
  quality|docs) "$group" ;;
  all) quality; docs ;;
  -h|--help) usage ;;
  *) echo "unknown group: $group" >&2; usage; exit 2 ;;
esac
