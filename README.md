# TE Agent - evidence-backed TE connector knowledge base

Private master for Ricky's TE Agent. Every fact carries proof: document, revision, page, location, short quote.

**Open the tool:** phone or PC - the TE Agent artifact link in Claude. Office PC (offline) - `dist/TE_Agent.html` (copy by pen drive).

| Folder | What |
|---|---|
| `data/te-kb.json` | The knowledge base (generated) |
| `sources/` | Original TE PDFs (`pdf/D<n>.pdf`), text extracts, `register.csv` |
| `build/` | Build scripts, hand-checked tables, offline UI template, UI tests |
| `skill/te-agent/` | Claude skill (query script, rules, golden test questions) |
| `tools/` | `check_all.sh` gate, quote checker, register, skill packager |
| `dist/` | `TE_Agent.html`, `te-agent.skill` |

Rebuild + check everything: `sh tools/check_all.sh` (needs python3, poppler-utils, playwright + chrome for UI tests).

Daily loop and rules: see `CLAUDE.md`. History of every upload: `git log`.

## Current coverage (2026-12-09)
HDSCS family: 13 documents (catalogues 2015-2026, product spec 108-94020 E2, application spec 114-18756 F1, group drawing 1563709 C15, drawings 1564514 J5, 1564518 J4, 1563110 G2, 1563111 G2, AMP MCP catalogue 2011).
710 curated parts, 1006 relationships, 32 join rules, 15 application rules, 89 recorded conflicts, 5285 inventory rows.
