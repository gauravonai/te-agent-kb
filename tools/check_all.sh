#!/bin/sh
# Full gate before every push. Stops on first failure.
set -e
cd "$(dirname "$0")/.."
python3 build/build_kb.py | tail -2
python3 tools/register.py
python3 tools/check_quotes.py
python3 skill/te-agent/scripts/kb_query.py data/te-kb.json golden skill/te-agent/references/golden.json | tee /tmp/golden.txt | tail -3
! grep -q FAIL /tmp/golden.txt
python3 build/make_html.py
python3 build/test_ui.py 2>&1 | grep -E "ERRORS|^D1"
python3 tools/make_skill.py
echo ALL CHECKS PASSED
