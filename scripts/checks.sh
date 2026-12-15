#!/usr/bin/env bash
# This repository's checks, in one place. .github/workflows/ci.yml runs them and
# scripts/ci_local.sh runs them on a clean checkout of the commit, so what passes locally is
# what CI checks.
#
#   scripts/checks.sh [quality|docs|extra|all]     # default: all
#   scripts/checks.sh --groups                      # list the groups `all` runs
#
#   quality  ruff, the checker's own tests (pytest, failing below 90% line coverage, which
#            writes coverage.json for the README badge) and shellcheck
#   docs     scripts/check_docs.py: control IDs, links and anchors, code fences, YAML, baselines,
#            control defaults (C or D), agent-control fields, compliance-claim wording, OWASP
#            appendix Tables A and E, Table A against the controls' Sources, the glossary's control
#            families and layers, and retired IDs; then scripts/export_catalogue.py --check, that
#            catalogue/controls.json and catalogue/standards.json match the documents, the
#            crosswalks and their schemas; then scripts/render_maps.py --check, that
#            controls/by-layer.md, standards/coverage.md and site/frameworks-map.html match
#            the catalogue
#   extra    each checks.d/*.sh, in name order, where that folder exists. A checkout without it
#            has no extra checks, and the group says so.
#
# Every workflow in .github/workflows runs its checks through this script
# (tests/test_ci_parity.py enforces it), so `all` covers everything CI checks except the PR
# description, which exists only on GitHub.
#
# Needs the tools in requirements-dev.txt (`pip install -r requirements-dev.txt`). pytest runs
# as `python3 -m pytest` so the plugin and the interpreter cannot differ.
set -euo pipefail
cd "$(dirname "$0")/.."

usage() { sed -n '2,/^set -euo/p' "$0" | sed '$d' | sed 's/^# \{0,1\}//' >&2; }

quality() {
  ruff check .
  python3 -m pytest -q --cov --cov-report=term --cov-report=json:coverage.json --cov-fail-under=90
  shellcheck scripts/*.sh scripts/lib/*.sh .githooks/*
}

docs() {
  python3 scripts/check_docs.py
  python3 scripts/export_catalogue.py --check
  python3 scripts/render_maps.py --check
}

extra() {
  local found=0 check
  for check in checks.d/*.sh; do
    [ -e "$check" ] || continue
    found=1
    echo "extra: $check"
    "$check"
  done
  if [ "$found" = 0 ]; then echo "extra: none in this checkout"; fi
}

groups="quality docs extra"

group=${1:-all}
case "$group" in
  quality|docs|extra) "$group" ;;
  all) for g in $groups; do "$g"; done ;;
  --groups) echo "$groups" ;;
  -h|--help) usage ;;
  *) echo "unknown group: $group" >&2; usage; exit 2 ;;
esac
