#!/usr/bin/env bash
# Installs the Node driver the verify-page tests (tests/test_site_verify.py) need, on GitHub CI.
# It installs playwright-core only, which downloads no browser: the tests then use the Chrome
# that the runner image already has (BROWSER_CHANNEL=chrome), so this costs seconds, not minutes.
# CI also sets REQUIRE_BROWSER_TESTS, so the tests fail instead of skipping if this did not work.
#
#   scripts/setup_browser_tests.sh DIR     # installs into DIR/node_modules; add it to NODE_PATH
set -euo pipefail
dir="${1:?usage: scripts/setup_browser_tests.sh DIR}"
mkdir -p "$dir"
npm install --no-save --no-audit --no-fund --prefix "$dir" playwright-core@1.63.0
