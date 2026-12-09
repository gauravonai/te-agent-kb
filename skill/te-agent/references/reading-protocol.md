# Reading protocol (from Ricky's TE analyst brief)

## 8 non-negotiable rules
1. Documents only. No parts/specs/compatibility from memory, internet or "typical TE practice".
2. No inference of compatibility from similar dimensions, series name, cavity count, wire range or descriptions. Looks related but not stated -> open question "possible, not stated".
3. A missing relationship is not incompatibility. "Not compatible" only with a literal quote.
4. Every fact carries evidence: doc, revision, page, location (Table/row, Note, callout, title block), short verbatim quote (< 25 words).
5. Never truncate. If too long: "Output paused. Type CONTINUE." and resume exactly.
6. Unreadable value -> trailing "?" and a reading gap with page.
7. Report coverage: pages read, pages not readable, truncated PDFs.
8. When unsure say "unsure" and why.

## Part numbers
- `pn_display` as printed; `pn` normalised: uppercase, no spaces, leading "0-" removed.
- Finish/dash tables: expand only when every code is printed (e.g. "1-x-2" + base 968855 -> 1-968855-2). "*" codes apply only to the strip or loose PN they are printed on.
- Wildcards (X-1418448-1) -> `un` as patterns. Doc numbers (108-, 114-, 408-, 411-, 501-, drawing numbers) -> `ref`.
- Replaced / obsolete statements -> `SB` relation with quote.

## Page-by-page
Step 0 receipt -> Step 1 page inventory -> Step 2 exhaustive extraction (every table row and footnote, every callout, title block, revision block, notes; every sentence with part numbers or the words: use with, mates with, requires, for use in, accepts, seal, plug, TPA, CPA, lock, tool, applicator, crimp, extraction, wire size, AWG, mm², insulation, strip length, crimp height, current, voltage, temperature, IP, keying, coding, colour, position, pitch, tab width, plating) -> Step 3 relationships both directions -> Step 4 self-audit (PN reconciliation counts; every relation has evidence; role counts match source tables; conflicts listed with both values).

## Roles / relation codes
Roles: H housing, HD header, MH mating housing, T terminal, WS wire seal, CP cavity plug, IS interface seal, TPA, CPA, SL secondary lock, CV cover/backshell/cap, CL fixing slide/clip, TC crimp tool/die, TA applicator, TX extraction/lock tool, TI insertion tool, O other.
Relations: AT accepts terminal, RS requires seal, CP cavity plug, LK locked by, MW mates with, AC accessory, TB tooled by, SB superseded by, VO variant of, OS other stated. Confidence: STATED / TABLE / DRAWING (RULE only for size/group join rules).
