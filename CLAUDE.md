# TE Agent knowledge base - working rules for Claude

Owner: Ricky (JCB EDS harness engineer). Replies in caveman style when he asks (/caveman). JCB yellow/black for any visual.

This repo is the ONLY master. Never trust a copy in a chat over this repo.

## Layout
- `data/te-kb.json` - the knowledge base (schema te-kb/2-lite). Generated - never hand-edit; change `build/` and rebuild.
- `build/hdscs_src.py` - document register (DOCS) + hand-checked tables. `build/build_kb.py` - builds the JSON.
- `build/template.html` + `build/make_html.py` - offline/phone UI -> `dist/TE_Agent.html`. `build/test_ui.py` - Playwright UI tests.
- `skill/te-agent/` - Claude skill source (SKILL.md, kb_query.py, references incl. golden.json, reading-protocol.md, schema.md).
- `sources/pdf/D<n>.pdf` - original TE documents. `sources/txt/D<n>.txt` - `pdftotext -layout` extracts (page = form feed). `sources/register.csv` - id, doc no, rev, md5.
- `tools/check_all.sh` - full gate. `tools/check_quotes.py` - every quote vs cited page. `tools/register.py`, `tools/make_skill.py`.
- `dist/` - TE_Agent.html and te-agent.skill (rebuilt by check_all.sh).

## Non-negotiable (from Ricky's brief - see skill/te-agent/references/reading-protocol.md)
Documents only. Never infer compatibility. Every fact = doc id, page, location, short quote. Conflicts keep BOTH values.
Say "unsure" when unsure. Never truncate lists. Never invent or expand part numbers without a table.

## Precedence + approval (user approved 2026-12-08)
Product spec 108 > drawing > catalogue; newer rev wins; keep both values.
New facts with proof -> add automatically. Anything that changes/contradicts an existing value -> `cf` entry + ASK Ricky.

## ADD PDF loop (one upload = one commit)
1. Copy upload to `sources/pdf/D<next>.pdf`; `pdftotext -layout` -> `sources/txt/D<next>.txt`; add DOCS entry in `build/hdscs_src.py`.
   Check md5 against `sources/register.csv` - same file already in? stop and say so. Same doc no, new rev? new D id, old stays.
2. Page inventory. Render every page with tables/drawings (pdftoppm) and LOOK - text extraction misses columns and icons.
   Diff against older revisions of the same document word by word; every change = new fact or conflict.
3. Add facts/relations in `build/build_kb.py` (a block per document, `ev()` on everything). Values read only from an image -> loc text contains "(read from page image)".
4. `sh tools/check_all.sh` -> must end with ALL CHECKS PASSED (0 quote MISS, all golden PASS, UI ERRORS []). Add 1-2 golden questions per document.
5. `git commit -m "<D id> <doc no> rev <x>: <parts/relations/conflicts summary>"` and push.
6. Republish artifact slug 860f6036-2d98-4c9b-b2f9-f51a9a861cdb from dist/TE_Agent.html; send TE_Agent.html + te-agent.skill to Ricky; report: added, conflicts needing OK, open questions, next docs to fetch.

## Open decisions waiting for Ricky
- 2.8 contact max current: 30 A (catalogue 03-2026) vs 40 A (older catalogues). Asked 2026-12-09, no answer yet.
