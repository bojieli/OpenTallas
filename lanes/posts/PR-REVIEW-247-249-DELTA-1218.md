# Delta review PR #247 / #249 (12-18)
Heads: #247 b18d76951b12 (OPEN; delta vs reviewed a6f37621), #249 795b0ca0bfbf (OPEN; delta vs reviewed fe80c6cd). #248 skipped as asked.
Method: path-limited git archive (tools/autopilot, tools/explorer/tools, tools/fleet, tools/die_plan/*.py, physical/common_flow; no venv needed, system pytest 9.0.3), run in a scratch dir, deleted at the end.

## #247 -- VERDICT: APPROVE (b18d76951b12)
Ran (real this time):
- Repo tests: test_tally_marks.py + test_stage1_tally.py = 126 passed at b18d7695.
- 9 mutants of tally_marks.py (each applied alone, suite re-run, file restored byte-identical): 8 RED, 1 SURVIVED.
  RED: last-wins (worse-count removed); numeric branch of router_bound removed; bool exclusion removed; caveat whole-word -> substring; caveat exact-column only; same-file conflict not detected; unknown-caveat warning off; conflict stderr line off.
  SURVIVED: dropping `.strip()` in router_bound (' 0 ' string accepted today). Untested but harmless; add an assert or drop the strip.
- Snapshot reproduction (read-only copy of intel2 STAGE1-TALLY.tsv 06:18 + the four sweep result files, which on intel2 were updated 06:35 for results.tsv; no conflicts or unknown tokens in them): 1078 rows, 863 with a drc_router value.
  - #244 (002cfacf): string 122/81/207; as float 38/165/207; as int 38/165/207.
  - #247 first head (a6f37621): string 122/81/207; float 122/81/207; int 122/81/207.
  - #247 b18d7695: string 122/81/207; float 122/81/207; int 122/81/207.
  - set_sweep on the live files: 362 judged shas, 48 caveat shas, 0 conflicts, 0 bad-caveat tokens, so the new worse-count rule and the new warning are no-ops on today's data.
  This reproduces the author's numbers exactly. My earlier condition (live count unchanged) is met; the float case actually shows #247 PREVENTS a drop (122 -> 38 would occur on #244 if rows ever carried numerics).
Delta findings:
1. (low) Bad-caveat detector matches only `caveat=` lower case at a word boundary; `Caveat=...`, `caveat:...`, and `caveat=UNJUDGED_EOL-2` (matches the known token, so no warning and treated as caveat) are not flagged. Acceptable.
2. (low) Worse-count rule uses the max over judged rows only; a caveat row with a higher count for the same sha is still ignored by design (judged beats caveat).
3. (info) The 8/9 mutant result plus the 126-pass run is the full evidence; the stale 'later file wins' wording is gone and asserted.

## #249 -- VERDICT: APPROVE (795b0ca0bfbf), two non-blocking test gaps, one measurement requested
Ran: test_route_layer_check.py = 7 passed. 9 mutants of signoff.py attempted: 8 applied (the 9th pattern matched twice, not run), 5 RED, 3 SURVIVED:
  RED: DIE_LAYER_FROM 8 -> 10; NA counted as evidence; any dict counted as evidence; pin-layer exclusion removed; `?=` lines not parsed.
  SURVIVED: (a) `k in explicit_granted` -> `k in granted` (equivalent via pin exclusion, as the author said); (b) dropping the `int(k[1:]) > top` clause (REAL test gap: a grant at or below the ceiling that is used would be flagged GRANT-UNVERIFIED; no test of 'MAX=M9, grant M8, wires on M8 stays SIGNED'); (c) the guard setting c["verdict"] to PASS instead of FAIL (the record's checks.route_layer.verdict would stay PASS while rec verdict is NOT SIGNED; no test asserts checks.route_layer.verdict == FAIL after the guard).
Claims verified in the code:
- 'M8-capped kit without stack13 kit file can never be SIGNED with an M8+ grant': TRUE. m9_reservation_check returns NA when top != M9 and no stack13/14 kit json exists; the key is never written; guard needs verdict PASS. Intended, stated in the PR comment. Recommend the reason text say 'not computable for this kit' (currently 'did not run').
- 'OT_GRANTED_LAYERS is never written by a generator': TRUE at head. git grep over tools/ and physical/ (excluding json): the only code hits are in signoff.py (reader, guard) and the test file; no generator emits it. So grant lines exist only as hand-written config.mk lines.
- 'M10/M11 exception units go through the stack13 ceiling': TRUE. stack13.py:612 rewrites `export MAX_ROUTING_LAYER = <layer>` (and :543-548 reads MAX_ROUTING_LAYER / OT_CONS_SIGNAL_MAX). grant_used requires wires ABOVE the kit top, so a kit whose ceiling is M11 never sets it (new test: M2..M11 config with M9/M10/M11 wires -> PASS, SIGNED). Such kits are not affected by this guard.
- New tests (lists 'M9, M10', `?=` with 'M11 M10 M9', lower-case 'm9' -> FAIL as above ceiling (fail safe), pin layers excluded): present, pass, and catch 3 of the mutants above.
Flip count -- is the author's partial count sufficient? NO as proof, YES as risk bound.
- AGIdock: 592 of 2667 INDEX rows have a readable signoff.json and 0 of them carry a route_layer check, so that sample cannot show a flip either way; 2075 rows unread.
- Live: 1571 records read, 626 with a route_layer check, 1 hit (eng__t1's own grant-copy record; in the 06:18 STAGE1-TALLY snapshot eng__t1 is stage1=yes, signed=no, so it is not a signed credit). 150 s bounded walks on 3 hosts: a sample.
- Missing: the population that matters is the roughly 410 counted signed records (tally column signed_record). The exact, cheap measure is: for each counted signed unit, read its kit config.mk (or signed record's checks.route_layer.allowed_above) and test for an explicit OT_GRANTED_LAYERS line naming M8+. Because grant lines are hand-written only (no generator emits them), a single grep of OT_GRANTED_LAYERS over those kits' config.mk settles it. I could not do it read-only from here without per-unit kit paths on the hosts. Until then: 'not measured for the counted set; 0 known flips; 1 known hit, uncounted'. Not blocking merge in my view, but the author should post that grep count (or post 'none') as a comment before merge; if any counted unit appears it needs a COUNT-CHANGES row.

## Ran vs not
Ran: both test files, 9+8 mutants, the 3-version snapshot reproduction. Not run: tools/die_plan full suite (needs 206 MB physical/die_plan and more); the counted-set grant grep (host access to kit paths); #248.
