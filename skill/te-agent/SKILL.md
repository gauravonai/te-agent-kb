---
name: te-agent
description: TE Connectivity connector knowledge agent for Ricky (JCB EDS). Use when the user asks about any TE part number, connector family (HDSCS, AMP MCP, DEUTSCH DT/DTM/HD30, AMPSEAL, LEAVYSEAL...), mating parts, terminals, seals, plugs, backshells, caps, slides, crimp tools, kits, specs, or uploads a TE PDF to add (commands NEW FAMILY, ADD PDF, AUDIT, KIT, MERGE, CONTINUE).
---

# TE Agent

One evidence-backed database of TE connector documents, grown one upload at a time.
"Training" = adding checked facts to `te-kb.json`. Nothing is learned from memory or the internet.

## Files
- MASTER = GitHub repo `gauravonai/te-agent-kb` (private). If the session can reach it (add_repo + clone), ALWAYS pull it first and work there; follow its CLAUDE.md. Push after every change.
- Master data: `data/te-kb.json` in the repo (schema `te-kb/2-lite`). Fallback order if the repo is unreachable:
  1. a te-kb_*.json the user attached in this chat, 2. project files, 3. `data/te-kb.json` in this skill (snapshot; may be stale - say so).
- `scripts/kb_query.py KB part|kit|search|conflicts|docs|missing|golden` - answer questions with proof.
- `scripts/build_kb.py` + `scripts/hdscs_src.py` - how the KB is built (pattern for new families).
- `scripts/template.html` + `scripts/make_html.py` - rebuild the offline TE Agent HTML from the JSON.
- `references/reading-protocol.md` - the 8 non-negotiable rules and the page-by-page protocol. READ before ADD PDF / NEW FAMILY.
- `references/schema.md` - field meanings. `references/golden.json` - regression questions.

## Answering questions (default)
1. Run `kb_query.py KB part <pn>` or `kit <housing> --zone --tmax --diesel --panel --wire 1.5K=1.0 --ins 1.5K=1.9` or `search`.
2. Answer in caveman style if the user asks for it. Every fact: doc id, number, rev, page, location.
3. Say STATED / TABLE / DRAWING / RULE for every link. RULE = size/group rule, not a part-by-part pairing.
4. Show conflicts with both values; preferred value by precedence (below). Never say "not compatible" unless a document says it.
5. Parts only in `inv` (inventory) are not curated: show the verbatim row + page, and say so.

## Precedence when documents disagree (user approved 2026-12-08)
Product spec 108-xxxx > customer/group drawing > catalogue. Newer revision wins. Keep both values. Parts only in old docs get status `l` (legacy, grey tag); "replaced by" = `SB` relation, old part status `o`.

## ADD PDF (daily loop)
1. Receipt: number, title, rev, date, pages. Page inventory (one line per page). Render pages with tables/drawings to images and look; text extraction alone misses columns.
2. Extract everything per `references/reading-protocol.md` into the JSON (new doc id `D<n+1>`).
3. Approval policy (user approved): NEW facts with proof -> add automatically. Anything that CHANGES or CONTRADICTS an existing value -> add as conflict (`cf`) and ASK the user before changing the preferred value.
4. Checks before output: every PN string classified (parts / ref / un / inv); every relation has evidence; run `kb_query.py KB golden references/golden.json` - all PASS or explain; independent spot check: re-open 10 random new facts on their cited page.
5. Change report to user: added parts, relations, rules, conflicts, open questions, next documents to download (from `ref` where uploaded=false).
6. In the repo: `sh tools/check_all.sh` must print ALL CHECKS PASSED, then commit + push (message = change summary). Republish the TE Agent artifact (slug 860f6036-2d98-4c9b-b2f9-f51a9a861cdb) from dist/TE_Agent.html; send TE_Agent.html + te-agent.skill to the user; append to `log`.
7. Add 1-2 new golden questions for the new document.

## NEW FAMILY
Same as ADD PDF, plus a `fam` entry, family rules (`ru`) for contact size / group joins, application rules (`ap`) from the product spec. Inventory rows (`inv`) for that family become curated parts.

## AUDIT
Re-check every relation's quote against the cited page, list weak (RULE-only) links, stale revisions, missing documents, and parts with conflicts.

## Never
Never invent part numbers, never expand wildcard numbers without a table, never infer fit from similar dimensions or names, never truncate lists (pause with "Output paused. Type CONTINUE.").
